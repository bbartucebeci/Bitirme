"""Unified tests for `dataset_generator` (CSV parameters, reproducibility SEED=42, masks, validation).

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
    ERROR_LEVELS,
    EXPERIMENTAL_RADAR_TYPES,
    RADAR_SPECS,
    SEED,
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
    assert len(AIR_DEFENSE_RADAR_TYPES) == 12
    assert set(EXPERIMENTAL_RADAR_TYPES) == {"sinusoidal", "triangular_sliding", "markov_agile"}
    assert "experimental" not in AIR_DEFENSE_RADAR_TYPES
    for rtype, spec in RADAR_SPECS.items():
        assert spec.freq_bounds_mhz[0] <= spec.freq_bounds_mhz[1]
        assert spec.pri_bounds_us[0] <= spec.pri_bounds_us[1]
        assert len(spec.pri_regimes) >= 1 and len(spec.freq_modes) >= 1


def test_seed42_reproducibility_and_contiguous_horizon():
    errors_cfg, _, specs = load_configs()
    for rtype in ("early_warning", "missile_illuminator", "shorad_search", "sinusoidal", "markov_agile"):
        spec = specs[rtype]
        ctx = 256 if rtype == "missile_illuminator" else 64
        df1, rec1 = generate_single_sequence(spec, errors_cfg["error_lv3"], "error_lv3", "seq_0000", context_intervals=ctx, max_horizon=16, seed=SEED)
        df2, rec2 = generate_single_sequence(spec, errors_cfg["error_lv3"], "error_lv3", "seq_0000", context_intervals=ctx, max_horizon=16, seed=SEED)
        assert df1.equals(df2) and rec1 == rec2

        horizon = df1[df1["segment"] == "horizon"]
        assert len(horizon) == 16
        assert bool(extract_emitter_mask(horizon).all())
        assert np.array_equal(np.diff(horizon["source_pulse_id"].to_numpy()), np.ones(15, dtype=int))
        if rtype == "missile_illuminator":
            ctx_clutter = df1[df1["source_pulse_id"] < 0]
            assert len(ctx_clutter) > 0 and bool((~extract_emitter_mask(ctx_clutter)).all())


def test_end_to_end_build_validate_and_classic_ingest():
    errors_cfg, _, specs = load_configs()
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "single_radar"
        for rtype in ("early_warning", "sinusoidal"):
            build_single_dataset(
                output_root=root,
                spec=specs[rtype],
                error_level="error_lv2",
                error_config=errors_cfg["error_lv2"],
                sequence_count=10,
                context_intervals=64,
                max_horizon=16,
                seed=SEED,
            )

        summary = validate_tree(root, group="all")
        assert summary["datasets_checked"] == 2
        assert summary["sequences_checked"] == 20

        # Ensure read_sequence_frame projects 1 + 64 + 16 = 81 rows cleanly
        sample_csv = root / "air_defense" / "early_warning" / "error_lv2" / "test" / "seq_0008.csv"
        proj = read_sequence_frame(sample_csv)
        assert len(proj) == 81

        # Verify seamless consumption by classic_methods runner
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
        assert gal_summary["figures_created"] >= 2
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
        )
        summary = validate_tree(extra_root, group="air_defense")
        assert summary["datasets_checked"] == 1
        assert summary["sequences_checked"] == 10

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
        test_seed42_reproducibility_and_contiguous_horizon,
        test_end_to_end_build_validate_and_classic_ingest,
        test_extra_physics_generator_compatibility,
    ):
        fn()
        print(f"  PASS: {fn.__name__}")
    print("\nAll dataset_generator tests passed cleanly (SEED=42)!")


if __name__ == "__main__":
    main()
