// Testbench: streams golden input windows through mlp_top and compares every int32 output bit-exactly.
// Pass 1 calls the kernel once per window (n_windows = 1); pass 2 sends all windows in one call
// (n_windows = n) and checks that TLAST appears only on the very last output beat.
// Usage: tb <data_dir> [num_windows]   (data from fpga_m0/hls/export_tb_data.py)
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <vector>

#include "mlp.h"

static bool load(const std::string& path, void* buf, size_t bytes) {
    FILE* f = std::fopen(path.c_str(), "rb");
    if (!f) return false;
    size_t got = std::fread(buf, 1, bytes, f);
    std::fclose(f);
    return got == bytes;
}

int main(int argc, char** argv) {
    if (argc < 2) {
        std::printf("usage: tb <data_dir> [num_windows]\n");
        return 2;
    }
    const std::string dir = argv[1];
    const int total = 1000;
    const int n = argc > 2 ? std::atoi(argv[2]) : total;
    std::vector<uint8_t> x(size_t(total) * M0_IN);
    std::vector<int32_t> y(size_t(total) * M0_OUT);
    if (!load(dir + "/x.bin", x.data(), x.size()) || !load(dir + "/y.bin", y.data(), y.size() * 4)) {
        std::printf("FAIL: cannot read golden data in %s\n", dir.c_str());
        return 2;
    }

    long mismatches = 0;
    int bad_windows = 0;
    auto push_window = [&](hls::stream<m0_pkt>& in, int w) {
        for (int b = 0; b < M0_IN_BEATS; b++) {
            m0_pkt pkt;
            for (int k = 0; k < M0_IN_PER_BEAT; k++) {
                pkt.data.range(8 * k + 7, 8 * k) = x[size_t(w) * M0_IN + b * M0_IN_PER_BEAT + k];
            }
            pkt.keep = -1;
            pkt.strb = -1;
            pkt.last = (b == M0_IN_BEATS - 1);
            in.write(pkt);
        }
    };
    // Returns false on a framing error (TLAST in the wrong place).
    auto check_window = [&](hls::stream<m0_pkt>& out, int w, bool last_expected) -> bool {
        int window_bad = 0;
        for (int b = 0; b < M0_OUT_BEATS; b++) {
            m0_pkt pkt = out.read();
            bool want_last = last_expected && (b == M0_OUT_BEATS - 1);
            if (bool(pkt.last) != want_last) {
                std::printf("FAIL: TLAST=%d in window %d beat %d, expected %d\n", int(pkt.last), w, b, int(want_last));
                return false;
            }
            for (int k = 0; k < M0_OUT_PER_BEAT; k++) {
                int idx = b * M0_OUT_PER_BEAT + k;
                int32_t got = int32_t(ap_uint<32>(pkt.data.range(32 * k + 31, 32 * k)).to_uint());
                int32_t want = y[size_t(w) * M0_OUT + idx];
                if (got != want) {
                    if (mismatches < 10) std::printf("mismatch window %d out %d: got %d want %d\n", w, idx, got, want);
                    mismatches++;
                    window_bad = 1;
                }
            }
        }
        bad_windows += window_bad;
        return true;
    };

    for (int w = 0; w < n; w++) {  // pass 1: one window per call
        hls::stream<m0_pkt> in("in"), out("out");
        push_window(in, w);
        mlp_top(in, out, 1);
        if (!check_window(out, w, true)) return 1;
        if (!out.empty()) {
            std::printf("FAIL: extra output beats in window %d\n", w);
            return 1;
        }
    }
    {  // pass 2: all windows in one call
        hls::stream<m0_pkt> in("in_batch"), out("out_batch");
        for (int w = 0; w < n; w++) push_window(in, w);
        mlp_top(in, out, n);
        for (int w = 0; w < n; w++) {
            if (!check_window(out, w, w == n - 1)) return 1;
        }
        if (!out.empty() || !in.empty()) {
            std::printf("FAIL: leftover beats after batched call\n");
            return 1;
        }
    }
    std::printf("RESULT windows=%d (single calls + one batched call) outputs=%d mismatched_outputs=%ld mismatched_windows=%d -> %s\n", n, 2 * n * M0_OUT,
                mismatches, bad_windows, mismatches == 0 ? "BIT-EXACT PASS" : "FAIL");
    return mismatches == 0 ? 0 : 1;
}
