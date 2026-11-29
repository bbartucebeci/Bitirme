# Complex PRI single-radar benchmark

Current data/results are named **new_complex_pri**; the previous production data
are **old_complex_pri**. [Canonical paths and published outputs](../DATA_LAYOUT.md).

The replacement **observed context + consecutive-source future** protocol is
documented in [CONSECUTIVE_FUTURE.md](CONSECUTIVE_FUTURE.md), including the dataset
inventory, single-copy storage, generation commands and boundary-aware loaders.
The observed-future v1 protocol below remains available for historical experiments.

This benchmark has eight source laws (`stable`, `jitter`, `stagger`,
`dwell_and_switch`, `sliding`, `sinusoidal`, `triangular_sliding`, `markov_agile`),
two profile modes, and eight error levels (`clean`, `error_lv1`â€“`error_lv7`).
The approved numerical definitions are in `configs/radar_profiles.yaml` and
`configs/error_levels.yaml`. Fixed RF is constant 9000 MHz; varying RF is sampled
once per profile and remains constant before measurement noise.

Stagger has 32 fixed levels (16â€“32 varying), with no added source PRI jitter.
Fixed levels are L[j] = 750 + 500j/31 Âµs, with the existing permutation retained.
Varying uses the existing equally spaced construction Î¼(1Â±s), but with
s ~ Uniform(0.24,0.30). Sorted source-level separation must be strictly >10 Âµs:
16.129 Âµs fixed, at least 12.387 Âµs varying for Î¼â‰¥800 and Kâ‰¤32.
This requirement applies before clock/noise; it does not assert that Â±10 Âµs
evaluation corridors are disjoint.
D&S has five ordered levels and equal dwell lengths: 32 fixed, choice of 32/48/64
varying. Triangular sliding is separate from the existing sliding ramp; its cycle
has 10 rising and 10 falling transitions without duplicate turning points.
Markov PRI has four states Aâ€“D. Fixed levels are 850/950/1050/1150 Âµs;
varying levels are Î¼ Ã— [1âˆ’s, 1âˆ’s/3, 1+s/3, 1+s] with s uniform in [0.12,0.18].
Each row of the explicit transition matrix has probability 0.70 for the next
cyclic state (Aâ†’Bâ†’Câ†’Dâ†’A) and 0.10 for each other state, including the current
state. The initial state is uniform. The matrix is doubly stochastic, so the
stationary expected PRI is 1000 Âµs (fixed) or Î¼ (varying). Its finite capture mean
is not forced.
Sinusoidal PRI uses fixed N=7.2391, or N sampled uniformly in [6.5,9.5], rejecting
exact discrete periods <=1024. All periodic types start at random source phase.

Existing clock settings/functions, receiver filters, masking/target definitions,
and the pooled fine-tuning strategy are retained. The three new source classes
use the base `Radar` clock defaults (zero); no new oscillator parameters are
invented. There is no mode switching. The interleaved scenario is not expanded.
Its existing radar constructor calls retain zero pattern phase by default.

POI and global drop are independent stages. False pulse rate and multipath are
zero at every new level. In Level 7, POI=0.75 and global drop=0.005 give nominal
combined loss 25.375%. Source patterns advance even when pulses are missed.
Losses are Bernoulli draws, not quotas imposed on each sequence.

## Output and reproducibility

The generator defaults to the separate `datasets/old_complex_pri` output root.
Nonempty single-radar destinations are rejected before CLI generation starts.
Use `--radar-type all_single` for this benchmark, not the interleaved `all` mode.
Generation keeps the existing seed 20261020 and the CRC32 per-sequence seed key.
Each error level uses the same varying profiles; source realizations and masks
are not paired across error levels because the pulse seed includes the level.

Each capture contains 1024 observed intervals and one anchor row (1025 rows).
The saved `PRI` is source PRI at retained events; `Measured_Delta_TOA` is observed
spacing. Complete source cycles have the specified mean, but partial/noisy
captures need not average to that mean. Do not normalize them after generation.
The first/remaining 70/10/20 percent of sequence IDs form train/validation/test.
For 1000 sequences this is 700/100/200; smoke tests use 7/1/2.

Newly written splits store only per-sequence CSVs. Historical combined
`sequences.csv` files remain readable; no new combined copies are produced.
`profiles.csv` records varying source definitions. `generation.csv` records each
sequence seed and actual initialization (phase or Markov initial state/source
seed). `metadata.yaml` records the effective RF mode, seed, profile definition,
and SHA256 of the canonical JSON profile configuration. PDW columns are unchanged.

## Smoke checks only

From the repository root, with the generator environment:

```powershell
python -B -m unittest dataset_generator.test_complex_pri -v
python -B -m dataset_generator.generate_datasets --radar-type all_single --profile-mode both --error-level all --pulses-per-sequence 1024 --freq-mode constant --smoke-test --output-dir datasets/complex_pri_v1_smoke
python -B -m dataset_generator.validate_datasets --datasets-root datasets/complex_pri_v1_smoke/single_radar --dataset-size 10x1024 --report datasets/complex_pri_v1_smoke_validation.json
```

Use a fresh output directory for a repeated smoke run. The above generates only
10 sequences per condition: 128 datasets, 1280 captures. Full production is a
separate operation and is not part of the smoke workflow.

With the Chronos/PyTorch environment (no model weights are loaded):

```powershell
python -B -m foundation_models.chronos2.make_window_manifest --datasets-root datasets/complex_pri_v1_smoke/single_radar --dataset-size 10x1024 --output datasets/complex_pri_v1_smoke/windows_random.json
python -B -m dataset_generator.validate_datasets --datasets-root datasets/complex_pri_v1_smoke/single_radar --dataset-size 10x1024 --check-loaders --window-manifest datasets/complex_pri_v1_smoke/windows_random.json --report datasets/complex_pri_v1_smoke_validation.json
python -B -m unittest foundation_models.chronos2.test_windows -v
```

The validator checks every CSV, split membership and historical combined CSV equality when present;
model/classical random windows are compared after the existing float32 model
conversion. All four context lengths also share the last 32 targets in tail mode.
No model training, model download or benchmark-wide inference is needed.

Training/evaluation entry points accept `--datasets-root` (the directory containing
`fixed/` and `varying/`) and `--dataset-size`. Select both explicitly for new data.
TimesFM's unified loaders still pool all selected radar/error conditions. Losses,
weights, cleaning and model algorithms are unchanged. Results for custom roots
are kept in separate namespaces. Classical context sweeps accept the same root
and a fresh window manifest. Their resumable output directory must also be fresh.
`summarize_context_sweep.py` now defaults to separate reports/plots under
`by_radar/<type>/`; error levels are not averaged. `--legacy-overview` is only
for the old five-law experiment.

## Sequence galleries

The plotter supports all eight radar types/error levels and 1024 intervals. It
creates one figure per radar/profile/channel, with all selected error levels in
separate panels (80 PNGs for the complete matrix). The same test sequence ID is
selected in every condition, defaulting to the first test ID in metadata. Anchor
rows are excluded at every capture length. Optional `--channels`, `--pulses` and
`--start` arguments allow a subset or a closer look at a window.

```powershell
python -B -m dataset_generator.plot_sequence_gallery --datasets-root <production-root>/single_radar --dataset-size 1000x1024 --first-test-id 800 --pulses 1024 --output-dir <new-gallery-directory>
```

All selected inputs are checked before output is created. CSVs are only read;
the plotter does not invoke generation and refuses a nonempty output directory.
The published production gallery is [here](../results/dataset_gallery/old_complex_pri/README.md).

---

# new_complex_pri: consecutive-source future protocol

`new_complex_pri` is the public data/output family name. The stored schema ID
remains `consecutive_future_v2` for file-format compatibility. See
[DATA_LAYOUT.md](../DATA_LAYOUT.md) for the previous `old_complex_pri` collection
and the canonical result/table locations.

The active replacement protocol uses 1024 **observed context intervals** and
up to 32 consecutive transmitted future pulses. PRI laws, clock functions,
profile distributions, noise levels, POI/global probabilities and radar types
are unchanged. False pulses, echoes and mode switching remain disabled.

## Storage: one authoritative CSV per sequence

The generator writes `train|val|test/seq_NNNN.csv` incrementally. It no longer
accumulates all sequence DataFrames in RAM or writes a second `sequences.csv`,
including when explicitly generating the older observed-future protocol.
Historical combined files remain readable through legacy fallbacks; validators
compare them when present on historical datasets. No new path requires them.

For v2, the sequence CSV itself contains the complete source PDWs through the
stored horizon. There is **no second trace file or model-facing PDW copy**.
Additional columns are:

| Column | Meaning |
|---|---|
| `source_pulse_id` | Consecutive ID assigned before receiver filtering |
| `poi_keep`, `global_keep` | Independent hypothetical receiver retention masks |
| `observed_keep` | Logical AND of both masks |
| `sequence_index` | Selected model row, or -1 for excluded source rows |
| `pulse_index` | Equals sequence_index; -1 rows are audit-only |
| `segment` | anchor, context, horizon or missed_context |

`dataset_generator.sequence_io.read_sequence_frame` selects rows with nonnegative
sequence indices and verifies their identity/order. All seven PDW fields are
selected together. Masks and source IDs are never model input channels.
`Measured_Delta_TOA` on selected rows is computed between their measured TOAs;
on unselected audit rows it retains the complete-source interval and is not
consumed by the model. The first selected row has zero delta and is the anchor.

The filename tag `1000x1056` means **1000 model sequences with 1056 selected
intervals**, not a fixed number of raw CSV rows. Each projected sequence has
1057 rows including its anchor. Raw CSVs have additional excluded source rows
when context pulses were missed. Their counts are recorded in `generation.csv`.
This preserves the dropped PDWs while avoiding duplicated PDW storage.

## Generation and boundary

1. Generate a complete measured stream through the existing engine with POI=1,
   global drop=0 and source tracking enabled. Keep existing clock, measurement,
   environment and receiver effects. Fail if receiver filtering removes or
   reorders a source ID; do not silently repair a collision.
2. Sample the configured POI/global masks using a dedicated recorded loss seed.
   Sampling all channel values before filtering gives each missing pulse a full
   PDW to restore. These are counterfactual measured values, not noiseless labels.
3. Select the first 1025 retained pulses: anchor plus 1024 context intervals.
4. If the last context source ID is k, select source IDs k+1 through k+32 for
   the future, independently of their masks. Every channel is restored together.
5. Save one CSV, the initialization, source-buffer budget, attempts and loss seed.

The modulation source continues through both segments. It is not restarted at
the boundary. The existing PRI target remains the repo's clock-adjusted source
`PRI`; PRI input remains observed Delta-TOA. Other channels retain their measured
target definitions and configured measurement noise. New realizations are not
claimed to match old dataset bytes because random-number consumption changes.

After anchor removal, C=1024 and any L<=C, H<=stored maximum use:

```python
context = selected_rows[C-L:C]
target = selected_rows[C:C+H]
```

`--window-mode boundary` is required for v2 evaluation. First/random/tail modes
are rejected because they may score a different boundary, especially at smaller H.
L=96/128/256/512/992/1024 therefore share targets; H=16 shares the first 16 targets
of H=32. To compare larger horizons, generate one dataset with a sufficiently
large maximum and slice its future prefixes, rather than regenerate for each H.

## Dataset inventory and separation

| Root | Role |
|---|---|
| `datasets/old_complex_pri` | Previous 1000x1024 production data with losses in the horizon; retained locally as the old protocol |
| `datasets/single_radar` | Older experiment data; not the new benchmark source |
| `datasets/new_complex_pri/smoke/C1024_H32` | New 10-sequence-per-condition smoke collection |
| `datasets/new_complex_pri/production/C1024_H32` | Locally generated 1000-sequence-per-condition production collection |

The generator uses a fresh root for each v2 collection and rejects nonempty
roots, so protocols or partial runs cannot be silently merged. `collection.json`
records purpose, schema, C/H budgets, seed, code hashes, selected conditions and
completion state. Interrupted collections remain `building`; evaluation rejects
them. A complete all-condition collection has 128 combinations. Sequence IDs
remain split 700/100/200 in production and 7/1/2 in smoke runs, for both profiles.

No existing dataset is moved, renamed, deleted or overwritten. `datasets/` remains
Git-ignored. No dataset or result push is part of this implementation.

## Modules using sequence files

- Generator: incremental per-sequence writer, optional v2 assembly and metadata.
- Validator: no combined file required; audits complete source records, loss draws,
  selected IDs, all restored horizon PDWs, splits and model-window alignment.
- Shared foundation-model and classical array readers: project source CSVs through
  the shared reader. Their historical combined-only fallback remains available.
- Shared unified training factories: construct v2 samples using the stored
  boundary while retaining the existing training Dataset/loss contracts.
- Legacy first-window evaluation loaders: reject v2 explicitly. Such entry points
  must use `load_split(..., window_mode='boundary')` before benchmarking v2;
  they continue reading old per-sequence datasets without a combined file.
- Chronos zero-shot runner and manifest builder: support explicit boundary mode,
  include complete input hashes, and write new results under a v2-specific root.
- Gallery: projects selected rows and marks the horizon boundary with a dotted line.

## Commands

From the repository root, with the generator environment:

```powershell
& "$env:USERPROFILE\bitirme-generator-venv\Scripts\python.exe" -B `
    -m dataset_generator.generate_datasets `
    --protocol new_complex_pri --context-intervals 1024 --max-horizon 32 `
    --radar-type all_single --profile-mode both --error-level all `
    --freq-mode constant --smoke-test
```

This uses the default **smoke** root above and refuses to overwrite it. For
repeated smoke runs, provide a fresh explicit `--output-dir`.

With the Chronos environment, validate all source records and loader contracts:

```powershell
& "$env:USERPROFILE\bitirme-chronos2-venv\Scripts\python.exe" -B `
    -m dataset_generator.validate_datasets `
    --datasets-root datasets/new_complex_pri/smoke/C1024_H32/single_radar `
    --dataset-size 10x1056 --check-loaders `
    --report datasets/new_complex_pri/smoke/C1024_H32/validation_report.json
```

For Chronos on the new protocol, explicitly use `--dataset-size 1000x1056`
(or `10x1056` for smoke) and `--window-mode boundary`. The existing L=96/256/512/992
and H=32 configuration remains usable; L=1024 is now possible too. Do not resume
an old-protocol result folder or compare the two protocols as if their targets
were identical. Full production generation and full model evaluation are
separate steps. Production was subsequently generated locally by the user.
Its collection is marked complete; the full production validator was stopped
at the user's request before writing its final report. It must not be
described as fully validated.

## Start the production Chronos zero-shot experiment

Run on `long-seq-1024` with the existing Chronos environment. This command selects
both profiles, all eight radar types and all eight error levels by default.
It uses all 200 test sequences per condition. The tasks are PRI univariate,
Frequency univariate, and five-channel multivariate input scored for PRI/RF.

```powershell
Set-Location -LiteralPath 'C:\Users\User\Desktop\DÃ‡'
if ((git branch --show-current).Trim() -ne 'long-seq-1024') {
    throw 'Aktif branch long-seq-1024 olmalÄ±.'
}

$chronosDataRoot = Join-Path (Get-Location) 'datasets\new_complex_pri\production\C1024_H32\single_radar'
$chronosOutput = Join-Path (Get-Location) ("results\chronos2\zero_shot\new_complex_pri\run_" + (Get-Date -Format 'yyyyMMdd_HHmmss'))

& "$env:USERPROFILE\bitirme-chronos2-venv\Scripts\python.exe" -u -B `
    -m foundation_models.chronos2.run_zero_shot `
    --datasets-root $chronosDataRoot `
    --dataset-size 1000x1056 `
    --profiles fixed varying `
    --tasks PRI Frequency multivariate `
    --context-lens 96 256 512 992 `
    --horizon 32 `
    --window-mode boundary `
    --plot-sequence-id seq_0800 `
    --batch-size 16 `
    --device cuda `
    --output-dir $chronosOutput

if ($LASTEXITCODE -ne 0) { throw 'Deney tamamlanamadÄ±; son hata mesajÄ±nÄ± incele.' }
Write-Host "Rapor: $chronosOutput\report.md"
```

This produces 1536 condition rows, 307200 sequence forecasts and 1536 example
PNGs. Results are separated by profile, task, context, radar type and error level.
There is no fine-tuning stage. Test-input preflight does not replace the full
generation audit. To resume an interrupted experiment, reuse the exact output
directory and arguments and add `--resume`; do not create a new timestamp.

## Acceptance checks

- Forced POI and global loss remove an entire known PDW row, including hopping RF.
- The same lost row in the future is selected with all measured fields intact.
- Source IDs prove continuity across the boundary for every radar law, including
  Markov; no receiver-induced source gaps are accepted.
- All L values share targets, all H values share context and target prefixes,
  and the declared budgets are enforced.
- One authoritative CSV per sequence; no combined copy, no second trace copy.
- Source projection masks and source IDs are excluded from the five input channels.
- Legacy observed-future tests and historical combined-file reads still work.
- The full smoke matrix, common loaders and a small real Chronos inference run
  are checked before any production run.

---

# Air Defense Radar Classes & Missing-Pulse Mask System

## 1. Overview
This document describes the 13 air-defense radar classes (`12` operational classes + `ExperimentalRadar`) added to `synthetic_data_generation/radar_generator.py` and `dataset_generator/generate_datasets.py`, along with the generator-level missing-pulse mask pipeline.

- **Uniform Parameter Sampling**: On initialization, each radar class uniformly samples `freq_mean`, `pri_mean`, `pw_mean`, `amp_mean`, and `aoa_mean` within its class bounds.
- **Uniform Regime Sampling**: Each class uniformly selects one of its allowed PRI regimes and one of its allowed `freq_mode`s (`constant`, `hopping`, `agility`). `PW` is `constant` + Gaussian noise.
- **No Missing Pulses in Radar Classes**: All 13 classes always emit complete pulse streams (`poi = 1.0`).

---

## 2. Radar Classes & Parameter Bounds
*(All classes sample `AOA` uniformly in `[0.0, 360.0]Â°` and `Amplitude` uniformly in `[-65.0, -45.0] dBm`.)*

| # | Class Name | Catalog Key | Frequency (MHz) | PRI (Âµs) | PW (Âµs) | PRI Regimes (Uniform) | RF Modes (Uniform) |
|---|---|---|---|---|---|---|---|
| 1 | `EarlyWarningRadar` | `early_warning` | `100â€“2000` | `2000â€“10000` | `5â€“1000` | `stable`, `stagger` | `constant`, `hopping` |
| 2 | `ThreeDAirSurveillanceRadar` | `three_d_air_surveillance` | `1000â€“4000` | `330â€“4000` | `1â€“400` | `stagger`, `dwell_and_switch` | `hopping` |
| 3 | `HeightFinderRadar` | `height_finder` | `2000â€“6000` | `1000â€“5000` | `1â€“5` | `stable`, `sliding` | `constant` |
| 4 | `ShoradSearchRadar` | `shorad_search` | `4000â€“12000` | `50â€“500` | `0.5â€“20` | `stagger`, `dwell_and_switch` | `agility` |
| 5 | `TrackWhileScanRadar` | `track_while_scan` | `4000â€“18000` | `200â€“1250` | `0.2â€“1.5` | `stable`, `jitter` | `constant` |
| 6 | `TargetTrackingRadar` | `target_tracking` | `8000â€“18000` | `100â€“1000` | `0.1â€“20` | `jitter`, `stable`, `dwell_and_switch` | `agility`, `constant` |
| 7 | `MultifunctionPhasedArrayRadar` | `multifunction_phased_array` | `2000â€“12000` | `5â€“2000` | `0.5â€“200` | `dwell_and_switch`, `jitter` | `agility` |
| 8 | `MissileIlluminatorRadar` | `missile_illuminator` | `8000â€“18000` | `3â€“10` | `0.5â€“3` | `stable` | `constant` |
| 9 | `GunFireControlRadar` | `gun_fire_control` | `8000â€“18000` | `65â€“330` | `0.1â€“0.5` | `stable`, `jitter` | `constant`, `agility` |
| 10 | `AirborneFireControlRadar` | `airborne_fire_control` | `8000â€“12000` | `3â€“2000` | `0.1â€“10` | `dwell_and_switch` | `agility` |
| 11 | `ActiveMissileSeekerRadar` | `active_missile_seeker` | `8000â€“18000` | `3â€“100` | `0.05â€“1` | `dwell_and_switch`, `stable` | `agility` |
| 12 | `IffInterrogatorRadar` | `iff_interrogator` | `1030â€“1090` | `2200â€“10000` | `0.25â€“0.8` | `stable` | `constant` |
| 13 | `ExperimentalRadar` | `experimental` | `100â€“18000` | `3â€“10000` | `0.05â€“1000` | `sinusoidal`, `triangular_sliding`, `markov_agile` | `constant`, `hopping`, `agility` |

---

## 3. Error Levels
Only `clean`, `error_lv1`, `error_lv2`, and `error_lv3` are active in `configs/error_levels.yaml` (`error_lv4`â€“`error_lv7` have been removed).

---

## 4. Missing-Pulse Mask System & Test Setup
Missing pulses are handled exclusively in `dataset_generator/generate_datasets.py` via `generate_air_defense_sequence_with_mask(radar_type, num_pulses, error_cfg, rng)`:
1. **`clean_df`**: Full PDW sequence generated without missing pulses (`poi = 1.0`).
2. **`mask_df`**: Boolean mask (`source_pulse_id`, `poi_keep`, `global_keep`, `observed_keep`) indicating which pulses are kept (`True`) vs. dropped (`False`).
3. **`observed_df`**: A separate DataFrame instance with missing pulses applied (`clean_df.loc[observed_keep]`) and `Measured_Delta_TOA` recomputed from observed `TOA` differences.

### Running the Test Suite
```bash
python -m pytest dataset_generator/test_air_defense_radars.py -v
```



---

## 5. Random-Process Characterization (WSS, Cyclostationarity, Autocorrelation & Cross-Correlation)

| # | Radar Class | PRI Regime(s) | WSS? | Cyclostationarity | Autocorrelation $R_{xx}(\tau)$ | Cross-Correlation Between PDW Features |
|---|---|---|---|---|---|---|
| 1 | `EarlyWarningRadar` | `stable`, `stagger` | No (stagger) / Yes (stable) | Yes (frame period $N$) | Periodic peaks at $kT_0$ or $kN$ | `PRI↔TOA` coupled; `PRI↔RF` co-periodic when `hopping`; `PW/Amp/AOA` independent |
| 2 | `ThreeDAirSurveillanceRadar` | `stagger`, `dwell_and_switch` | No | Yes (frame / dwell cycle) | Block- / multi-lag periodic | `PRI↔TOA` coupled; `PRI↔RF` co-periodic (`hopping`); `PW/Amp/AOA` independent |
| 3 | `HeightFinderRadar` | `stable`, `sliding` | No (sliding) / Yes (stable) | Yes (slide period $M$) | Sawtooth-periodic | `PRI↔TOA` coupled; `RF/PW/Amp/AOA` independent (`constant` RF) |
| 4 | `ShoradSearchRadar` | `stagger`, `dwell_and_switch` | No | Yes (frame / dwell cycle) | Multi-lag / block-periodic | `PRI↔TOA` coupled; `RF` (`agility`) uncorrelated with `PRI/PW/Amp/AOA` |
| 5 | `TrackWhileScanRadar` | `stable`, `jitter` | Yes | No (jitter) / Trivial (stable) | Impulse-like (jitter) / flat (stable) | `PRI↔TOA` coupled; `RF/PW/Amp/AOA` independent |
| 6 | `TargetTrackingRadar` | `jitter`, `stable`, `dwell_and_switch` | Mixed | Mixed (cyclic for D&S) | Impulse-like or block-periodic | `PRI↔TOA` coupled; `RF` (`agility`/`constant`) & `PW/Amp/AOA` independent |
| 7 | `MultifunctionPhasedArrayRadar` | `dwell_and_switch`, `jitter` | Mixed | Mixed (cyclic for D&S) | Block-periodic or impulse-like | `PRI↔TOA` coupled; `RF` (`agility`) & `PW/Amp/AOA` independent |
| 8 | `MissileIlluminatorRadar` | `stable` | Yes | Trivial ($N=1$) | Flat / periodic | `PRI↔TOA` coupled; `RF/PW/Amp/AOA` independent |
| 9 | `GunFireControlRadar` | `stable`, `jitter` | Yes | No (jitter) | Impulse-like or flat | `PRI↔TOA` coupled; `RF/PW/Amp/AOA` independent |
| 10 | `AirborneFireControlRadar` | `dwell_and_switch` | No | Yes (dwell cycle) | Block-periodic | `PRI↔TOA` coupled; `RF` (`agility`) & `PW/Amp/AOA` independent |
| 11 | `ActiveMissileSeekerRadar` | `dwell_and_switch`, `stable` | Mixed | Yes (D&S) | Block-periodic or flat | `PRI↔TOA` coupled; `RF` (`agility`) & `PW/Amp/AOA` independent |
| 12 | `IffInterrogatorRadar` | `stable` | Yes | Trivial ($N=1$) | Flat / periodic | `PRI↔TOA` coupled; `RF/PW/Amp/AOA` independent |
| 13 | `ExperimentalRadar` | `sinusoidal`, `triangular_sliding`, `markov_agile` | Mixed (`markov_agile` asymp. WSS) | Mixed (`sinusoidal`/`triangular` cyclic) | Oscillatory or $\lambda_2^{|\tau|}$ decay | `PRI↔TOA` coupled; `PRI↔RF` co-periodic if `hopping` + `sinusoidal`/`triangular`; `PW/Amp/AOA` independent |

---

## 6. Paired Preview Plotting (`plot_air_defense_preview.py`)
Run `python -m dataset_generator.plot_air_defense_preview` to generate sample CSVs (`*_clean.csv`, `*_mask.csv`, `*_observed.csv`) and two paired plots per radar class under `outputs/air_defense_preview/plots/`:
- **`<radar_type>.png`**: Top = unmasked `PRI` with dropped positions marked in red; Bottom = observed `Measured_Delta_TOA`.
- **`<radar_type>_omitted.png`**: Both panels aligned by **`TOA` (µs)** (`sharex=True`), showing unmasked `PRI` vs. real-life omitted-pulse `Measured_Delta_TOA` without index sliding.
