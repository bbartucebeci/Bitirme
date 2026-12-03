# Air-Defense Radar Benchmark

Status: **Unified benchmark specification implemented and verified on `main` (`dataset_generator/`, `classic_methods/`, and `foundation_models/`).** Dataset, classical 5-window scripts, all 4 Foundation Model suites (`chronos2`, `timesfm`, `toto2`, `t0_gamma`), and central `compare_all.py` are wired to `datasets/single_radar/`.

Quick start (from the repository root):

```powershell
# 1. Generate balanced 500-seq/combination benchmark (38 combos x 4 error levels = 76,000 seqs)
python -u -m dataset_generator.generate_datasets --group all --error-level all --workers 0
python -u -m dataset_generator.validate_datasets --workers 0
python -u -m dataset_generator.visualize_datasets --error-level all

# 2. Tune and run classical baselines (PRI & Frequency across all 5 evaluation windows)
python -u -m classic_methods.scripts.tune_models --context-len 256 --horizon 32 --max-seqs 3 --jobs 0
python -u -m classic_methods.scripts.run_model --model all --target-params PRI Frequency --windows 128x32 256x32 512x32 512x16 512x64 --max-seqs 10 --workers 0
python -u -m classic_methods.scripts.compare_classic --target-param all

# 3. Foundation Models (chronos2 | timesfm | toto2 | t0_gamma) zero-shot, train, evaluate & central comparison
python -m foundation_models.chronos2.zero_shot --dry-run
python -m foundation_models.chronos2.train --dry-run
python -m foundation_models.chronos2.evaluate --dry-run
python -m foundation_models.compare_all

# 4. Unit tests
python dataset_generator/test_dataset_generator.py
python classic_methods/tests/test_classic_methods.py
python foundation_models/tests/test_foundation_models.py
```

| File | Role |
|---|---|
| [`dataset_generator/radar_parameters.csv`](dataset_generator/radar_parameters.csv) | 12 `air_defense` + 3 `experimental` radar bounds, `duty_max`, PRI regimes, frequency modes |
| [`configs/error_levels.yaml`](configs/error_levels.yaml) | 4 receiver/channel impairment levels (`clean`, `error_lv1`–`error_lv3`) |
| [`dataset_generator/radar_generator.py`](dataset_generator/radar_generator.py) | Physics simulation engine (`AirDefenseRadar`, `AIR_DEFENSE_RADAR_CLASSES`, Varying PRI shapes, `MIN_LEVEL_GAP_US`, seeded RNGs) |
| [`dataset_generator/catalog.py`](dataset_generator/catalog.py) | `SEED = 42`, `DEFAULT_SEQUENCE_COUNT = 500`, `C = 512`, `H = 64`, `list_radar_combinations()` (`38` combos) |
| [`dataset_generator/generate_datasets.py`](dataset_generator/generate_datasets.py) | Paired combination generator (`datasets/single_radar/<group>/<radar_type>/<combo>/<error_level>/`) |
| [`dataset_generator/validate_datasets.py`](dataset_generator/validate_datasets.py) | Parallel integrity validator (`consecutive_future` schema, clean horizon, monotonicity) |
| [`dataset_generator/visualize_datasets.py`](dataset_generator/visualize_datasets.py) | 5-PDW tail-window gallery plotter (`results/dataset_gallery/single_radar/`) |
| [`classic_methods/common.py`](classic_methods/common.py) | Schema-agnostic loader, `extract_emitter_mask`, `rel_mae_pct`, `boundary` windowing |
| [`classic_methods/scripts/`](classic_methods/scripts/) | `tune_models.py`, `run_model.py` (5 windows, `PRI`/`Frequency`), `compare_classic.py` |
| [`foundation_models/common/`](foundation_models/common/) | `dataset.py`, `metrics.py`, `plotting.py`, `runner.py`, `torch_train.py` |
| [`foundation_models/`](foundation_models/) | Uniform `adapter.py` + `zero_shot.py` + `train.py` + `evaluate.py` for `chronos2`, `timesfm`, `toto2`, `t0_gamma`, plus `compare_all.py` |

## Contents

1. [Summary](#1-summary)
2. [What changed](#2-what-changed)
3. [Sequence format and evaluation windows](#3-sequence-format-and-evaluation-windows)
4. [Noise and channel impairment levels](#4-noise-and-channel-impairment-levels)
5. [Radar classes and parameters](#5-radar-classes-and-parameters)
6. [PRI patterns](#6-pri-patterns)
7. [Frequency modes](#7-frequency-modes)
8. [Sampling rules: duty cycle and level spacing](#8-sampling-rules-duty-cycle-and-level-spacing)
9. [Benchmarks and combinations](#9-benchmarks-and-combinations)
10. [Generation procedure](#10-generation-procedure)
11. [Evaluation and reporting](#11-evaluation-and-reporting)
12. [Training and fine-tuning protocol](#12-training-and-fine-tuning-protocol)
13. [Implementation checklist](#13-implementation-checklist)
14. [Sources](#14-sources)

---

## 1. Summary

| Item | Value |
|---|---|
| Radar classes | 13 classes (12 operational `air_defense` + `experimental`) |
| Radar types evaluated | 15 (`12` operational + `sinusoidal`, `triangular_sliding`, `markov_agile`) |
| Seed (`SEED`) | `42` everywhere (`radar_seed` paired across error levels -> identical source stream) |
| Emitter label | `R_<RADAR_TYPE>` (e.g., `R_SHORAD_SEARCH`); clutter uses `NOISE` / `*_ECHO` |
| Combinations | `38` `(radar_type, pri_regime, freq_mode)` pairs (`29` air_defense + `9` experimental) |
| Sequences per combination | `500` (`350` train / `50` val / `100` test) — `2,000` across 4 error levels |
| Per error level | `19,000` sequences (`38 × 500`) |
| Error levels | `4`: `clean`, `error_lv1`, `error_lv2`, `error_lv3` (`configs/error_levels.yaml`) |
| Total generated sequences | `76,000` sequences (`53,200` train / `7,600` val / `15,200` test) |
| Sequence length | `1` anchor + `512` context intervals + `64` horizon pulses = `577` projected rows |
| Context vs. Horizon policy | Missing pulses (`poi` + `global_drop`) and clutter (`NOISE`, `*_ECHO`) occur in context only; the horizon is strictly consecutive emitter source pulses (`source_pulse_id >= 0`) |
| Profile mode | Varying only (every parameter drawn uniformly per sequence, `SEED = 42`) |
| Evaluation windows | `5`: `(L, H) = (128, 32), (256, 32), (512, 32), (512, 16), (512, 64)` |
| Targets | Univariate: `PRI` & `Frequency` (classical & FMs); Multivariate (5 PDWs): FMs |
| Fine-tuning protocol | `1` shared (radar-balanced) + `15` per-radar specialist LoRA adapters per task & window |

---

## 2. What changed

### 2.1 Compared with the legacy benchmark (`new_complex_pri`)

| Topic | Previous (`new_complex_pri`) | Unified Air-Defense Benchmark (`main`) |
|---|---|---|
| Dataset unit | 8 abstract PRI patterns | 15 radar types (`38` explicit `pri_regime__freq_mode` combinations) |
| PRI center `μ` | `U(800, 1200) µs` | Drawn uniformly from each class's tactical range (`3 µs` to `10 ms`) |
| PRI shape rules | Varying sheet | Varying-sheet rules scaled by `μ`, plus `MIN_LEVEL_GAP_US` spacing & `duty_max` |
| Fixed profile | Yes | Removed (varying only) |
| Carrier frequency | `U(8900, 9100) MHz`, constant | Class RF band with `constant`, `hopping`, or `agility` (IFF fixed at `1030 MHz`) |
| Error levels | `8` (`clean`, `error_lv1`–`error_lv7`) | `4` (`clean`, `error_lv1`–`error_lv3`) |
| Paired radars across noise levels | No | Yes (`radar_seed` excludes `error_level`, so `clean..error_lv3` observe the same radar) |
| Context / horizon stored | `1024 + 32` | `512 + 64` (enabling both context-length `L` sweeps and horizon `H` sweeps) |

Legacy datasets and outputs remain archived under `results/old_results/` and `models/old_models/`.

### 2.2 Compared with the parallel `air-defense-benchmark` branch

During integration into `main`, the physics engine, dataset generator, classical runner, and Chronos runner were unified into a single codebase:

- **Merged from `air-defense-benchmark`**: Varying-sheet PRI shape rules (`16–32` stagger levels, `32/48/64`-pulse dwells, `12/16/20` sliding ramps, `sinusoidal` `N ∈ [6.5, 9.5]` with reduced numerator `>= 1025`, `10+10` `triangular_sliding`, random start phases), `MIN_LEVEL_GAP_US >= 5.66 µs` level-spacing guard, PDF `duty_max` PW cap, `iff_interrogator = 1030 MHz`, local seeded RNGs, paired `radar_seed` across error levels, `C=512 / H=64` with the 5 evaluation windows, normalized `rel_mae_pct` (`MAE / μ`), hierarchical `combo -> radar_type -> overall` aggregation, `extract_emitter_mask()` in `foundation_models/common/dataset.py`, and balanced shared/specialist fine-tuning across `chronos2`, `timesfm`, `toto2`, and `t0_gamma`.
- **Retained from `main`**: CSV-driven single source of truth (`dataset_generator/radar_parameters.csv`), unified `dataset_generator/radar_generator.py` (`synthetic_data_generation/` removed), `experimental/markov_agile` kept (`38` total combos), realistic ESM receiver impairments from `configs/error_levels.yaml` (`NOISE` false pulses, `*_ECHO` multipath, and `global_drop_rate` injected strictly into context while leaving targets clutter-masked via `extract_emitter_mask`), and `500` sequences per combination (`76,000` total) for strong per-radar specialist and validation statistical power.

---

## 3. Sequence format and evaluation windows

Each sequence CSV stores the consecutive-future trace:

| Segment (`sequence_index >= 0`) | Content |
|---|---|
| `anchor` (1 row) | First kept emitter pulse; `Measured_Delta_TOA = 0.0` |
| `context` (`512` intervals) | Observed context (`NOISE`, `*_ECHO`, and gaps from `poi` / `global_drop` present in raw context) |
| `horizon` (`64` rows) | Next `64` **consecutive source emitter pulses** (`source_pulse_id >= 0`, never missing, no clutter) |

Measurement noise (`toa_noise_std`, `freq_noise_std`, `pw_noise_std`, `amp_noise_std`, `aoa_noise_std` + drift) applies everywhere; missing pulses and `NOISE`/`*_ECHO` clutter apply strictly inside `context`. Models ingest **raw, unmasked context** (`NOISE` and `ECHO` preserved) by default (`--clean-context` provides an optional ESM PRI gating ablation for Foundation Models), while evaluation and training loss apply `extract_emitter_mask()` on future targets.

All **5 evaluation windows** forecast from the exact same `context/horizon` boundary (`boundary` mode):

| Window tag | Sweep axis | Context intervals `L` | Target pulses `H` |
|---|---|---:|---:|
| `L128_H32` | Context length | Last `128` context intervals | First `32` horizon pulses |
| `L256_H32` | Context length | Last `256` context intervals | First `32` horizon pulses |
| `L512_H32` | Context & Horizon pivot | All `512` context intervals | First `32` horizon pulses |
| `L512_H16` | Horizon length | All `512` context intervals | First `16` horizon pulses |
| `L512_H64` | Horizon length | All `512` context intervals | All `64` horizon pulses |

Note: A 5-level `dwell_and_switch` cycle can span up to `320` pulses (`5 × 64`), so `L = 128` vs. `L = 512` directly probes pattern-cycle visibility.

---

## 4. Noise and channel impairment levels

Defined in [`configs/error_levels.yaml`](configs/error_levels.yaml):

| Parameter | `clean` | `error_lv1` | `error_lv2` | `error_lv3` |
|---|---:|---:|---:|---:|
| TOA noise SD (`toa_noise_std`) | `0` | `0.1 µs` | `0.5 µs` | `1.0 µs` |
| PW noise SD (`pw_noise_std`) | `0` | `0.01 µs` | `0.03 µs` | `0.05 µs` |
| Frequency noise SD (`freq_noise_std`) | `0` | `0.1 MHz` | `0.5 MHz` | `1.0 MHz` |
| Amplitude noise SD (`amp_noise_std`) | `0` | `0.2 dB` | `0.5 dB` | `1.0 dB` |
| AOA noise SD (`aoa_noise_std`) | `0` | `0.05°` | `0.2°` | `0.5°` |
| AOA drift (`aoa_drift_rate`) | `0` | `0` | `0.2 °/s` | `0.5 °/s` |
| Missing pulses (`1 - poi`, context only) | `0` | `0.5%` | `1.0%` | `2.0%` |
| Global pipeline drop (`global_drop_rate`, context only) | `0` | `0` | `0.5%` | `1.0%` |
| Context false pulses (`false_pulse_prob`, `NOISE`) | `0` | `0.5%` | `1.0%` | `2.0%` |
| Context multipath (`multipath_prob`, `*_ECHO`) | `0` | `0` | `1.0%` | `3.0%` |

Measured PW is clipped at a minimum of `0.01 µs`.

---

## 5. Radar classes and parameters

Source of truth: [`dataset_generator/radar_parameters.csv`](dataset_generator/radar_parameters.csv). Amplitude is `U(-65, -45)` dBm and AOA is `U(0, 360)°` for all classes. PW upper bounds are capped at `min(pw_max, duty_max × μ)`.

| Radar type / class | Group | PRI range (µs) | Carrier (MHz) | PW range (µs) | Duty limit | PRI regimes | Frequency modes | Combos |
|---|---|---:|---:|---:|---:|---|---|---:|
| `early_warning` | `air_defense` | `2000–10000` | `100–2000` | `5–1000` | `10%` | `stable`, `stagger` | `constant`, `hopping` | `4` |
| `three_d_air_surveillance` | `air_defense` | `330–4000` | `1000–4000` | `1–400` | `10%` | `stagger`, `dwell_and_switch` | `hopping` | `2` |
| `height_finder` | `air_defense` | `1000–5000` | `2000–6000` | `1–5` | `0.5%` | `stable`, `sliding` | `constant` | `2` |
| `shorad_search` | `air_defense` | `50–500` | `4000–12000` | `0.5–20` | `10%` | `stagger`, `dwell_and_switch` | `agility` | `2` |
| `track_while_scan` | `air_defense` | `200–1250` | `4000–18000` | `0.2–1.5` | `1%` | `stable`, `jitter` | `constant` | `2` |
| `target_tracking` | `air_defense` | `100–1000` | `8000–18000` | `0.1–20` | `2%` | `jitter`, `stable`, `dwell_and_switch` | `agility`, `constant` | `6` |
| `multifunction_phased_array` | `air_defense` | `5–2000` | `2000–12000` | `0.5–200` | `25%` | `dwell_and_switch`, `jitter` | `agility` | `2` |
| `missile_illuminator` | `air_defense` | `3–10` | `8000–18000` | `0.5–3` | `100%` | `stable` | `constant` | `1` |
| `gun_fire_control` | `air_defense` | `65–330` | `8000–18000` | `0.1–0.5` | `1%` | `stable`, `jitter` | `constant`, `agility` | `4` |
| `airborne_fire_control` | `air_defense` | `3–2000` | `8000–12000` | `0.1–10` | `50%` | `dwell_and_switch` | `agility` | `1` |
| `active_missile_seeker` | `air_defense` | `3–100` | `8000–18000` | `0.05–1` | `30%` | `dwell_and_switch`, `stable` | `agility` | `2` |
| `iff_interrogator` | `air_defense` | `2200–10000` | `1030` (fixed) | `0.25–0.8` | `0.1%` | `stable` | `constant` | `1` |
| `sinusoidal` | `experimental` | `3–10000` | `100–18000` | `0.05–1000` | `25%` | `sinusoidal` | `constant`, `hopping`, `agility` | `3` |
| `triangular_sliding` | `experimental` | `3–10000` | `100–18000` | `0.05–1000` | `25%` | `triangular_sliding` | `constant`, `hopping`, `agility` | `3` |
| `markov_agile` | `experimental` | `3–10000` | `100–18000` | `0.05–1000` | `25%` | `markov_agile` | `constant`, `hopping`, `agility` | `3` |

**Total:** `29` air-defense + `9` experimental = **`38` combinations**.

---

## 6. PRI patterns

Varying-sheet rules implemented in `_draw_varying_pri_shape()` (`dataset_generator/radar_generator.py`), scaled by class PRI center `μ`:

| Pattern | Drawn once per radar | Rule (`n = 0, 1, ...`) |
|---|---|---|
| `stable` | — | `PRI[n] = μ` |
| `jitter` | `r ~ U(0.04, 0.08)` | `PRI[n] ~ Normal(μ, (r·μ)²)`, i.i.d. per pulse |
| `stagger` | `K ~ U{16..32}` (capped by Section 8.2), `s ~ U(0.12, 0.18)`, random permutation, random start phase | `L[j] = μ(1 − s + 2sj/(K − 1))`, repeated in drawn permutation order |
| `dwell_and_switch` | `s ~ U(0.12, 0.18)`, `d ~ Choice{32, 48, 64}`, random start phase | 5 levels `μ·[1−s, 1+s/2, 1−s/2, 1+s, 1]` (or 3/2 levels per Section 8.2), `d` pulses each |
| `sliding` | `s ~ U(0.12, 0.18)`, `R ~ Choice{12, 16, 20}`, random start phase | `R` equally spaced values from `μ(1−s)` to `μ(1+s)` inclusive, then reset |
| `sinusoidal` | `s ~ U(0.12, 0.18)`, `N ~ U(6.5, 9.5)` (`p ≥ 1025`), `φ ~ U(0, 2π)` | `PRI[n] = μ + s·μ·sin(2πn/N + φ)` |
| `triangular_sliding` | `s ~ U(0.12, 0.18)`, random start phase | Symmetric `10`-step ramp up `[μ(1−s), μ(1+s))` + `10`-step ramp down `[μ(1+s), μ(1−s))` (period `20`) |
| `markov_agile` | `s ~ U(0.12, 0.18)`, `initial_state ~ U{0..3}` | 4 states `μ·[1−s, 1−s/3, 1+s/3, 1+s]`; high stay/adjacent Markov transitions |

Periodic patterns start at a uniformly random phase and advance on every source pulse (including missed pulses).

---

## 7. Frequency modes

4 symmetric channels centered at `f0`: `f_i = f0 + (i − 1.5) × step`, `i ∈ {0, 1, 2, 3}`, with `step = max(5 MHz, 0.02 × f0)`:

| Mode | Rule |
|---|---|
| `constant` | Every source pulse transmitted at `f0` |
| `hopping` | Deterministic cyclic permutation across the 4 channels (period `4`, random start channel) |
| `agility` | Each source pulse selects one of the 4 channels uniformly at random (seeded local RNG) |

Because `step >= 5 MHz` and the tactical Frequency tolerance gate is `±2 MHz`, hitting within gate requires predicting the exact channel.

---

## 8. Sampling rules: duty cycle and level spacing

### 8.1 Duty cycle

```text
PW_mean ~ U(PW_min, min(PW_max, duty_max × μ))
```

This keeps `μ` strictly uniform within the class bounds while preventing unphysical high-duty long-PW draws on short-PRI radars.

### 8.2 Spacing between PRI levels

To guarantee distinct modulation levels remain distinguishable above worst-case timing noise (`toa_noise_std = 1.0 µs` at `error_lv3`):

```text
G = 4 × √2 × 1.0 µs ≈ 5.6569 µs
```

- `stagger`: `K = min(K_drawn, floor(2·s·μ / G) + 1)`; redraw `(μ, s)` if `K < 2`.
- `dwell_and_switch`: use 5 levels if `s·μ/2 >= G`; else 3 levels if `s·μ >= G`; else 2 levels if `2·s·μ >= G`; else redraw.
- `sliding`: redraw if `2·s·μ / (R − 1) < G`.
- `triangular_sliding`: redraw if `2·s·μ / 10 < G`.
- `sinusoidal`: redraw if `s·μ < G`.
- `markov_agile`: redraw if `2·s·μ / 3 < G`.

---

## 9. Benchmarks and combinations

Every combination generates **`500` sequences** (`350` train / `50` val / `100` test) per error level:

| Radar type | Group | Combos | Sequences / error level | Train | Val | Test |
|---|---|---:|---:|---:|---:|---:|
| `early_warning` | `air_defense` | `4` | `2,000` | `1,400` | `200` | `400` |
| `three_d_air_surveillance` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `height_finder` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `shorad_search` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `track_while_scan` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `target_tracking` | `air_defense` | `6` | `3,000` | `2,100` | `300` | `600` |
| `multifunction_phased_array` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `missile_illuminator` | `air_defense` | `1` | `500` | `350` | `50` | `100` |
| `gun_fire_control` | `air_defense` | `4` | `2,000` | `1,400` | `200` | `400` |
| `airborne_fire_control` | `air_defense` | `1` | `500` | `350` | `50` | `100` |
| `active_missile_seeker` | `air_defense` | `2` | `1,000` | `700` | `100` | `200` |
| `iff_interrogator` | `air_defense` | `1` | `500` | `350` | `50` | `100` |
| `sinusoidal` | `experimental` | `3` | `1,500` | `1,050` | `150` | `300` |
| `triangular_sliding` | `experimental` | `3` | `1,500` | `1,050` | `150` | `300` |
| `markov_agile` | `experimental` | `3` | `1,500` | `1,050` | `150` | `300` |
| **Total** | **15 radar types** | **`38`** | **`19,000`** | **`13,300`** | **`1,900`** | **`3,800`** |

Across all `4` error levels (`clean`, `error_lv1`–`error_lv3`): **`152` datasets / `76,000` total sequences**.

---

## 10. Generation procedure

1. **Deterministic Paired Radar Seed**: `radar_seed = crc32(SEED | group | radar_type | pri_regime | freq_mode | sequence_id)`. Because `error_level` is excluded from `radar_seed`, `clean`, `error_lv1`, `error_lv2`, and `error_lv3` observe the exact same underlying emitter waveform and sequence `μ`.
2. **Independent Channel Realization**: `meas_seed`, `loss_seed`, and `clutter_seed` depend on `radar_seed` and `error_level`.
3. **Consecutive-Future Assembly**: Context keeps the anchor (`pulse 0`) + first `512` observed pulses (including any `NOISE` / `*_ECHO` clutter and TOA gaps from missing pulses), immediately followed by the next `64` consecutive true emitter pulses (`source_pulse_id` contiguous, zero clutter).
4. **Directory Structure**:

```text
datasets/single_radar/<air_defense|experimental>/<radar_type>/<pri_regime>__<freq_mode>/<error_level>/{train,val,test}/seq_NNNN.csv
```

Each leaf directory stores `generation.csv` (recording `pri_mean_us`, `duty_max`, `n_levels`, `source_seed`, `poi_drop_count`, `clutter_count`, etc.) and `metadata.yaml`.

---

## 11. Evaluation and reporting

All evaluations run on the `test` split across the 5 windows (`128x32`, `256x32`, `512x32`, `512x16`, `512x64`) and 4 error levels:

| Task | Primary metric | Secondary metrics | Classical / FM scope |
|---|---|---|---|
| **PRI** | `rel_mae_pct` (`MAE / μ × 100%`, lower is better) | `MAE (µs)`, `RMSE (µs)`, `Gate Hit Rate (±10 µs)` | Classical + Foundation Models |
| **Frequency** | `gate_hit_rate_pct` (`±2.0 MHz` channel hit rate, higher is better) | `MAE (MHz)`, `RMSE (MHz)` | Classical + Foundation Models |
| **Multivariate (5-PDW)** | `rel_mae_pri` + `hit_rate_frequency` | Per-channel `MAE`, `RMSE`, circular AOA metrics | Foundation Models |

**Hierarchical Aggregation (Equal Weight per Radar Type)**:
1. **Per Combination** → mean over test sequences for `(radar_type, combo, error_level)`.
2. **Per Radar Type (`per_benchmark`)** → unweighted mean across its combinations (prevents 6-combo `target_tracking` from dominating 1-combo `missile_illuminator`).
3. **Overall** → unweighted mean across the `15` radar types.

Classical scripts (`classic_methods/scripts/compare_classic.py`) write per-window (`L<L>_H<H>/`) and combined leaderboards, per-window sweeps (`classic_by_window_<param>.*`), per-radar matrices (`classic_by_radar_type_<param>.*`), and per-error matrices (`classic_by_error_level_<param>.*`) under `results/classical_methods/`.

---

## 12. Training and fine-tuning protocol

Applies uniformly across `foundation_models/{chronos2,timesfm,toto2,t0_gamma}/{zero_shot,train,evaluate}.py` (backed by `foundation_models/common/runner.py` & `torch_train.py`):

- **Shared vs. Specialist Matrix**: For each task (`PRI`, `Frequency`, `multivariate`) and each of the 5 windows (`L128_H32`, `L256_H32`, `L512_H32`, `L512_H16`, `L512_H64`), train:
  - `1` **Shared model** (candidate for multi-class embedded / FPGA deployment), trained on a **radar-balanced pool** across all 15 radar types and 4 error levels.
  - `15` **Specialist models** (one per radar type across its own combinations and 4 error levels).
- **Balanced Sampling (`balance()`)**: Every radar type's training/validation pool is repeated equally up to the largest radar's count (`target_tracking`: `6 combos × 350 train × 4 levels = 8,400`), yielding **`126,000` balanced training series** (`15 × 8,400`) and **`18,000` balanced validation series** per shared model so every radar class receives `1/15` weight (`r = 16, lora_alpha = 32` for LoRA models `chronos2`/`timesfm`; PyTorch fine-tuning for `toto2`/`t0_gamma`; `lr = 1e-5`, shuffled batches).
- **Validation-Only Model Selection (`context_selection.json`)**: Best checkpoints minimize validation loss on `val/`. Context length selection compares `(L128_H32, L256_H32, L512_H32)` strictly on `val/` metrics (`rel_mae_pri` min for PRI/multivariate, `hit_rate_pct` max for Frequency).
- **Shared vs. Specialist & Cross-Paradigm Comparison**: `evaluate.py` writes `comparison/shared_vs_specialist.*`; `foundation_models/compare_all.py` combines Classical (`results/classical_methods/`) + all Foundation Models (`chronos2`, `timesfm`, `toto2`, `t0_gamma`) into `results/comparison/`.

---

## 13. Implementation checklist

| # | Item | Status |
|---|---|---|
| 1 | `dataset_generator/radar_parameters.csv` + `catalog.py` (`38` combos, `500` seqs/combo, `C=512`, `H=64`, `duty_max`, `1030 MHz` IFF) | Done |
| 2 | `dataset_generator/radar_generator.py` Varying rules, `MIN_LEVEL_GAP_US`, `markov_agile`, local RNGs | Done |
| 3 | `configs/error_levels.yaml` (`clean`, `error_lv1`–`error_lv3` with context clutter & missing pulses) | Done |
| 4 | `dataset_generator/generate_datasets.py`, `validate_datasets.py`, `visualize_datasets.py` | Done |
| 5 | `classic_methods/common.py`, `arima.py` guard, `tune_models.py`, 5-window `run_model.py`, hierarchical `compare_classic.py` | Done |
| 6 | Unified `foundation_models/` (`common/`, `chronos2/`, `timesfm/`, `toto2/`, `t0_gamma/`, `compare_all.py`, `tests/`) | Done |
| 7 | Production `500`-seq dataset generation (`76,000` sequences), validation & gallery rendering | Active |
| 8 | Classical 5-window evaluation & real GPU Foundation Model zero-shot / fine-tuning runs | Pending |

---

## 14. Sources

- `documents/air_defense_radar_paramater.pdf`: Typical open-literature parameters per radar class (NAWCWD, Skolnik, Wiley ELINT, Stimson).
- Varying profile PRI modulation specifications (`stagger`, `dwell_and_switch`, `sliding`, `sinusoidal`, `triangular_sliding`).
- Unified repository engineering decisions from `AGENTS.md` and benchmark design review.
