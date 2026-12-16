// M0 MLP kernel. Arithmetic is identical to fpga_m0/qat.py::int_forward (scheme po2, 8-bit input):
//   acc = B[o] + sum_i W[o][i] * x[i]                         (int32)
//   a   = min(255, round_half_even(max(acc, 0) / 2^SHIFT[o]))  (uint8, hidden layers)
//   y   = acc                                                 (int32, output layer)
// One call processes n_windows back-to-back windows; TLAST is set only on the last output beat of the last
// window, so one DMA receive transfer can collect a whole batch.
#include "mlp.h"

#include "mlp_weights.h"

typedef ap_uint<8> act_t;
typedef ap_int<32> acc_t;

static act_t requant(acc_t acc, ap_uint<5> k) {
#pragma HLS INLINE
    if (acc <= 0) return 0;
    ap_uint<32> v = acc;
    ap_uint<32> q = v >> k;
    ap_uint<32> r = v - (q << k);
    ap_uint<32> half = ap_uint<32>(1) << (k - 1);
    if (r > half || (r == half && q[0] == 1)) q++;
    return q > 255 ? act_t(255) : act_t(q);
}

// Output-stationary dense layer: for each block of PO outputs, stream over the inputs PI at a time.
// One pipelined iteration = PO x PI multiply-adds; cycles ~ (OUT/PO) * (IN/PI) + pipeline depth.
template <int IN, int OUT, int PO, int PI, bool RELU>
static void dense(const act_t x[IN], const int8_t W[OUT][IN], const int32_t B[OUT], const int32_t S[OUT],
                  act_t a[OUT], acc_t y[OUT]) {
    static_assert(OUT % PO == 0 && IN % PI == 0, "parallelism must divide the layer size");
blocks:
    for (int ob = 0; ob < OUT / PO; ob++) {
        acc_t acc[PO];
#pragma HLS ARRAY_PARTITION variable = acc complete
        for (int po = 0; po < PO; po++) {
#pragma HLS UNROLL
            acc[po] = B[ob * PO + po];
        }
    inputs:
        for (int ib = 0; ib < IN / PI; ib++) {
#pragma HLS PIPELINE II = 1
            for (int po = 0; po < PO; po++) {
#pragma HLS UNROLL
                acc_t part = 0;
                for (int pi = 0; pi < PI; pi++) {
#pragma HLS UNROLL
                    part += acc_t(W[ob * PO + po][ib * PI + pi]) * acc_t(x[ib * PI + pi]);
                }
                acc[po] += part;
            }
        }
        for (int po = 0; po < PO; po++) {
#pragma HLS UNROLL
            if (RELU) {
                a[ob * PO + po] = requant(acc[po], S[ob * PO + po]);
            } else {
                y[ob * PO + po] = acc[po];
            }
        }
    }
}

void mlp_top(hls::stream<m0_pkt>& in, hls::stream<m0_pkt>& out, ap_uint<32> n_windows) {
#pragma HLS INTERFACE mode = axis port = in
#pragma HLS INTERFACE mode = axis port = out
#pragma HLS INTERFACE mode = s_axilite port = n_windows
#pragma HLS INTERFACE mode = s_axilite port = return

#pragma HLS ARRAY_PARTITION variable = W1 type = cyclic factor = L1_PO dim = 1
#pragma HLS ARRAY_PARTITION variable = W1 type = cyclic factor = L1_PI dim = 2
#pragma HLS ARRAY_PARTITION variable = W2 type = cyclic factor = L2_PO dim = 1
#pragma HLS ARRAY_PARTITION variable = W2 type = cyclic factor = L2_PI dim = 2
#pragma HLS ARRAY_PARTITION variable = W3 type = cyclic factor = L3_PO dim = 1
#pragma HLS ARRAY_PARTITION variable = W3 type = cyclic factor = L3_PI dim = 2
#pragma HLS ARRAY_PARTITION variable = B1 type = cyclic factor = L1_PO
#pragma HLS ARRAY_PARTITION variable = B2 type = cyclic factor = L2_PO
#pragma HLS ARRAY_PARTITION variable = B3 type = cyclic factor = L3_PO
#pragma HLS ARRAY_PARTITION variable = SHIFT1 type = cyclic factor = L1_PO
#pragma HLS ARRAY_PARTITION variable = SHIFT2 type = cyclic factor = L2_PO

    act_t x[M0_IN], a1[M0_H1], a2[M0_H2];
    acc_t y[M0_OUT];
    act_t unused_a[M0_OUT];
    acc_t unused_y1[M0_H1], unused_y2[M0_H2];
#pragma HLS ARRAY_PARTITION variable = x type = cyclic factor = M0_IN_PER_BEAT
#pragma HLS ARRAY_PARTITION variable = a1 type = cyclic factor = L2_PI
#pragma HLS ARRAY_PARTITION variable = a2 type = cyclic factor = L3_PI
#pragma HLS ARRAY_PARTITION variable = y type = cyclic factor = M0_OUT_PER_BEAT

windows:
    for (ap_uint<32> w = 0; w < n_windows; w++) {
#pragma HLS LOOP_TRIPCOUNT min = 1 max = 1 avg = 1
read_input:
    for (int b = 0; b < M0_IN_BEATS; b++) {
#pragma HLS PIPELINE II = 1
        m0_pkt pkt = in.read();
        for (int k = 0; k < M0_IN_PER_BEAT; k++) {
#pragma HLS UNROLL
            x[b * M0_IN_PER_BEAT + k] = pkt.data.range(8 * k + 7, 8 * k);
        }
    }

    dense<M0_IN, M0_H1, L1_PO, L1_PI, true>(x, W1, B1, SHIFT1, a1, unused_y1);
    dense<M0_H1, M0_H2, L2_PO, L2_PI, true>(a1, W2, B2, SHIFT2, a2, unused_y2);
    dense<M0_H2, M0_OUT, L3_PO, L3_PI, false>(a2, W3, B3, SHIFT2, unused_a, y);

write_output:
    for (int b = 0; b < M0_OUT_BEATS; b++) {
#pragma HLS PIPELINE II = 1
        m0_pkt pkt;
        for (int k = 0; k < M0_OUT_PER_BEAT; k++) {
#pragma HLS UNROLL
            pkt.data.range(32 * k + 31, 32 * k) = ap_uint<32>(y[b * M0_OUT_PER_BEAT + k]);
        }
        pkt.keep = -1;
        pkt.strb = -1;
        pkt.last = (b == M0_OUT_BEATS - 1) && (w == n_windows - 1);
        out.write(pkt);
    }
}
}
