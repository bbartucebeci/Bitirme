"""Unified tests for `dataset_generator` (CSV parameters, 38 combos, physics rules, SEED=42, masks, validation).

Runs standalone (`python dataset_generator/test_dataset_generator.py`) or with pytest.
"""

from __future__ import annotations

from pathlib import Path
import sys
import tempfile

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from classic_methods.common import evaluate_method_on_datasets, extract_emitter_mask
from classic_methods.models import get_model_registry
from dataset_generator.catalog import (
    AIR_DEFENSE_RADAR_TYPES,
    DEFAULT_CONTEXT_INTERVALS,
    DEFAULT_MAX_HORIZON,
    DEFAULT_SEQUENCE_COUNT,
    ERROR_LEVELS,
    EXPERIMENTAL_RADAR_TYPES,
    MIN_LEVEL_GAP_US,
    RADAR_SPECS,
    SEED,
    list_radar_combinations,
)
from dataset_generator.generate_datasets import (
    build_single_dataset,
    generate_single_sequence,
    load_configs,
)
from dataset_generator.generate_datasets_extra import (
    build_extra_dataset,
    load_extra_configs,
)
from dataset_generator.sequence_io import read_sequence_frame
from dataset_generator.validate_datasets import validate_tree
from dataset_generator.visualize_datasets import visualize_tree


def test_catalog_separation_and_error_levels():
    assert ERROR_LEVELS == ("clean", "error_lv1", "error_lv2", "error_lv3")
    assert DEFAULT_CONTEXT_INTERVALS == 512
    assert DEFAULT_MAX_HORIZON == 64
    assert DEFAULT_SEQUENCE_COUNT == 600
    assert len(AIR_DEFENSE_RADAR_TYPES) == 12
    assert set(EXPERIMENTAL_RADAR_TYPES) == {"sinusoidal", "triangular_sliding", "markov_agile"}
    assert "experimental" not in AIR_DEFENSE_RADAR_TYPES
    assert len(list_radar_combinations("air_defense")) == 29
    assert len(list_radar_combinations("experimental")) == 9
    assert len(list_radar_combinations("all")) == 38
    assert RADAR_SPECS["iff_interrogator"].freq_bounds_mhz == (1030.0, 1030.0)
    assert RADAR_SPECS["early_warning"].aoa_noise_scale == 3.0
    assert RADAR_SPECS["active_missile_seeker"].aoa_drift_scale == 15.0
    assert RADAR_SPECS["target_tracking"].amp_bounds_dbm == (-55.0, -25.0)
    for _, spec in RADAR_SPECS.items():
        assert spec.freq_bounds_mhz[0] <= spec.freq_bounds_mhz[1]
        assert spec.pri_bounds_us[0] <= spec.pri_bounds_us[1]
        assert spec.amp_bounds_dbm[0] < spec.amp_bounds_dbm[1]
        assert spec.aoa_noise_scale > 0.0 and spec.aoa_drift_scale > 0.0
        assert 0.0 < spec.duty_max <= 1.0
        assert len(spec.pri_regimes) >= 1 and len(spec.freq_modes) >= 1


def test_seed42_reproducibility_and_physics_rules():
    errors_cfg, _, specs = load_configs()
    for rtype, regime, freq in (
        ("early_warning", "stable", "constant"),
        ("missile_illuminator", "stable", "constant"),
        ("shorad_search", "stagger", "agility"),
        ("iff_interrogator", "stable", "constant"),
        ("sinusoidal", "sinusoidal", "constant"),
        ("markov_agile", "markov_agile", "agility"),
    ):
        spec = specs[rtype]
        ctx = 256
        df_clean, rec_clean = generate_single_sequence(
            spec, errors_cfg["clean"], "clean", "seq_0000", context_intervals=ctx, max_horizon=16, seed=SEED, pri_regime=regime, freq_mode=freq
        )
        df1, rec1 = generate_single_sequence(
            spec, errors_cfg["error_lv3"], "error_lv3", "seq_0000", context_intervals=ctx, max_horizon=16, seed=SEED, pri_regime=regime, freq_mode=freq
        )
        df2, rec2 = generate_single_sequence(
            spec, errors_cfg["error_lv3"], "error_lv3", "seq_0000", context_intervals=ctx, max_horizon=16, seed=SEED, pri_regime=regime, freq_mode=freq
        )
        assert df1.equals(df2) and rec1 == rec2
        # Paired source radar across error levels
        assert rec_clean["source_seed"] == rec1["source_seed"]
        assert abs(rec1["aoa_noise_std_deg"] - errors_cfg["error_lv3"]["aoa_noise_std"] * spec.aoa_noise_scale) < 1e-6
        assert abs(rec1["aoa_drift_rate_deg_s"] - errors_cfg["error_lv3"]["aoa_drift_rate"] * spec.aoa_drift_scale) < 1e-6

        horizon = df1[df1["segment"] == "horizon"]
        assert len(horizon) == 16
        assert bool(extract_emitter_mask(horizon).all())
        assert np.array_equal(np.diff(horizon["source_pulse_id"].to_numpy()), np.ones(15, dtype=int))
        # Per-class duty_max PW constraint on true emitter pulses
        emit = df_clean[extract_emitter_mask(df_clean)]
        assert bool((emit["PW"] <= spec.duty_max * emit["PRI"] + 1e-5).all())
        if rtype == "iff_interrogator":
            assert np.allclose(emit["Frequency"].to_numpy(), 1030.0, atol=1e-4)
        if rtype == "shorad_search":
            uniq = np.sort(np.unique(np.round(emit["PRI"].to_numpy(), 3)))
            if len(uniq) > 1:
                assert float(np.min(np.diff(uniq))) >= MIN_LEVEL_GAP_US - 1e-3
        if rtype == "missile_illuminator":
            ctx_clutter = df1[df1["source_pulse_id"] < 0]
            assert len(ctx_clutter) > 0 and bool((~extract_emitter_mask(ctx_clutter)).all())


def test_end_to_end_build_validate_and_classic_ingest():
    errors_cfg, _, specs = load_configs()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "single_radar"
        build_single_dataset(
            output_root=root,
            spec=specs["early_warning"],
            error_level="error_lv2",
            error_config=errors_cfg["error_lv2"],
            sequence_count=10,
            context_intervals=64,
            max_horizon=16,
            seed=SEED,
            pri_regime="stable",
            freq_mode="constant",
        )
        build_single_dataset(
            output_root=root,
            spec=specs["sinusoidal"],
            error_level="error_lv2",
            error_config=errors_cfg["error_lv2"],
            sequence_count=10,
            context_intervals=64,
            max_horizon=16,
            seed=SEED,
            pri_regime="sinusoidal",
            freq_mode="constant",
        )

        summary = validate_tree(root, group="all", workers=2)
        assert summary["datasets_checked"] == 2
        assert summary["sequences_checked"] == 20

        # Ensure read_sequence_frame projects 1 + 64 + 16 = 81 rows cleanly
        sample_csv = root / "air_defense" / "early_warning" / "stable__constant" / "error_lv2" / "test" / "seq_0008.csv"
        proj = read_sequence_frame(sample_csv)
        assert len(proj) == 81

        # Verify seamless consumption by classic_methods runner + rel_mae_pct output
        out_dir = Path(tmp) / "classic_out"
        df_metrics = evaluate_method_on_datasets(
            method_name="Kalman Filter Bank",
            method_slug="kalman_filter",
            predict_fn=get_model_registry()["kalman_filter"][1],
            datasets_root=root,
            split="test",
            context_len=64,
            horizon_len=16,
            seed=SEED,
            results_dir=out_dir,
            save_plots=False,
        )
        assert len(df_metrics) == 2
        assert set(df_metrics["radar_type"]) == {"early_warning", "sinusoidal"}
        assert "rel_mae_pct" in df_metrics.columns
        assert set(df_metrics["combo"]) == {"stable__constant", "sinusoidal__constant"}

        # Verify visualization gallery generator
        gal_dir = Path(tmp) / "gallery"
        gal_summary = visualize_tree(
            datasets_root=root,
            output_dir=gal_dir,
            group="all",
            error_level="error_lv2",
            num_seqs=3,
            tail_context=32,
            seed=SEED,
        )
        assert gal_summary["figures_created"] == 2
        assert (gal_dir / "selection.json").is_file()


def test_extra_physics_generator_compatibility():
    errors_cfg, clock_cfg, specs = load_extra_configs()
    with tempfile.TemporaryDirectory() as tmp:
        extra_root = Path(tmp) / "single_radar_extra"
        build_extra_dataset(
            output_root=extra_root,
            spec=specs["early_warning"],
            error_level="error_lv3",
            error_config=errors_cfg["error_lv3"],
            clock_cfg=clock_cfg,
            sequence_count=10,
            context_intervals=64,
            max_horizon=16,
            seed=SEED,
            pri_regime="stable",
            freq_mode="constant",
        )
        summary = validate_tree(extra_root, group="air_defense")
        assert summary["datasets_checked"] == 1
        assert summary["sequences_checked"] == 10
        meta_path = extra_root / "air_defense" / "early_warning" / "stable__constant" / "error_lv3" / "metadata.yaml"
        assert "amp_scintillation: true" in meta_path.read_text(encoding="utf-8")
        assert "beam_centered_scan: true" in meta_path.read_text(encoding="utf-8")

        df_metrics = evaluate_method_on_datasets(
            method_name="Kalman Filter Bank",
            method_slug="kalman_filter",
            predict_fn=get_model_registry()["kalman_filter"][1],
            datasets_root=extra_root,
            split="test",
            context_len=64,
            horizon_len=16,
            seed=SEED,
            results_dir=Path(tmp) / "extra_classic_out",
            save_plots=False,
        )
        assert len(df_metrics) == 1


def main():
    for fn in (
        test_catalog_separation_and_error_levels,
        test_seed42_reproducibility_and_physics_rules,
        test_end_to_end_build_validate_and_classic_ingest,
        test_extra_physics_generator_compatibility,
    ):
        fn()
        print(f"  PASS: {fn.__name__}")
    print("\nAll dataset_generator tests passed cleanly (SEED=42)!")


if __name__ == "__main__":
    main()
