// M0 MLP kernel: 512 -> 128 -> 64 -> 32, int8 weights, uint8 activations, po2 requantization.
#pragma once

#include <ap_axi_sdata.h>
#include <ap_int.h>
#include <hls_stream.h>

#define M0_IN 512
#define M0_H1 128
#define M0_H2 64
#define M0_OUT 32

// AXI4-Stream beats: 128-bit in (16 input bytes per beat, 32 beats per window),
// 128-bit out (4 int32 outputs per beat, 8 beats per window, TLAST on the last beat of the last window).
#define M0_BEAT_BITS 128
#define M0_IN_PER_BEAT (M0_BEAT_BITS / 8)
#define M0_OUT_PER_BEAT (M0_BEAT_BITS / 32)
#define M0_IN_BEATS (M0_IN / M0_IN_PER_BEAT)
#define M0_OUT_BEATS (M0_OUT / M0_OUT_PER_BEAT)

// Parallelism: per layer, PO output channels x PI inputs are computed per clock cycle.
// Override with -D at compile time (see run_hls.tcl).
#ifndef L1_PO
#define L1_PO 16
#endif
#ifndef L1_PI
#define L1_PI 4
#endif
#ifndef L2_PO
#define L2_PO 8
#endif
#ifndef L2_PI
#define L2_PI 4
#endif
#ifndef L3_PO
#define L3_PO 8
#endif
#ifndef L3_PI
#define L3_PI 2
#endif

typedef ap_axiu<M0_BEAT_BITS, 0, 0, 0> m0_pkt;

void mlp_top(hls::stream<m0_pkt>& in, hls::stream<m0_pkt>& out, ap_uint<32> n_windows);
