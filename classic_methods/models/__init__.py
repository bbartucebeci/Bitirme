"""Classical signal processing and statistical PDW forecasting models."""

from __future__ import annotations

from typing import Callable, Dict, Tuple
import numpy as np

ForecastFn = Callable[[np.ndarray, int, str], np.ndarray]


def get_model_registry() -> Dict[str, Tuple[str, ForecastFn]]:
    """Returns `{slug: (display_name, predict_fn)}` for all 14 classical models."""
    from classic_methods.models.arima import arima_forecast
    from classic_methods.models.cdif_sdif import cdif_forecast, sdif_forecast
    from classic_methods.models.exponential_smoothing import exponential_smoothing_forecast
    from classic_methods.models.forecast_combination import combination_forecast
    from classic_methods.models.hidden_markov_model import hmm_forecast
    from classic_methods.models.imm_filter import imm_forecast
    from classic_methods.models.kalman_filter import kalman_forecast
    from classic_methods.models.lomb_scargle import lomb_scargle_forecast
    from classic_methods.models.optimized_hmm import optimized_hmm_forecast
    from classic_methods.models.period_estimation import period_estimation_forecast
    from classic_methods.models.pri_transform import pri_transform_forecast
    from classic_methods.models.rolling_median import rolling_median_forecast
    from classic_methods.models.toa_grid_fit import toa_grid_forecast

    return {
        "rolling_median": ("Rolling Median (W=32)", rolling_median_forecast),
        "period_estimation": ("Period Estimation (P_max=24)", period_estimation_forecast),
        "hidden_markov_model": ("Hidden Markov Model (Baum-Welch + Viterbi)", hmm_forecast),
        "optimized_hmm": ("Optimized Hidden Markov Model", optimized_hmm_forecast),
        "kalman_filter": ("Kalman Filter Bank", kalman_forecast),
        "exponential_smoothing": ("Exponential Smoothing (AICc ETS)", exponential_smoothing_forecast),
        "arima": ("ARIMA (Box-Jenkins, AIC)", arima_forecast),
        "cdif": ("CDIF Histogram + TOA Grid", cdif_forecast),
        "sdif": ("SDIF Histogram + TOA Grid", sdif_forecast),
        "pri_transform": ("PRI Transform + TOA Grid", pri_transform_forecast),
        "toa_grid_fit": ("TOA Grid Fit (RANSAC)", toa_grid_forecast),
        "lomb_scargle": ("Lomb-Scargle + TOA Grid", lomb_scargle_forecast),
        "imm_filter": ("IMM Filter (Level/Trend/Periodic)", imm_forecast),
        "forecast_combination": ("Forecast Combination (Weighted Median)", combination_forecast),
    }
