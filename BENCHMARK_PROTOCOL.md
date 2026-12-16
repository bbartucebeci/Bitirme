# PULSAR Air-Defense Radar Benchmark & Team Protocol

Status: **Unified benchmark specification and parallel execution protocol (`dataset_generator/`, `classic_methods/`, and `foundation_models/`).** Dataset, classical 5-window scripts, all 5 Foundation Model suites (`chronos2`, `chronos3` zero-shot, `timesfm`, `toto2`, `t0_gamma`), and central `compare_all.py` are wired to `datasets/single_radar/` (`SEED = 42`).

Quick start (from the repository root):

```powershell
# Phase 0 (every machine): generate & validate the shared 600-seq/combo benchmark (91,200 seqs, SEED=42)
python -u -m dataset_generator.generate_datasets --group all --error-level all --workers 0
python -u -m dataset_generator.validate_datasets --workers 0
python -u -m dataset_generator.visualize_datasets --error-level all

# Parallel Track A (Classical): tune on val/, evaluate all 14 models on all 120 test seqs across 5 windows
python -u -m classic_methods.scripts.tune_models --context-len 256 --horizon 32 --max-seqs 10 --jobs 0
python -u -m classic_methods.scripts.run_model --model all --target-params PRI Frequency --windows 128x32 256x32 512x32 512x16 512x64 --max-seqs 120 --workers 0

# Parallel Track B-F (Foundation Models, one family per teammate: chronos2 | chronos3 | timesfm | toto2 | t0_gamma)
python -u -m foundation_models.chronos2.zero_shot
python -u -m foundation_models.chronos2.train --max-train-per-combination 100 --evaluate
# (Specialists are deferred for now; opt in later with `--models shared specialists`.)

# Phase 3 (post-merge on main): classical summary + unified cross-paradigm leaderboards (PRI, Frequency, multivariate)
python -u -m classic_methods.scripts.compare_classic --target-param all
python -u -m foundation_models.compare_all --tasks PRI Frequency multivariate

# Unit tests
python dataset_generator/test_dataset_generator.py
python classic_methods/tests/test_classic_methods.py
python foundation_models/tests/test_foundation_models.py
```

| File | Role |
|---|---|
| [`dataset_generator/radar_parameters.csv`](dataset_generator/radar_parameters.csv) | 12 `air_defense` + 3 `experimental` radar bounds, `duty_max`, PRI regimes, frequency modes |
| [`configs/error_levels.yaml`](configs/error_levels.yaml) | 4 receiver/channel impairment levels (`clean`, `error_lv1`–`error_lv3`) |
| [`dataset_generator/radar_generator.py`](dataset_generator/radar_generator.py) | Physics simulation engine (`AirDefenseRadar`, `AIR_DEFENSE_RADAR_CLASSES`, Varying PRI shapes, `MIN_LEVEL_GAP_US`, seeded RNGs) |
| [`dataset_generator/catalog.py`](dataset_generator/catalog.py) | `SEED = 42`, `DEFAULT_SEQUENCE_COUNT = 600`, `C = 512`, `H = 64`, `list_radar_combinations()` (`38` combos) |
| [`dataset_generator/generate_datasets.py`](dataset_generator/generate_datasets.py) | Paired combination generator (`datasets/single_radar/<group>/<radar_type>/<combo>/<error_level>/`) |
| [`dataset_generator/validate_datasets.py`](dataset_generator/validate_datasets.py) | Parallel integrity validator (`consecutive_future` schema, clean horizon, monotonicity) |
| [`dataset_generator/visualize_datasets.py`](dataset_generator/visualize_datasets.py) | 5-PDW tail-window gallery plotter (`results/dataset_gallery/single_radar/`) |
| [`classic_methods/common.py`](classic_methods/common.py) | Schema-agnostic loader, `extract_emitter_mask`, `rel_mae_pct`, `boundary` windowing |
| [`classic_methods/scripts/`](classic_methods/scripts/) | `tune_models.py`, `run_model.py` (5 windows, `PRI`/`Frequency`), `compare_classic.py` |
| [`foundation_models/common/`](foundation_models/common/) | `dataset.py`, `metrics.py`, `plotting.py`, `runner.py`, `torch_train.py` |
| [`foundation_models/`](foundation_models/) | Uniform `adapter.py` + `zero_shot.py` + `train.py` + `evaluate.py` for `chronos2`, `chronos3` (zero-shot only upstream), `timesfm`, `toto2`, `t0_gamma`, plus `compare_all.py` |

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
13. [Parallel team execution, output dump map & merge protocol](#13-parallel-team-execution-output-dump-map--merge-protocol)
14. [Implementation checklist](#14-implementation-checklist)
15. [Sources](#15-sources)

---

## 1. Summary

| Item | Value |
|---|---|
| Radar classes | 13 classes (12 operational `air_defense` + `experimental`) |
| Radar types evaluated | 15 (`12` operational + `sinusoidal`, `triangular_sliding`, `markov_agile`) |
| Seed (`SEED`) | `42` everywhere (`radar_seed` paired across error levels -> identical source stream) |
| Emitter label | `R_<RADAR_TYPE>` (e.g., `R_SHORAD_SEARCH`); clutter uses `NOISE` / `*_ECHO` |
| Combinations | `38` `(radar_type, pri_regime, freq_mode)` pairs (`29` air_defense + `9` experimental) |
| Sequences per combination | `600` (`420` train / `60` val / `120` test) — `2,400` across 4 error levels |
| Per error level | `22,800` sequences (`38 × 600`) |
| Error levels | `4`: `clean`, `error_lv1`, `error_lv2`, `error_lv3` (`configs/error_levels.yaml`) |
| Total generated sequences | `91,200` sequences (`63,840` train / `9,120` val / `18,240` test) |
| Sequence length | `1` anchor + `512` context intervals + `64` horizon pulses = `577` projected rows |
| Context vs. Horizon policy | Missing pulses (`poi` + `global_drop`) and clutter (`NOISE`, `*_ECHO`) occur in context only; the horizon is strictly consecutive emitter source pulses (`source_pulse_id >= 0`) |
| Profile mode | Varying only (every parameter drawn uniformly per sequence, `SEED = 42`) |
| Evaluation windows | `5`: `(L, H) = (128, 32), (256, 32), (512, 32), (512, 16), (512, 64)` |
| Targets | Univariate: `PRI` & `Frequency` (classical & FMs); Multivariate (5 PDWs): FMs |
| Fine-tuning protocol | `1` shared (radar-balanced) + `15` per-radar specialist LoRA / full-FT runs per task & window (`max 10 epochs`, `val/` early stopping with `patience = 2` epochs) |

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
- **Retained from `main`**: CSV-driven single source of truth (`dataset_generator/radar_parameters.csv`), unified `dataset_generator/radar_generator.py` (`synthetic_data_generation/` removed), `experimental/markov_agile` kept (`38` total combos), realistic ESM receiver impairments from `configs/error_levels.yaml` (`NOISE` false pulses, `*_ECHO` multipath, and `global_drop_rate` injected strictly into context while leaving targets clutter-masked via `extract_emitter_mask`), and `600` sequences per combination (`91,200` total) for generalist (`--max-train-per-combination 100`) and per-radar specialist training.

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
| AOA noise SD base (`aoa_noise_std`, scaled by `aoa_noise_scale`) | `0` | `0.1°` | `0.4°` | `1.0°` |
| AOA drift base (`aoa_drift_rate`, scaled by `aoa_drift_scale`) | `0` | `0` | `0.3 °/s` | `1.0 °/s` |
| Missing pulses (`1 - poi`, context only) | `0` | `0.5%` | `1.0%` | `2.0%` |
| Global pipeline drop (`global_drop_rate`, context only) | `0` | `0` | `0.5%` | `1.0%` |
| Context false pulses (`false_pulse_prob`, `NOISE`) | `0` | `0.5%` | `1.0%` | `2.0%` |
| Context multipath (`multipath_prob`, `*_ECHO`) | `0` | `0` | `1.0%` | `3.0%` |

Measured PW is clipped at a minimum of `0.01 µs`.

---

## 5. Radar classes and parameters

Source of truth: [`dataset_generator/radar_parameters.csv`](dataset_generator/radar_parameters.csv). Amplitude bounds (`amp_min_dbm..amp_max_dbm`) and AOA noise/drift multipliers (`aoa_noise_scale`, `aoa_drift_scale`) are parameterized per radar class, while AOA baseline is `U(0, 360)°`. PW upper bounds are capped at `min(pw_max, duty_max × μ)`.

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

Every combination generates **`600` sequences** (`420` train / `60` val / `120` test) per error level:

| Radar type | Group | Combos | Sequences / error level | Train | Val | Test |
|---|---|---:|---:|---:|---:|---:|
| `early_warning` | `air_defense` | `4` | `2,400` | `1,680` | `240` | `480` |
| `three_d_air_surveillance` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `height_finder` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `shorad_search` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `track_while_scan` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `target_tracking` | `air_defense` | `6` | `3,600` | `2,520` | `360` | `720` |
| `multifunction_phased_array` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `missile_illuminator` | `air_defense` | `1` | `600` | `420` | `60` | `120` |
| `gun_fire_control` | `air_defense` | `4` | `2,400` | `1,680` | `240` | `480` |
| `airborne_fire_control` | `air_defense` | `1` | `600` | `420` | `60` | `120` |
| `active_missile_seeker` | `air_defense` | `2` | `1,200` | `840` | `120` | `240` |
| `iff_interrogator` | `air_defense` | `1` | `600` | `420` | `60` | `120` |
| `sinusoidal` | `experimental` | `3` | `1,800` | `1,260` | `180` | `360` |
| `triangular_sliding` | `experimental` | `3` | `1,800` | `1,260` | `180` | `360` |
| `markov_agile` | `experimental` | `3` | `1,800` | `1,260` | `180` | `360` |
| **Total** | **15 radar types** | **`38`** | **`22,800`** | **`15,960`** | **`2,280`** | **`4,560`** |

Across all `4` error levels (`clean`, `error_lv1`–`error_lv3`): **`152` datasets / `91,200` total sequences**.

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
| **Multivariate (5-PDW)** | `rel_mae_pri` + `hit_rate_frequency` | Full 5-channel `MAE`, `RMSE`, tolerances (`PRI` ±10 µs, `Freq` ±2 MHz, `PW` ±0.1 µs, circular `AOA` ±2°, `Amp` ±2 dBm) | Foundation Models (all 4 jointly) |

**Hierarchical Aggregation (Equal Weight per Radar Type)**:
1. **Per Combination** → mean over test sequences for `(radar_type, combo, error_level)`.
2. **Per Radar Type (`per_benchmark`)** → unweighted mean across its combinations (prevents 6-combo `target_tracking` from dominating 1-combo `missile_illuminator`).
3. **Overall** → unweighted mean across the `15` radar types.

Classical scripts (`classic_methods/scripts/compare_classic.py`) write per-window (`L<L>_H<H>/`) and combined leaderboards, per-window sweeps (`classic_by_window_<param>.*`), per-radar matrices (`classic_by_radar_type_<param>.*`), and per-error matrices (`classic_by_error_level_<param>.*`) under `results/classical_methods/`.

---

## 12. Training and fine-tuning protocol

Applies uniformly across `foundation_models/{chronos2,chronos3,timesfm,toto2,t0_gamma}/{zero_shot,train,evaluate}.py` (backed by `foundation_models/common/runner.py` & `torch_train.py`; `chronos3` is zero-shot only upstream because `Chronos3Pipeline.fit()` raises `NotImplementedError` in `chronos-forecasting 3.x`, and explicitly sets `cross_learning=False` to prevent cross-sequence batch leakage):

- **Shared Default Scope (Specialists Deferred)**: All 5 windows (`L128_H32`, `L256_H32`, `L512_H32`, `L512_H16`, `L512_H64`) are sliced deterministically from **every** sequence in `zero_shot` and `train`. `train.py` / `evaluate.py` default to `--models shared` (`3 tasks × 5 windows = 15` shared runs per family). Per-radar `specialists` (`15` per-radar models) are deferred and remain opt-in via `--models shared specialists`.
- **Balanced Sampling (`balance()`) & Training Defaults**: Every radar type's training/validation pool is repeated equally up to the largest radar's count (`target_tracking`: `6 combos × 420 train × 4 levels = 10,080` at full pool), trained on a **mixed uniform pool across `clean + error_lv1..3`** (`--max-train-per-combination 100` gives `2,400` per radar / `36,000` total; specialists use the full pool without cap). Per-job seeds use order-invariant `crc32(seed | task | L | H | model)` so splitting CLI jobs across teammates yields identical data balancing and initialization. All 4 trainable families train for up to **`--epochs 10` maximum epochs** (`--patience 2` epochs early stopping). LoRA (`chronos2`, `timesfm`) uses `r = 16, lora_alpha = 32, dropout = 0.05, DEFAULT_LR = 1e-4`; full-FT (`toto2`, `t0_gamma`) uses `DEFAULT_LR = 1e-5, weight_decay = 1e-2`; shared PyTorch loop uses `AdamW`, 5% linear warmup + cosine decay, and emitter-masked `L1` loss with causal RevIN standardization. On CUDA GPUs, `torch_train.py`, `chronos2/adapter.py`, `toto2/adapter.py`, `timesfm/adapter.py`, and `t0_gamma/adapter.py` apply protocol-compliant systems optimizations (`bfloat16` AMP forward passes with FP32 causal RevIN & L1 loss, TF32 matmul/cuDNN, fused CUDA `AdamW`, direct batched tensor slicing over pinned contiguous tensors, non-blocking H2D transfers, GPU-side epoch loss accumulation, `per_device_eval_batch_size=64` for Chronos-2, and `torch.inference_mode()` validation) without altering data, batch size, optimizer math, LR schedule, or `SEED = 42`. For `timesfm-3.0.2` LoRA training, `TimesFMLoRAEngine.forward_norm()` evaluates upstream `cpm_iterative_revin_refine` under `torch.no_grad()` on `raw_logits.detach()` to avoid the upstream `SqrtBackward0 -> NaN` singularity on zero-variance/masked patches while keeping forward outputs bit-for-bit identical and preserving full gradients through `raw_logits`.
- **Validation-Only Model Selection (`context_selection.json`) & Early Stopping**: All 4 trainable families evaluate on `val/` once per epoch (including epoch-aligned `eval_steps = steps_per_epoch` for Chronos-2) and apply **`val/` early stopping with `--patience 2` epochs**, retaining the lowest-`val`-loss checkpoint (`best_model`). Context length selection compares `(L128_H32, L256_H32, L512_H32)` strictly on `val/` metrics (`rel_mae_pri` min for PRI/multivariate, `hit_rate_pct` max for Frequency).
- **Shared vs. Specialist & Cross-Paradigm Comparison**: `evaluate.py` writes `comparison/shared_vs_specialist.*`; `foundation_models/compare_all.py` combines Classical (`results/classical_methods/`) + all Foundation Models (`chronos2`, `chronos3`, `timesfm`, `toto2`, `t0_gamma`) into `results/comparison/` for `PRI`, `Frequency`, and `multivariate`.

---

## 13. Parallel team execution, output dump map & merge protocol

### 13.1 Standardized output & checkpoint dump locations

All scripts write to fixed repository paths so teammates' branches merge without collisions:

| Component | Default Dump Directory (`PROJECT_ROOT/...`) | Tracked in Git | Notes |
|---|---|---|---|
| **Generated Benchmark Dataset** | `datasets/single_radar/<group>/<radar_type>/<combo>/<error_level>/` | **No** (`.gitignore`) | Every teammate generates locally (`SEED = 42`). |
| **Dataset Gallery** | `results/dataset_gallery/single_radar/` | Yes | `152` 5-PDW plots + `selection.json` (generated once). |
| **Classical Tuned Config** | `configs/classic_tuned_params.json` | Yes | Updated by `classic_methods.scripts.tune_models`. |
| **Classical Tuning Logs/Plots** | `results/classical_methods/training/` | Yes | Written by `classic_methods.scripts.tune_models`. |
| **Classical Per-Model Results** | `results/classical_methods/L<L>_H<H>/<model_slug>/<pri\|frequency>/` | Yes | Partitioned cleanly by window, model, and parameter. |
| **Classical Aggregated Tables** | `results/classical_methods/classic_*.{csv,md,png}` | Yes | Generated post-merge by `compare_classic.py`. |
| **FM Zero-Shot Results** | `results/foundation_models/<family>/zero_shot/` | Yes | Per-job under `<task>/L<L>_H<H>/` + `summary_zero_shot.{csv,md}`. |
| **FM SFT Checkpoints** | `models/<family>/{shared,specialists/<radar>}/<task>/L<L>_H<H>/` | Partial / Full | Metadata + `loss_curve.png` always tracked. Large full-FT `.pt` weights (`t0_gamma` ~975 MiB/ckpt, `toto2` ~85 MiB/ckpt) are archived locally under `C:\Users\User\Desktop\MÖ\<family>_sft_weights\`; compact LoRA adapters (`chronos2`, `timesfm`, `<100 MB/file`) are committed to GitHub AND backed up under `C:\Users\User\Desktop\MÖ\<family>_sft_weights\`. |
| **FM SFT Eval & Selection** | `results/foundation_models/<family>/sft/` | Yes | Per-job under `{shared,specialists/<radar>}/<task>/L<L>_H<H>/` + `comparison/` + `summary_sft.*`. |
| **Unified Cross-Paradigm Output** | `results/comparison/` | Yes | `leaderboard_<task>.*`, `by_window_<task>.*`, `by_radar_type_<task>.*`, `by_error_level_<task>.*` (`pri`, `frequency`, `multivariate`). |

### 13.2 Execution phases (zero-conflict parallel workflow)

1. **Phase 0 — Mandatory Local Dataset Build (Every Teammate First)**
   - Pull latest `main` and remove any old `datasets/single_radar/` folder before regenerating so split counts and configs match:
     ```powershell
     python -u -m dataset_generator.generate_datasets --group all --error-level all --workers 0
     python -u -m dataset_generator.validate_datasets --workers 0
     ```
   - `SEED = 42` guarantees bit-for-bit identical `91,200` sequences on every machine.

2. **Phase 1 & 2 — Parallel Execution Tracks (Run Simultaneously on Separate Machines/Branches)**
   - Assign **one owner per track** so no two teammates write to the same directory:
     - **Track 1 (`classic`)**: Run `tune_models.py` first (`configs/classic_tuned_params.json`), then `run_model.py --model all --target-params PRI Frequency --windows 128x32 256x32 512x32 512x16 512x64 --max-seqs 120 --workers 0`.
     - **Track 2 (`chronos2`)**: Run `python -u -m foundation_models.chronos2.zero_shot`, then `python -u -m foundation_models.chronos2.train --max-train-per-combination 100 --evaluate` (`15` shared models across `3 tasks × 5 windows`). *(Deferred `specialists` can be run later with `--models specialists --evaluate`.)*
     - **Track 3 (`timesfm`)**: Same workflow substituting `timesfm`.
     - **Track 4 (`toto2`)**: Same workflow substituting `toto2`.
     - **Track 5 (`t0_gamma`)**: Same workflow substituting `t0_gamma`.
   - **Rule if two teammates split tasks/windows inside the SAME FM family**: Do not commit conflicting root `inputs.json` / `summary_*.{csv,md}` / `comparison/` files; keep your own `<task>/L<L>_H<H>/` subfolders when merging, then run once on the merged family folder:
     ```powershell
     python -u -m foundation_models.<family>.evaluate --compare-only
     ```
   - **Reproducibility Note**: Exact `SEED = 42` data ordering, `balance()`, and weight initialization are hardware-invariant (`stable_job_seed` is independent of CLI job filtering). Minor floating-point variance can still occur across different GPU models or PyTorch/CUDA versions.

3. **Phase 3 — Post-Merge Aggregation (Once on Merged `main`)**
   - After merging all tracks into `main`, run:
     ```powershell
     python -u -m classic_methods.scripts.compare_classic --target-param all
     python -u -m foundation_models.compare_all --tasks PRI Frequency multivariate
     python dataset_generator/test_dataset_generator.py
     python classic_methods/tests/test_classic_methods.py
     python foundation_models/tests/test_foundation_models.py
     ```

---

## 14. Implementation checklist

| # | Item | Status |
|---|---|---|
| 1 | `dataset_generator/radar_parameters.csv` + `catalog.py` (`38` combos, `600` seqs/combo, `C=512`, `H=64`, `duty_max`, `1030 MHz` IFF, per-class amp & AOA scales) | Done |
| 2 | `dataset_generator/radar_generator.py` Varying rules, `MIN_LEVEL_GAP_US`, `markov_agile`, local RNGs | Done |
| 3 | `configs/error_levels.yaml` (`clean`, `error_lv1`–`error_lv3` with context clutter, missing pulses & tactical AOA base) | Done |
| 4 | `dataset_generator/generate_datasets.py`, `generate_datasets_extra.py`, `validate_datasets.py`, `visualize_datasets.py` | Done |
| 5 | `classic_methods/common.py`, `arima.py` guard, `tune_models.py`, 5-window `run_model.py`, hierarchical `compare_classic.py` | Done |
| 6 | Unified `foundation_models/` (`common/`, `chronos2/`, `chronos3/`, `timesfm/`, `toto2/`, `t0_gamma/`, `compare_all.py`, `tests/`) | Done |
| 7 | `BENCHMARK_PROTOCOL.md` parallel team execution, dump map & deterministic seeding (`stable_job_seed`) | Done |
| 8 | Production `600`-seq dataset generation (`91,200` seqs) + parallel Classical/FM runs + post-merge comparison | Pending |

---

## 15. Sources

- `documents/air_defense_radar_paramater.pdf`: Typical open-literature parameters per radar class (NAWCWD, Skolnik, Wiley ELINT, Stimson).
- Varying profile PRI modulation specifications (`stagger`, `dwell_and_switch`, `sliding`, `sinusoidal`, `triangular_sliding`).
- Unified repository engineering decisions from `AGENTS.md` and benchmark design review.
