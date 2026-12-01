# `synthetic_data_generation/` — Physics & Radar Pulse Simulation Engine

Core physical simulation layer producing raw Pulse Description Words (PDWs): `TOA`, `PRI`, `Frequency`, `PW`, `Amplitude`, `AOA`, `Radar_ID`.

## Files
- `__init__.py`: Re-exports `Radar`, `Environment`, and air-defense radar classes from `radar_generator.py`.
- `radar_generator.py`:
  - `Radar`: Original physics generator supporting fixed/varying PRI laws (`stable`, `jitter`, `stagger`, `dwell_and_switch`, `sliding`, `sinusoidal`, `triangular_sliding`, `markov_agile`), RF modes (`constant`, `hopping`, `agility`), IEEE 1139 oscillator clock model (`apply_transmitter_clock_noise`), antenna scan modulation, propagation attenuation/refractivity (`apply_environmental_impacts`), and receiver POI/multipath/colliding pulse logic.
  - `AIR_DEFENSE_RADAR_CLASSES` (12 operational + `ExperimentalRadar` = 13 classes): Always emit complete pulse streams (`poi = 1.0`) using `radar_id = f"R_{radar_type.upper()}"`. Generator-level dropout masks are applied downstream in `dataset_generator/generate_datasets.py`.
- `demo.ipynb`: Interactive physics/antenna-pattern exploration notebook.

## Integration Contracts
- `Radar_ID` values on air-defense emissions take `R_<UPPER_CLASS_NAME>` (not `"R_SINGLE"`). Downstream loaders must NOT hardcode `"R_SINGLE"` as the only valid emitter ID.
