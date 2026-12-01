# Air-defense radar benchmark

Status: **generator, validator, data loading, Chronos runner (zero-shot and LoRA
SFT) and classic-method runner implemented and tested on smoke data. Production
data and real Chronos runs not done yet** (see the [checklist](#13-implementation-checklist)).
This document records every decision taken so far, so that dataset generation,
evaluation and fine-tuning all follow the same rules.

The code is on the `air-defense-benchmark` branch, which includes `main` up to
`6bc851ea1` (Bartu's restructuring of 1 Dec 2026) and is not merged into `main` yet.
It is self-contained: it has its own radar engine, configs and dataset folder, and it
does not change Bartu's CSV-driven generator (`dataset_generator/generate_datasets.py`,
`radar_parameters.csv`, `configs/error_levels.yaml`) or `radar_generator.py`. Only two
existing files change: `foundation_models/common/dataset.py` (emitter mask, see
section 10) and `AGENTS.md` (map entries for the new files). How this benchmark
differs from the generator on `main` is in [section 2.3](#23-compared-with-the-csv-driven-generator-on-main).

Quick start (from the repository root). `$root` is the generated collection:

```powershell
$root = "datasets/air_defense_benchmark/production/C512_H64"
# 1. Data (use --smoke-test and datasets/air_defense_benchmark/smoke/C512_H64 for a 20-second trial)
python -B -m dataset_generator.generate_air_defense --workers 4
python -B -m dataset_generator.validate_air_defense $root --report results/air_defense_validation.json
# 2. Baselines
python -B -m classic_methods.scripts.run_air_defense --method kalman_filter --datasets-root $root   # any of the 14 models in classic_methods/models
python -B -m foundation_models.chronos2.run_air_defense zero-shot --datasets-root $root
# 3. Fine-tuning: 1 shared + 14 specialist adapters per task and window (section 12)
python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root $root --dry-run
python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root $root
# Tests (the Chronos runner test needs torch; real Chronos weights are not needed)
python -B -m pytest dataset_generator/test_air_defense_benchmark.py dataset_generator/test_air_defense_pipeline.py foundation_models/chronos2/test_air_defense.py -q
```

| File | Role |
|---|---|
| [`configs/air_defense_radar_profiles.yaml`](configs/air_defense_radar_profiles.yaml) | classes, PRI shape rules, frequency modes, benchmarks |
| [`configs/air_defense_error_levels.yaml`](configs/air_defense_error_levels.yaml) | the 4 noise levels |
| [`synthetic_data_generation/air_defense.py`](synthetic_data_generation/air_defense.py) | draws one radar and produces its source and measured pulses |
| [`dataset_generator/generate_air_defense.py`](dataset_generator/generate_air_defense.py) | builds the benchmark datasets (CLI) |
| [`dataset_generator/validate_air_defense.py`](dataset_generator/validate_air_defense.py) | validates a collection: regenerates sequences from their seeds and compares |
| [`dataset_generator/air_defense_io.py`](dataset_generator/air_defense_io.py) | finds datasets (per-benchmark sizes), cuts boundary windows, aggregates combination → benchmark → overall |
| [`foundation_models/chronos2/run_air_defense.py`](foundation_models/chronos2/run_air_defense.py) | Chronos-2 zero-shot, shared + specialist LoRA SFT, comparison, context selection |
| [`classic_methods/scripts/run_air_defense.py`](classic_methods/scripts/run_air_defense.py) | any of the 14 classic models (`classic_methods.models.get_model_registry()`) on the benchmark |
| `dataset_generator/test_air_defense_*.py`, `foundation_models/chronos2/test_air_defense.py` | tests |
| `foundation_models/common/dataset.py` (changed) | emitter mask now `classic_methods.common.extract_emitter_mask` instead of `Radar_ID == "R_SINGLE"` |

## Contents

1. [Summary](#1-summary)
2. [What changed](#2-what-changed)
3. [Sequence format and evaluation windows](#3-sequence-format-and-evaluation-windows)
4. [Noise levels](#4-noise-levels)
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
| Radar classes | 13 air-defense classes (12 operational + `experimental`) |
| Benchmarks | 14: the 12 operational classes, plus `experimental` split into `experimental_sinusoidal` and `experimental_triangular` |
| Combinations | 35 (one PRI pattern + one frequency mode each) |
| Sequences | 1000 per combination, split 700 / 100 / 200 |
| Per noise level | 35,000 sequences |
| Noise levels | 4: `clean`, `ad_lv1`, `ad_lv2`, `ad_lv3` |
| Total | 140,000 sequences |
| Sequence length | 1 anchor + 512 context intervals + 64 horizon pulses = 577 rows |
| Missing pulses | context only; the horizon is never missing a pulse |
| Profile mode | varying only (every parameter drawn once per sequence) |
| Parameter sampling | uniform |
| Evaluation windows | 5: (L, H) = (128, 32), (256, 32), (512, 32), (512, 16), (512, 64) |
| Fine-tuning | 1 shared model + 14 per-benchmark models, for each of the 5 windows |

---

## 2. What changed

### 2.1 Compared with the previous benchmark (`new_complex_pri`)

| Topic | Previous benchmark | Air-defense benchmark |
|---|---|---|
| What a dataset is | one PRI pattern (8 patterns) | one radar class, which mixes its allowed PRI patterns and frequency modes |
| PRI center | U(800, 1200) µs for every pattern | drawn from each class's PRI range (3 µs to 10 ms) |
| PRI shape rules | Varying sheet | **the same Varying-sheet rules**, scaled by the class PRI center |
| Fixed profile | yes | no (varying only) |
| Carrier | U(8900, 9100) MHz, constant | class band, with constant / hopping / agility modes |
| Noise levels | 8 (`clean`, `error_lv1`–`error_lv7`) | 4 (`clean`, `ad_lv1`–`ad_lv3`) |
| Global drop | yes | removed |
| Missing pulses | context (protocol v2) | context only (unchanged) |
| Context / horizon stored | 1024 / 32 | 512 / 64 |
| Same radar across noise levels | no (noise level was part of the seed) | yes |
| Sequences | 1000 per pattern | 1000 per combination |
| Size | 128,000 × 1057 rows | 140,000 × 577 rows (about 60% of the previous size) |

The previous datasets and results are archived on `main` under `results/old_results/`.

### 2.2 Compared with the air-defense generator on `long-seq-1024` (commit `c4b49a96e`)

Kept as they are:

- the 13 classes and their parameter ranges for PRI, carrier, pulse width, amplitude and AOA;
- which PRI patterns and frequency modes each class may use;
- the idea that radars emit every pulse, with missing pulses applied afterwards.

Changed:

| Item | Before | Now |
|---|---|---|
| PRI shape rules | hard-coded in `AirDefenseRadar.source_pris`: ±15% everywhere, 2–8 stagger levels, 2–5 random dwell levels of 8–32 pulses, sinusoid period 6–16 starting at phase 0 | the Varying-sheet rules (section 6), random starting phase |
| `markov_agile` in `experimental` | yes | removed |
| Pulse width | U(class PW range) | U(PW_min, min(PW_max, duty_max × PRI center)) |
| Level spacing | not checked | neighbouring levels ≥ 5.66 µs apart (section 8.2) |
| IFF carrier | U(1030, 1090) MHz | fixed at 1030 MHz (1090 MHz is the reply frequency) |
| Random numbers | frequency agility and noise used numpy's global generator, so the same seed gave a different frequency sequence | every draw uses the seeded generator |
| Error levels | shared `configs/error_levels.yaml` | own file `configs/air_defense_error_levels.yaml` (section 4); the shared file is untouched |
| Dataset generation | only a helper function; the `generate_datasets` command could not build these classes | new `dataset_generator/generate_air_defense.py` with its own engine (`synthetic_data_generation/air_defense.py`); files use the repository's consecutive-future CSV format, read by `dataset_generator/sequence_io.py` |
| Recorded metadata | none | PRI pattern, frequency mode and every drawn value, per sequence |

### 2.3 Compared with the CSV-driven generator on `main`

On 1 Dec 2026 `main` gained a second air-defense generator
(`dataset_generator/generate_datasets.py` with `dataset_generator/radar_parameters.csv`,
writing to `datasets/single_radar/`). It starts from the same 13 classes but makes
different choices. The two do not share code or files and can coexist; which one becomes
the team's benchmark is still to be agreed.

| Topic | This benchmark (`generate_air_defense.py`) | CSV-driven generator on `main` |
|---|---|---|
| PRI pattern rules | Varying sheet (16–32 stagger levels, 32/48/64-pulse dwells, …), level-spacing rule | the original ±15% rules (2–8 stagger levels, 8–32-pulse dwells) |
| Pattern / mode per sequence | balanced: 1000 sequences per combination | drawn at random: 1000 sequences per class |
| Experimental | sinusoidal, triangular | sinusoidal, triangular, markov |
| Context / horizon | 512 + 64 (5 evaluation windows) | 1024 + 32 |
| Noise levels | `clean`, `ad_lv1`–`ad_lv3` (TOA 0.1 / 0.3 / 1 µs, PW 0.03 / 0.1 / 0.3 µs) | `clean`, `error_lv1`–`error_lv3` (TOA 0.1 / 0.5 / 1 µs, PW 0.01 / 0.03 / 0.05 µs) |
| False pulses, multipath, global drop | none | false pulses 0.5–2 %, multipath up to 3 %, global drop in lv2–lv3 |
| PW | capped by the PDF duty cycle | class range |
| IFF carrier | 1030 MHz | 1030–1090 MHz |
| Same radar across noise levels | yes | — |
| Seed / emitter label | 42 / `R_<BENCHMARK>` | 42 / `R_<CLASS>` |
| Dataset folder | `datasets/air_defense_benchmark/` | `datasets/single_radar/` |

---

## 3. Sequence format and evaluation windows

Each sequence CSV holds 577 rows:

| Rows | Content |
|---|---|
| anchor | first kept pulse; its Delta-TOA is 0 |
| intervals 1–512 | context: observed pulses, with gaps where pulses were missed |
| pulses 513–576 | horizon: the next 64 consecutive **source** pulses, never missing |

Measurement noise is applied everywhere, including the horizon. Missing pulses
are applied to the context only.

All five evaluation windows forecast from the same point (after interval 512),
so they come from the same data and the shorter horizons are prefixes of the
longer ones:

| Window | Sweep | Context intervals | Target pulses |
|---|---|---|---|
| L128_H32 | context | 385–512 | 513–544 |
| L256_H32 | context | 257–512 | 513–544 |
| L512_H32 | both | 1–512 | 513–544 |
| L512_H16 | horizon | 1–512 | 513–528 |
| L512_H64 | horizon | 1–512 | 513–576 |

In code, with the anchor removed:

```python
context = selected_rows[512 - L : 512]
target  = selected_rows[512 : 512 + H]
```

Note: a dwell-and-switch cycle can be up to 320 pulses long (5 levels × 64), so at
L = 128 a model may see only one or two dwells. That is an effect the context
sweep is meant to measure.

---

## 4. Noise levels

File: [`configs/air_defense_error_levels.yaml`](configs/air_defense_error_levels.yaml). The names start with
`ad_` so they cannot be confused with the `error_lv*` levels of `configs/error_levels.yaml`.

| Parameter | clean | ad_lv1 | ad_lv2 | ad_lv3 |
|---|---|---|---|---|
| TOA noise SD | 0 | 0.1 µs | 0.3 µs | 1.0 µs |
| PW noise SD | 0 | 0.03 µs | 0.1 µs | 0.3 µs |
| Frequency noise SD | 0 | 0.1 MHz | 0.5 MHz | 1.0 MHz |
| Amplitude noise SD | 0 | 0.2 dB | 0.5 dB | 1.0 dB |
| AOA noise SD | 0 | 0.05° | 0.2° | 0.5° |
| AOA drift | 0 | 0 | 0.2 °/s | 0.5 °/s |
| Missing pulses (1 − POI), context only | 0 | 0.5% | 1% | 2% |
| Global drop | 0 | 0 | 0 | 0 |
| False pulses, multipath | 0 | 0 | 0 | 0 |

Measured pulse width is clipped at a minimum of 0.01 µs, so it is never zero or
negative.

**Relation to `configs/error_levels.yaml`.** That shared file holds the levels of the
CSV-driven generator on `main` (`clean`, `error_lv1`–`error_lv3`, with false pulses and
multipath). This benchmark does not read it and does not change it. The `ad_` levels
have their own names because their values differ (for example `ad_lv2` has 300 ns TOA
noise, `error_lv2` 500 ns).

---

## 5. Radar classes and parameters

Every range is drawn **uniformly**. Amplitude is U(−65, −45) dBm (mean −55) and
AOA is U(0, 360)° (mean 180) for every class. The duty-cycle limit is the upper
end of the PDF's duty-cycle column (section 14). PW means are given **with the
duty-cycle cap applied**, estimated from 1,000,000 simulated radars per class.

| Class | PRI range (µs) | PRI mean (µs) | Carrier (MHz) | Carrier mean (MHz) | PW range (µs) | PW mean with cap (µs) | Duty limit | Radars capped | Mean duty |
|---|---|---|---|---|---|---|---|---|---|
| early_warning | 2000–10000 | 6000 | 100–2000 | 1050 | 5–1000 | 302.5 (502.5 uncapped) | 10% | 100% | 5.05% |
| three_d_air_surveillance | 330–4000 | 2165 | 1000–4000 | 2500 | 1–400 | 108.7 (200.5 uncapped) | 10% | 100% | 5.04% |
| height_finder | 1000–5000 | 3000 | 2000–6000 | 4000 | 1–5 | 3.0 | 0.5% | 0% | 0.12% |
| shorad_search | 50–500 | 275 | 4000–12000 | 8000 | 0.5–20 | 9.00 (10.25 uncapped) | 10% | 33% | 3.83% |
| track_while_scan | 200–1250 | 725 | 4000–18000 | 11000 | 0.2–1.5 | 0.85 | 1% | 0% | 0.15% |
| target_tracking | 100–1000 | 550 | 8000–18000 | 13000 | 0.1–20 | 5.55 (10.05 uncapped) | 2% | 100% | 1.01% |
| multifunction_phased_array | 5–2000 | 1002.5 | 2000–12000 | 7000 | 0.5–200 | 80.4 (100.25 uncapped) | 25% | 40% | 9.64% |
| missile_illuminator | 3–10 | 6.5 | 8000–18000 | 13000 | 0.5–3 | 1.75 | 100% (none) | 0% | 30.1% |
| gun_fire_control | 65–330 | 197.5 | 8000–18000 | 13000 | 0.1–0.5 | 0.30 | 1% | 0% | 0.18% |
| airborne_fire_control | 3–2000 | 1001.5 | 8000–12000 | 10000 | 0.1–10 | 5.04 (5.05 uncapped) | 50% | 0.8% | 1.39% |
| active_missile_seeker | 3–100 | 51.5 | 8000–18000 | 13000 | 0.05–1 | 0.525 | 30% | 0.3% | 1.89% |
| iff_interrogator | 2200–10000 | 6100 | 1030 (fixed) | 1030 | 0.25–0.8 | 0.525 | 0.1% | 0% | 0.01% |
| experimental | 3–10000 | 5001.5 | 100–18000 | 9050 | 0.05–1000 | 400.3 (500 uncapped) | 25% (not in PDF) | 40% | 9.58% |

"Radars capped" is the share of radars whose PW upper bound is lowered by the
duty-cycle limit. The `experimental` duty limit of 25% is our own choice, since
that class is not in the PDF.

Allowed PRI patterns and frequency modes per class:

| Class | PRI patterns | Frequency modes | Combinations |
|---|---|---|---|
| early_warning | stable, stagger | constant, hopping | 4 |
| three_d_air_surveillance | stagger, dwell_and_switch | hopping | 2 |
| height_finder | stable, sliding | constant | 2 |
| shorad_search | stagger, dwell_and_switch | agility | 2 |
| track_while_scan | stable, jitter | constant | 2 |
| target_tracking | jitter, stable, dwell_and_switch | agility, constant | 6 |
| multifunction_phased_array | dwell_and_switch, jitter | agility | 2 |
| missile_illuminator | stable | constant | 1 |
| gun_fire_control | stable, jitter | constant, agility | 4 |
| airborne_fire_control | dwell_and_switch | agility | 1 |
| active_missile_seeker | dwell_and_switch, stable | agility | 2 |
| iff_interrogator | stable | constant | 1 |
| experimental | sinusoidal, triangular_sliding | constant, hopping, agility | 6 (3 per benchmark) |

---

## 6. PRI patterns

These are the rules of the "Varying profile" sheet of
`pulsar_radar_profiles_final.xlsx`, written as fractions of the PRI center μ. Only
μ now comes from the class range instead of U(800, 1200) µs.

| Pattern | Drawn once per radar | Rule | Mean of the drawn parameters |
|---|---|---|---|
| stable | — | PRI[n] = μ | — |
| jitter | r ~ U(0.04, 0.08) | PRI[n] ~ Normal(μ, (rμ)²), independent per pulse | r = 0.06 |
| stagger | K ~ U{16..32}, then capped by section 8.2; s ~ U(0.12, 0.18); random permutation | levels L[j] = μ(1 − s + 2sj/(K − 1)), j = 0..K−1, repeated in the drawn order; no added jitter | K = 24 before cap; s = 0.15 |
| dwell_and_switch | s ~ U(0.12, 0.18); d ~ Choice{32, 48, 64} | 5 levels μ·[1−s, 1+s/2, 1−s/2, 1+s, 1] in that order, d pulses each; fewer levels if section 8.2 requires | s = 0.15; d = 48 |
| sliding | s ~ U(0.12, 0.18); R ~ Choice{12, 16, 20} | R equally spaced values from μ(1−s) to μ(1+s), endpoints included, then reset | s = 0.15; R = 16 |
| sinusoidal | s ~ U(0.12, 0.18); N ~ U(6.5, 9.5); φ ~ U(0, 2π) | PRI[n] = μ + sμ·sin(2πn/N + φ); write N as reduced p/q and redraw N if p ≤ 1024 | s = 0.15; N = 8.0 |
| triangular_sliding | s ~ U(0.12, 0.18) | bounds μ(1 ± s), step 2sμ/10, 10 up + 10 down, turning points not duplicated (20-pulse cycle) | s = 0.15 |

Applies to every pattern:

- Every periodic pattern starts at a uniformly random cycle position; for dwell and switch this includes positions inside a dwell.
- The pattern advances on every source pulse, including pulses the receiver later misses.
- Parameters stay fixed for the whole sequence. There is no mode switching.
- The mean source PRI of every complete cycle is μ.

---

## 7. Frequency modes

Kept from the current generator, but made reproducible from the seed.

Channels: f0 + (i − 1.5) × step for i = 0..3, with step = max(5 MHz, 0.02 × f0).
That gives 4 channels spanning 6% of f0, symmetric around it, so the mean carrier is f0.

| Mode | Rule |
|---|---|
| constant | every pulse at f0 |
| hopping | the 4 channels in a fixed cyclic order (period 4), random starting channel |
| agility | each pulse picks one of the 4 channels uniformly at random |

The PDF lists further frequency types (burst agile, diversity, frequency scan).
They are not part of this benchmark.

---

## 8. Sampling rules: duty cycle and level spacing

### 8.1 Duty cycle

```
PW ~ U(PW_min, min(PW_max, duty_max × μ))
```

- PW always stays inside the class PW range.
- Duty cycle never exceeds the class limit.
- μ stays exactly uniform, because no radar is ever redrawn for duty cycle.
- The class PW means drop where the cap applies (section 5).

Only the upper duty-cycle bound is enforced. Some long-PRI radars fall below the
PDF's lower duty-cycle bound. We tested drawing duty cycle and deriving PW from
it instead: PW then fell outside the PDF PW range for 9 of 12 classes (up to 96%
of radars), so that method was rejected.

### 8.2 Spacing between PRI levels

Neighbouring distinct PRI levels must be at least

```
G = 4 × SD of a measured Delta-TOA at ad_lv3 = 4 × √2 × 1.0 µs ≈ 5.66 µs
```

apart, so that levels stay distinguishable at every noise level. The same radar
is used at all four noise levels, so the strongest level decides. When a pattern
cannot meet G, it first uses fewer levels; only if that is not enough is the
radar redrawn (μ and s together).

| Pattern | Rule |
|---|---|
| stagger | K = min(K_drawn, ⌊2sμ / G⌋ + 1); redraw if K < 2 |
| dwell_and_switch | 5 levels if sμ/2 ≥ G; else 3 levels μ·[1−s, 1+s, 1] if sμ ≥ G; else 2 levels μ·[1−s, 1+s] if 2sμ ≥ G; else redraw |
| sliding | redraw if 2sμ/(R − 1) < G |
| triangular_sliding | redraw if 2sμ/10 < G |
| sinusoidal | redraw if sμ < G |
| stable, jitter | no rule |

Effect, from 40,000 simulated radars per class and pattern:

| Class and pattern | Effect |
|---|---|
| shorad_search, stagger | K reduced in 53% of radars (mean K 14.3, minimum 3) |
| shorad_search, dwell_and_switch | 3 levels in 6% of radars |
| multifunction_phased_array, dwell_and_switch | 3 levels 2%, 2 levels 1%, 0.7% redrawn |
| airborne_fire_control, dwell_and_switch | 3 levels 2%, 2 levels 1%, 0.8% redrawn |
| active_missile_seeker, dwell_and_switch | 5 levels 29%, 3 levels 47%, 2 levels 24%; 16% redrawn, so μ is effectively U(16, 100) µs |
| three_d_air_surveillance, stagger | K reduced only near μ = 330 µs (mean K 23.8) |
| experimental, sinusoidal / triangular | 0.4% / 1.9% redrawn (very small μ only) |
| all other classes and patterns | not affected |

The number of levels actually used is recorded per sequence.

---

## 9. Benchmarks and combinations

Each benchmark has 1000 sequences per combination (700 train / 100 val / 200 test).

| # | Benchmark | Combination | PRI pattern | Frequency mode |
|---|---|---|---|---|
| 1 | early_warning | 1 | stable | constant |
| | | 2 | stable | hopping |
| | | 3 | stagger | constant |
| | | 4 | stagger | hopping |
| 2 | three_d_air_surveillance | 1 | stagger | hopping |
| | | 2 | dwell_and_switch | hopping |
| 3 | height_finder | 1 | stable | constant |
| | | 2 | sliding | constant |
| 4 | shorad_search | 1 | stagger | agility |
| | | 2 | dwell_and_switch | agility |
| 5 | track_while_scan | 1 | stable | constant |
| | | 2 | jitter | constant |
| 6 | target_tracking | 1 | jitter | agility |
| | | 2 | jitter | constant |
| | | 3 | stable | agility |
| | | 4 | stable | constant |
| | | 5 | dwell_and_switch | agility |
| | | 6 | dwell_and_switch | constant |
| 7 | multifunction_phased_array | 1 | dwell_and_switch | agility |
| | | 2 | jitter | agility |
| 8 | missile_illuminator | 1 | stable | constant |
| 9 | gun_fire_control | 1 | stable | constant |
| | | 2 | stable | agility |
| | | 3 | jitter | constant |
| | | 4 | jitter | agility |
| 10 | airborne_fire_control | 1 | dwell_and_switch | agility |
| 11 | active_missile_seeker | 1 | dwell_and_switch | agility |
| | | 2 | stable | agility |
| 12 | iff_interrogator | 1 | stable | constant |
| 13 | experimental_sinusoidal | 1 | sinusoidal | constant |
| | | 2 | sinusoidal | hopping |
| | | 3 | sinusoidal | agility |
| 14 | experimental_triangular | 1 | triangular_sliding | constant |
| | | 2 | triangular_sliding | hopping |
| | | 3 | triangular_sliding | agility |

Sequence counts per noise level:

| Benchmark | Combinations | Sequences | Train | Val | Test |
|---|---|---|---|---|---|
| early_warning | 4 | 4000 | 2800 | 400 | 800 |
| three_d_air_surveillance | 2 | 2000 | 1400 | 200 | 400 |
| height_finder | 2 | 2000 | 1400 | 200 | 400 |
| shorad_search | 2 | 2000 | 1400 | 200 | 400 |
| track_while_scan | 2 | 2000 | 1400 | 200 | 400 |
| target_tracking | 6 | 6000 | 4200 | 600 | 1200 |
| multifunction_phased_array | 2 | 2000 | 1400 | 200 | 400 |
| missile_illuminator | 1 | 1000 | 700 | 100 | 200 |
| gun_fire_control | 4 | 4000 | 2800 | 400 | 800 |
| airborne_fire_control | 1 | 1000 | 700 | 100 | 200 |
| active_missile_seeker | 2 | 2000 | 1400 | 200 | 400 |
| iff_interrogator | 1 | 1000 | 700 | 100 | 200 |
| experimental_sinusoidal | 3 | 3000 | 2100 | 300 | 600 |
| experimental_triangular | 3 | 3000 | 2100 | 300 | 600 |
| **Total** | **35** | **35,000** | **24,500** | **3,500** | **7,000** |

× 4 noise levels = 140,000 sequences.

---

## 10. Generation procedure

For benchmark B, combination c, split s and index k:

1. **Combination.** Each combination gets its own 700 / 100 / 200 sequences, interleaved by sequence number inside each split, so every split is exactly balanced.
2. **Radar seed** = crc32(seed | B | c | s | k), with seed = 42 by default (the repository's `SEED`). The noise level is **not** part of it, so `clean/seq_k`, `ad_lv1/seq_k`, `ad_lv2/seq_k` and `ad_lv3/seq_k` are the same radar. This seed draws:
   - μ, f0, PW (section 8.1), amplitude and AOA;
   - the PRI shape parameters (section 6) and the starting phase;
   - the level-spacing rule (section 8.2), redrawing if needed;
   - a source seed for jitter draws and frequency agility.
3. **Source pulses.** 860 noise-free source pulses (enough for 513 kept context pulses at 2% loss plus 64 horizon pulses, with margin). The count is the same at every noise level, so the source stream is identical. TOA[0] = 0 and PRI[n] = TOA[n] − TOA[n−1]. Transmitter clock error is zero for these classes (as for the other source-law radars).
4. **Noise seed** = crc32(radar seed | noise level). Apply measurement noise to every pulse (TOA, frequency, PW clipped at 0.01 µs, amplitude, AOA with drift).
5. **Loss seed** = crc32(noise seed | `loss_v2`). Draw the missing-pulse mask (same draw layout as `new_complex_pri`; the global-drop column keeps every pulse). The anchor plus the first 512 kept intervals form the context; the next 64 consecutive source pulses form the horizon, whatever their mask.
6. **Save** one CSV per sequence (consecutive-future columns; every pulse has `Radar_ID = R_<BENCHMARK>`, e.g. `R_SHORAD_SEARCH`, like the other air-defense data on `main`). Loaders find the emitter pulses with `classic_methods.common.extract_emitter_mask`, which keeps every pulse except NOISE / *_ECHO / clutter labels; `foundation_models/common/dataset.py` was switched from `Radar_ID == "R_SINGLE"` to that same rule, so it also reads `R_<CLASS>` data. `generation.csv` records the split, combination, PRI pattern, frequency mode, the three seeds, every drawn value (μ, s, r, K, number of levels, d, R, N, φ, f0, start channel, PW, duty, amplitude, AOA, smallest level gap), the full radar spec as JSON, the number of missed context pulses and the number of reversed TOAs. `metadata.yaml` per dataset and `collection.json` per run record the sizes, C = 512, H = 64, the seed, the combinations and the config and code hashes.

**Reversed TOAs.** Pulse order is the source order and is never re-sorted. When the PRI is only a few µs and the TOA noise is 1 µs (ad_lv3), a measured TOA can occasionally come before the previous one, giving a negative Measured_Delta_TOA. In the smoke run (seed 42) this happened 11 times in total, all at ad_lv3 and all in short-PRI radars. The count per sequence is in `generation.csv` (`toa_reversals`).

Folder layout, mirroring the current one so the existing loaders work:

```
datasets/air_defense_benchmark/production/C512_H64/single_radar/varying/<benchmark>/<N>x576_<noise_level>/{train,val,test}/seq_NNNN.csv
```

`<N>` is the benchmark's sequence count (1000 to 6000), so loaders must read it
from `collection.json` rather than assume `1000x...`.

---

## 11. Evaluation and reporting

Every model is evaluated on the **test** split in all 5 windows and all 4 noise levels.

Metrics:

| Target | Metric |
|---|---|
| PRI | MAE divided by the radar's μ (relative error); MAE in µs is also stored |
| Frequency | channel hit rate (prediction within tolerance of the correct channel); MAE in MHz is also stored |

Relative PRI error is needed because μ ranges from 3 µs to 10 ms across classes,
so µs errors cannot be compared between benchmarks.

Aggregation:

1. **Per combination:** mean over its 200 test sequences. All 35 × 4 × 5 per-combination results are stored.
2. **Per benchmark:** unweighted mean of its combinations. Splits are balanced, so this equals the mean over the benchmark's test sequences.
3. **Overall:** unweighted mean of the 14 benchmarks.

Reported tables:

- main: benchmark × noise level, one table per window;
- breakdown: combination × noise level;
- sweeps: score versus L (H = 32) and score versus H (L = 512).

Reference baselines: the classic methods, especially rolling median (close to "last value") and period estimation (best-period repeat).

**Implementation.** `dataset_generator/air_defense_io.py` does the aggregation for every runner, so all
results are computed the same way. Each run writes, per task and window:
`per_sequence.csv`, `per_combination.csv`, `per_benchmark.csv`, `overall.csv` and `report.md`,
plus a `summary_*.csv` with the overall row of every model, task, window, split and noise level.

- `rel_mae_pri` = PRI MAE / μ (PRI and multivariate tasks).
- Frequency hit rate uses the existing ±2 MHz gate. Channels are at least 5 MHz apart, so a hit means the right channel.
- Windows come from `load_split(..., window_mode="boundary")`, the same loader as the earlier Chronos experiments; `air_defense_io.load_windows` gives identical arrays without torch (tested).
- `--max-test-per-combination N` caps a run to N test sequences per combination. Splits are interleaved by combination, so a capped run stays balanced.
- Classic methods are univariate (PRI and Frequency tasks only). `--method` takes any slug of `classic_methods.models.get_model_registry()` (14 models); the registry imports all of them, so `hmmlearn` (in `requirements.txt`) must be installed.

---

## 12. Training and fine-tuning protocol

### 12.1 Which models

Every fine-tuning experiment is run **separately for each of the 5 windows**. We do
not train one model to serve all windows.

| Experiment | Training data | Models per window | Models over 5 windows |
|---|---|---|---|
| Shared model | all 14 benchmarks, all 4 noise levels | 1 | 5 |
| Per-benchmark (specialist) models | one benchmark, all 4 noise levels | 14 | 70 |
| **Total** | | 15 | **75** |

- The **shared model** is the candidate for the FPGA.
- The **specialist models** show whether specializing per radar class is worth it.
- These counts are **per task**. With all three tasks (PRI, Frequency, multivariate) it is 3 × 75 = 225 adapters. Use `--tasks`, `--windows`, `--models` and `--specialist-benchmarks` to run a subset, and `--dry-run` to see the plan.

```powershell
python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root $root --tasks PRI --models shared            # 5 adapters
python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root $root --tasks PRI --windows 512x32            # 15 adapters
python -B -m foundation_models.chronos2.run_air_defense sft --datasets-root $root --smoke-test --output-dir outputs/ad_sft_smoke
```

Runs are resumable (`--resume` with the same arguments): finished adapters and scored conditions are reused, and the run refuses to resume if the code, arguments or dataset files changed. Adapters are saved inside the run folder (`sft/<model>/<task>/L<L>_H<H>/attempt_*/best_model`).

### 12.2 Order of training data: shuffle

- Shuffle the training sequences every epoch. Batches must mix combinations and noise levels.
- **Never** train combination by combination (for example, all 700 sequences of combination 1, then all of combination 2). The model would drift toward the last combination it saw and partly forget the earlier ones.

### 12.3 Sampling for the shared model: benchmark-balanced

Benchmarks have different amounts of training data: 700 sequences per noise level
for a 1-combination benchmark, 4200 for `target_tracking`. A plain shuffle of the
pooled data would weight `target_tracking` six times as much as
`iff_interrogator`, while the final score weights every benchmark equally.

So each training example is drawn as follows:

1. pick a benchmark uniformly (probability 1/14);
2. pick one of its combinations uniformly;
3. pick a noise level uniformly;
4. pick a training sequence of that combination and noise level.

An epoch is a fixed number of such draws (for example 24,500 × 4 = 98,000, the
size of the pooled training set).

For **specialist models**, a plain shuffle is enough, since their combinations
are already balanced (700 each per noise level).

**How the runner implements this.** Chronos's `fit` draws training windows at random
from the list it is given, so batches are always shuffled and mixed. For the shared
adapter, `run_air_defense.balance` repeats every benchmark's windows up to the size
of the largest benchmark (the remainder is a seeded random subset). Random draws from
that list then pick each benchmark with probability 1/14, and inside a benchmark
every combination and noise level equally often, which is the procedure above. The
step budget is `epochs × ceil(pool size / sequences per batch)`, the same rule as
`run_sft.py`. `pool.json` records the unique and balanced pool sizes of every adapter.

### 12.4 Validation and model selection

- Use the **val** split only. Never use test for early stopping, hyperparameter choice or choosing L.
- **Early stopping (checkpoint choice):** Chronos keeps the checkpoint with the lowest validation loss (its quantile loss). For the shared adapter the validation pool is balanced the same way as training, so every benchmark counts equally.
- **Choosing the context length:** every adapter is also scored on val, aggregated exactly like test (section 11). The runner compares the three context-sweep windows (L = 128, 256, 512 at H = 32) on the shared adapter's val score (`rel_mae_pri` for PRI and multivariate, frequency hit rate for Frequency) and writes the winner to `comparison/context_selection.json`. The chosen L is the FPGA candidate. Test scores of all windows are reported regardless.

### 12.5 Shared versus specialist comparison

For each window and noise level, on the same test sets:

| Benchmark | Shared | Specialist | Specialist − shared |
|---|---|---|---|
| early_warning | … | … | … |
| … | | | |
| Mean of 14 | … | … | … |

The specialist − shared gap per benchmark shows which classes, if any, benefit
from a dedicated model. Also report it per combination.

The runner writes this table to `comparison/shared_vs_specialist.csv` and `.md`
(one section per task and window). For errors a negative
`*_specialist_minus_shared` means the specialist is better; for hit rates a
positive one does. Per-combination results of both are in each adapter's
`report_test/per_combination.csv`. `python -B -m foundation_models.chronos2.run_air_defense compare <run>`
rebuilds the comparison from an existing run.

### 12.6 Keep fixed across all runs

- the same split files and test sequences for every model;
- the same metrics and aggregation (section 11);
- the same input channels per task (PRI univariate, frequency univariate, five-channel multivariate);
- the same training budget (steps, learning rate schedule, LoRA rank) for shared and specialist models, unless a difference is reported explicitly.

---

## 13. Implementation checklist

| # | Item | Status |
|---|---|---|
| 1 | `configs/air_defense_radar_profiles.yaml` | done |
| 2 | `configs/air_defense_error_levels.yaml` (section 4) | done |
| 3 | Constants (family, dataset root, `AD_ERROR_LEVELS`, seed 42, emitter label) in `synthetic_data_generation/air_defense.py`; shared `catalog.py` and `error_levels.yaml` untouched | done |
| 4 | `synthetic_data_generation/air_defense.py`: Varying-sheet rules, random phase, duty-cycle cap, level spacing, seeded generators only, PW clipping; the 13 `...Radar` classes wrap it | done |
| 5 | `dataset_generator/generate_air_defense.py`: balanced combination plan, radar/noise/loss seeds, C512 / H64, context-only missing pulses, metadata | done |
| 6 | Tests (`dataset_generator/test_air_defense_benchmark.py`): config, class rules for all 35 combinations, same seed → same output, prefix-stable streams, Varying-sheet shapes at μ = 1000, spacing rule, cycle means, frequency modes, balanced splits, same radar across levels, complete horizon, PW minimum, end-to-end generation | done, all pass |
| 7 | Smoke run: 10 per combination × 4 levels = 1,400 sequences (~20 s, ~177 MB) | done: missed context pulses 0 / 0.5 / 1 / 2%, same radar across levels, patterns checked in plots |
| 8 | `dataset_generator/validate_air_defense.py`: collection, metadata, balanced splits, seed formulas, specs reproducible and identical across noise levels, every (or a sample of) sequence regenerated and compared | done; `--full` passes on the smoke collection (1,400 files, ~45 s) |
| 9 | `dataset_generator/air_defense_io.py`: per-benchmark sizes from `collection.json`, boundary windows, combination → benchmark → overall aggregation | done |
| 10 | `foundation_models/chronos2/run_air_defense.py`: zero-shot and LoRA SFT over the 5 windows; shared (benchmark-balanced) and specialist adapters; val + test scoring; comparison; val-based context selection; resume | done; tested with a stand-in model (no Chronos weights here) |
| 11 | `classic_methods/scripts/run_air_defense.py`: any classic method on the benchmark | done; rolling median and Kalman run on the smoke data |
| 12 | Tests: `test_air_defense_pipeline.py` (I/O, aggregation, validator incl. tampering, classic runner) and `foundation_models/chronos2/test_air_defense.py` (loader agreement, balancing, zero-shot, SFT, resume, dry run) | done, all pass |
| 13 | Production run: 140,000 sequences (~30 min on 1 worker, ~18 GB), then the validator | to do |
| 14 | First real Chronos-2 run (needs the Chronos environment; start with `sft --smoke-test`) | to do |
| 15 | Zero-shot and classic-method baselines | to do |
| 16 | Fine-tuning: 5 shared + 70 specialist adapters per task, comparison | to do |
| 17 | Merge with `main` (Bartu's restructuring): own engine and constants, boundary assembly moved into `generate_air_defense.py` (`consecutive_future.py` no longer exists), classic runner on the model registry, scoring helpers in the Chronos runner (`run_zero_shot.py` on `main` does not import), emitter mask in `foundation_models/common/dataset.py` | done; our 59 tests and `main`'s generator, classic and window tests pass |

The generator, validator and classic runner need only numpy, pandas, PyYAML and
tabulate. The Chronos runner and its test need `torch`; real runs also need
`chronos-forecasting` and `peft` (`foundation_models/chronos2/requirements.txt`).
Tests were run with Anaconda's Python (torch, hmmlearn); `chronos-forecasting` is not installed on this machine, so no real Chronos run has been made.

---

## 14. Sources

- `air_defense_radar_parameters.pdf`: typical parameters per radar class (frequency, PRI, PW, duty cycle, PRI and frequency types). The PDF cites the NAWCWD *EW & Radar Systems Engineering Handbook*, Skolnik's *Radar Handbook*, Wiley's *ELINT* and Stimson's *Introduction to Airborne Radar*, and describes its values as typical open-literature values per class, not parameters of any specific system.
- `pulsar_radar_profiles_final.xlsx`, sheet "Varying profile": PRI shape rules (section 6).
- Class definitions: commit `c4b49a96e` on `long-seq-1024` (13 classes); the same class names are in `dataset_generator/radar_parameters.csv` on `main`.
