from fractions import Fraction
import math
import numpy as np
import pandas as pd
from typing import Any, Dict, List, Optional

MIN_LEVEL_GAP_US = 4.0 * math.sqrt(2.0) * 1.0  # 4 * sqrt(2) * 1.0 us ~= 5.6569 us

class Radar:
    """Base transmitter model.

    The concrete radar subclasses below define the transmitter-side pulse generation
    patterns. Shared effects that are independent of radar type (environment and
    receiver distortions) are applied later by the Environment block.
    """
    def __init__(self, radar_id: str, freq_mean: float, prop_distance: float = 0.0, freq_mode: str = "constant", freq_hopping_values: Optional[List[float]] = None,
                 poi: float = 1.0, multipath_prob: float = 0.0, multipath_delay_mean: float = 1.0, multipath_delay_std: float = 0.2,
                 pw_mean: float = 1.0, amp_mean: float = -50.0, aoa_mean: float = 90.0,
                 scan_period: float = 0.0, aoa_drift_rate: float = 0.0, stretch_pw_on_multipath: bool = False,
                 clock_bias: Optional[float] = None, clock_offset: Optional[float] = None, clock_drift: Optional[float] = None,
                 jitter_k: Optional[float] = None, jitter_std: Optional[float] = None,
                 pattern_phase: int = 0, track_source_ids: bool = False,
                 rng: Optional[np.random.Generator] = None, freq_phase: int = 0, **kwargs):
        """
        Base Radar Class.
        :param pw_mean: Pulse width in microseconds.
        :param amp_mean: Amplitude in dBm.
        :param aoa_mean: Angle of arrival in degrees (0 to 360).
        :param scan_period: Time in microseconds for a full 360-degree antenna rotation (0 for static/non-scanning).
        :param aoa_drift_rate: Rate of change of AOA in degrees per second (simulating platform movement).
        :param stretch_pw_on_multipath: If True, echoes merge into the main pulse, stretching its PW.
        :param prop_distance: Propagation distance in meters (used for environmental effects).
        """
        self.rng = rng if rng is not None else np.random.default_rng()
        self.radar_id = radar_id
        self.freq_mean = freq_mean
        self.prop_distance = prop_distance
        self.freq_mode = freq_mode
        self.freq_hopping_values = freq_hopping_values if freq_hopping_values else [freq_mean]
        self.freq_phase = int(freq_phase)
        self.poi = poi
        self.multipath_prob = multipath_prob
        self.multipath_delay_mean = multipath_delay_mean
        self.multipath_delay_std = multipath_delay_std
        self.stretch_pw_on_multipath = stretch_pw_on_multipath
        
        self.pw_mean = pw_mean
        self.amp_mean = amp_mean
        self.aoa_mean = aoa_mean
        self.scan_period = scan_period
        self.scan_phase = float(self.rng.uniform(0, 360.0)) if scan_period > 0 else 0.0
        self.aoa_drift_rate = aoa_drift_rate
        self.pattern_phase = int(pattern_phase)
        self.track_source_ids = bool(track_source_ids)
        self.clock_bias = getattr(self, "clock_bias", 0.0) if clock_bias is None else float(clock_bias)
        self.clock_offset = getattr(self, "clock_offset", 0.0) if clock_offset is None else float(clock_offset)
        self.clock_drift = getattr(self, "clock_drift", 0.0) if clock_drift is None else float(clock_drift)
        self.jitter_k = getattr(self, "jitter_k", 0.0) if jitter_k is None else float(jitter_k)
        self.jitter_std = getattr(self, "jitter_std", 0.0) if jitter_std is None else float(jitter_std)

    def _generate_frequencies(
        self,
        num_pulses: int,
        freq_noise_std: float = 0.0,
        freq_rng: Optional[np.random.Generator] = None,
        noise_rng: Optional[np.random.Generator] = None,
    ) -> np.ndarray:
        fr = freq_rng if freq_rng is not None else self.rng
        nr = noise_rng if noise_rng is not None else self.rng
        if self.freq_mode == "constant":
            freqs = np.full(num_pulses, self.freq_mean, dtype=np.float64)
        elif self.freq_mode == "hopping":
            table = np.asarray(self.freq_hopping_values, dtype=np.float64)
            freqs = table[(np.arange(num_pulses) + self.freq_phase) % len(table)]
        elif self.freq_mode == "agility":
            freqs = np.asarray(fr.choice(self.freq_hopping_values, num_pulses), dtype=np.float64)
        else:
            freqs = np.full(num_pulses, self.freq_mean, dtype=np.float64)

        if freq_noise_std > 0:
            freqs = freqs + nr.normal(0, freq_noise_std, num_pulses)

        return freqs

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0,
                      meas_rng: Optional[np.random.Generator] = None) -> pd.DataFrame:
        raise NotImplementedError("This method should be overridden by subclasses")

    def _finalize_df(self, toas: np.ndarray, pris: np.ndarray, duration: float, start_time: float, 
                     toa_noise_std: float, freq_noise_std: float,
                     pw_noise_std: float, amp_noise_std: float, aoa_noise_std: float,
                     meas_rng: Optional[np.random.Generator] = None) -> pd.DataFrame:
        nr = meas_rng if meas_rng is not None else self.rng
        freq_source_seed = getattr(self, "freq_seed", None)
        freq_rng = np.random.default_rng(freq_source_seed) if freq_source_seed is not None else self.rng
        clk_rng = np.random.default_rng(getattr(self, "clock_seed", None)) if getattr(self, "clock_seed", None) is not None else self.rng

        # 1. Filter by duration
        valid_idx = toas <= (start_time + duration)
        toas = toas[valid_idx]
        pris = pris[valid_idx]
        num_pulses = len(toas)
        
        # 2. Generate frequencies BEFORE POI drop, so the internal hopper state advances cleanly.
        freqs = self._generate_frequencies(num_pulses, freq_noise_std, freq_rng=freq_rng, noise_rng=nr)

        # 3. Apply the shared transmitter clock-noise model to the pulse timing law.
        pris = apply_transmitter_clock_noise(
            pris,
            self.clock_bias,
            self.clock_offset,
            self.clock_drift,
            self.jitter_k,
            self.jitter_std,
            rng=clk_rng,
        )
        toas = start_time + np.cumsum(pris) - pris[0]

        # 4. Apply Emitter-Level POI (Missing Pulses)
        if self.poi < 1.0:
            intercepted = nr.random(num_pulses) < self.poi
            toas = toas[intercepted]
            pris = pris[intercepted]
            freqs = freqs[intercepted]
            num_pulses = len(toas)

        if toa_noise_std > 0 and num_pulses > 0:
            toas += nr.normal(0, toa_noise_std, num_pulses)
            
        # Generate Secondary Parameters
        pws = nr.normal(self.pw_mean, pw_noise_std, num_pulses) if pw_noise_std > 0 else np.full(num_pulses, self.pw_mean)
        pws = np.maximum(0.01, pws) # Ensure PW is positive
        
        # Baseline Amplitude and AOA
        amps = np.full(num_pulses, self.amp_mean)
        aoas = np.full(num_pulses, self.aoa_mean)
        
        # Apply Antenna Scan Pattern for Amplitude Modulations (Sinc^2 shape)
        if self.scan_period > 0 and num_pulses > 0:
            # Calculate angle relative to receiver, adding the random starting phase
            theta = (((toas % self.scan_period) / self.scan_period) * 360.0 + self.scan_phase) % 360.0
            theta[theta > 180] -= 360.0
            
            beam_width = 5.0 # Degrees to first null
            x = theta / beam_width
            # np.sinc(x) is sin(pi*x)/(pi*x)
            sinc_val = np.sinc(x)
            gain = 20.0 * np.log10(np.abs(sinc_val) + 1e-5) # 20*log10(sinc) = 10*log10(sinc^2)
            gain = np.maximum(gain, -40.0) # Floor at -40 dB
            amps += gain
            
        # Apply Kinematic AOA Drift
        if self.aoa_drift_rate != 0 and num_pulses > 0:
            # aoa_drift_rate is in degrees per second, TOA is in microseconds
            aoas += self.aoa_drift_rate * (toas / 1_000_000.0)
            
        # Add measurement noise
        if amp_noise_std > 0 and num_pulses > 0:
            amps += nr.normal(0, amp_noise_std, num_pulses)
        if aoa_noise_std > 0 and num_pulses > 0:
            aoas = (aoas + nr.normal(0, aoa_noise_std, num_pulses)) % 360.0
        
        df = pd.DataFrame({
            "Radar_ID": self.radar_id,
            "TOA": toas,
            "PRI": pris,
            "Frequency": freqs,
            "PW": pws,
            "Amplitude": amps,
            "AOA": aoas
        })
        if self.track_source_ids:
            if self.poi != 1.0 or self.multipath_prob != 0.0:
                raise ValueError("Source tracing requires a complete emitter stream without POI loss or echoes")
            df["source_pulse_id"] = np.arange(num_pulses, dtype=int)
        
        # Apply Emitter-Level Multipath Echoes
        if self.multipath_prob > 0 and num_pulses > 0:
            echo_mask = nr.random(num_pulses) < self.multipath_prob
            num_echoes = int(np.sum(echo_mask))
            if num_echoes > 0:
                delays = nr.normal(self.multipath_delay_mean, self.multipath_delay_std, num_echoes)
                delays = np.abs(delays)
                
                if self.stretch_pw_on_multipath:
                    # Echo merges with main pulse, stretching its Pulse Width
                    # Using loc to safely modify the DataFrame
                    df.loc[echo_mask, 'PW'] += delays
                else:
                    # Create separate delayed echo pulses
                    echo_toas = toas[echo_mask] + delays
                    echo_freqs = freqs[echo_mask] + (nr.normal(0, freq_noise_std, num_echoes) if freq_noise_std > 0 else 0.0)
                    
                    # Echoes: Same PW, lower Amplitude, random AOA
                    echo_pws = pws[echo_mask] + nr.normal(0, 0.05, num_echoes) # Slight distortion in PW
                    echo_amps = amps[echo_mask] - nr.uniform(5.0, 15.0, num_echoes) # 5 to 15 dB lower
                    echo_aoas = nr.uniform(0.0, 360.0, num_echoes) # Completely random AOA
                    
                    echo_df = pd.DataFrame({
                        "Radar_ID": self.radar_id + "_ECHO", 
                        "TOA": echo_toas,
                        "PRI": 0.0, 
                        "Frequency": echo_freqs,
                        "PW": echo_pws,
                        "Amplitude": echo_amps,
                        "AOA": echo_aoas
                    })
                    df = pd.concat([df, echo_df], ignore_index=True)
                
        df = df.sort_values("TOA").reset_index(drop=True)
        return df


# ---------------------------------------------------------------------------
# Shared transmitter clock-noise function
# ---------------------------------------------------------------------------


def apply_transmitter_clock_noise(periods: np.ndarray, clock_bias: float = 0.0,
                                 clock_offset: float = 0.0,
                                 clock_drift: float = 0.0,
                                 jitter_k: float = 0.0,
                                 jitter_std: float = 0.0,
                                 rng: Optional[np.random.Generator] = None) -> np.ndarray:
    t = np.asarray(periods, dtype=float)
    jitter = np.zeros_like(t, dtype=float)
    if jitter_std > 0.0 or jitter_k != 0.0:
        draw_fn = rng.normal if rng is not None else np.random.normal
        for i in range(1, t.size):
            jitter[i] = jitter_k * jitter[i - 1] + draw_fn(0.0, jitter_std)
    return t + clock_bias - clock_offset * t - 0.5 * clock_drift * t ** 2 + jitter


def apply_environmental_impacts(df: pd.DataFrame, N: float = 0.0, rain: 
                                bool = False, fog_intensity: float = 0.0, prop_distance: float = 0.0) -> pd.DataFrame:
    """Apply a single shared environment effect to all PDW fields.

    The environment is intentionally modeled centrally so every radar object in
    the same environment is perturbed in the same way, without introducing
    radar-specific handling or parameter knobs before the effect is specified.

    This function only models the delta of the environment effect,
    the measurement noise has been implemented elsewhere.

    N: radio refractivity
    rain: rain intensity parameter for attenuation
    prop_distance: Propagation distance in meters
    fog_intensity: Fog intensity parameter for attenuation(float) (0:none, 1:light, 2:moderate, 3:dense)
    """
    c = 3e8  # Speed of light in m/s

    radio_refractivity = 1.0 + N * 1e-6  # assumed fixed for the entire propagation path
    TOA_shift = radio_refractivity * prop_distance / c * 1e6  # Convert to microseconds

    if df.empty:
        return df.copy()

    out = df.copy()

    # AOA shift: apply a common refractivity-driven angular distortion to all
    # AOA values before the other environmental attenuation terms are applied.
    aoa_shift = (radio_refractivity - 1.0) * out["AOA"]
    out["AOA"] = (out["AOA"] + aoa_shift) % 360.0

    if rain:
        # Rain attenuation model (simplified)
        rain_attenuation_db = 0.1 * prop_distance / 1000.0  # dB/km
        out["Amplitude"] -= rain_attenuation_db

    if fog_intensity > 0.0:
        # Fog attenuation model (simplified)
        fog_attenuation_db = 0.05 * fog_intensity * prop_distance / 1000.0  # dB/km
        out["Amplitude"] -= fog_attenuation_db

    out["TOA"] += TOA_shift
    return out


# ---------------------------------------------------------------------------
class SourceLawRadar(Radar):
    """New source laws enter the existing clock/POI/receiver pipeline unchanged.

    These new types use the base Radar clock defaults (zero). Existing classes'
    clock settings and the shared clock function are not changed.
    """

    def generate_pdws(self, duration: float, start_time: float = 0.0,
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0,
                      aoa_noise_std: float = 1.0,
                      meas_rng: Optional[np.random.Generator] = None) -> pd.DataFrame:
        # The lower bound guarantees sufficient source events, at any phase/state.
        count = int(np.ceil(duration / self.minimum_pri)) + 2
        pris = self.source_pris(count)
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std,
                                 freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std, meas_rng=meas_rng)


# ---------------------------------------------------------------------------
# Air Defense Radar Classes (12 Operational Classes + Experimental)
# Each class uniformly samples its numerical parameters within its bounds and
# enforces Varying-sheet PRI shape rules, level spacing >= 5.66 us, and PDF duty cap.
# ---------------------------------------------------------------------------

def _draw_varying_pri_shape(
    regime: str,
    mu: float,
    rng: np.random.Generator,
    min_gap_us: float = MIN_LEVEL_GAP_US,
) -> Optional[Dict[str, Any]]:
    """Draws a PRI modulation shape satisfying Varying-sheet rules and G >= min_gap_us."""
    if regime == "stable":
        return {"levels_us": [mu], "phase": 0}
    if regime == "jitter":
        return {"r": float(rng.uniform(0.04, 0.08))}
    s = float(rng.uniform(0.12, 0.18))
    if regime == "stagger":
        k_drawn = int(rng.integers(16, 33))
        k = min(k_drawn, int(math.floor(2.0 * s * mu / min_gap_us)) + 1)
        if k < 2:
            return None
        levels = np.linspace(mu * (1.0 - s), mu * (1.0 + s), k)
        order = rng.permutation(k)
        return {
            "s": s,
            "K_drawn": k_drawn,
            "K": int(k),
            "levels_us": levels[order].tolist(),
            "phase": int(rng.integers(k)),
        }
    if regime == "dwell_and_switch":
        dwell = int(rng.choice([32, 48, 64]))
        if s * mu / 2.0 >= min_gap_us:
            factors = [1.0 - s, 1.0 + s / 2.0, 1.0 - s / 2.0, 1.0 + s, 1.0]
        elif s * mu >= min_gap_us:
            factors = [1.0 - s, 1.0 + s, 1.0]
        elif 2.0 * s * mu >= min_gap_us:
            factors = [1.0 - s, 1.0 + s]
        else:
            return None
        return {
            "s": s,
            "pulses_per_dwell": dwell,
            "K": len(factors),
            "levels_us": [mu * f for f in factors],
            "phase": int(rng.integers(len(factors) * dwell)),
        }
    if regime == "sliding":
        ramp = int(rng.choice([12, 16, 20]))
        if 2.0 * s * mu / (ramp - 1) < min_gap_us:
            return None
        return {
            "s": s,
            "K": ramp,
            "levels_us": np.linspace(mu * (1.0 - s), mu * (1.0 + s), ramp).tolist(),
            "phase": int(rng.integers(ramp)),
        }
    if regime == "sinusoidal":
        if s * mu < min_gap_us:
            return None
        for _ in range(10000):
            period_n = float(rng.uniform(6.5, 9.5))
            if Fraction(str(period_n)).numerator >= 1025:
                break
        else:
            return None
        return {
            "s": s,
            "period_N": period_n,
            "phase_rad": float(rng.uniform(0.0, 2.0 * np.pi)),
        }
    if regime == "triangular_sliding":
        steps = 10
        if 2.0 * s * mu / steps < min_gap_us:
            return None
        lo, hi = mu * (1.0 - s), mu * (1.0 + s)
        cycle = np.r_[np.linspace(lo, hi, steps, endpoint=False), np.linspace(hi, lo, steps, endpoint=False)]
        return {
            "s": s,
            "K": len(cycle),
            "levels_us": cycle.tolist(),
            "phase": int(rng.integers(len(cycle))),
        }
    if regime == "markov_agile":
        if (2.0 * s * mu / 3.0) < min_gap_us:
            return None
        levels = [mu * (1.0 - s), mu * (1.0 - s / 3.0), mu * (1.0 + s / 3.0), mu * (1.0 + s)]
        return {
            "s": s,
            "K": 4,
            "levels_us": levels,
            "initial_state": int(rng.integers(4)),
        }
    raise ValueError(f"Unknown PRI regime: {regime}")


class AirDefenseRadar(SourceLawRadar):
    """Base class for air-defense radar classes with Varying-sheet rules, level spacing, and PDF duty cap."""

    FREQ_BOUNDS_MHZ: tuple[float, float] = (8900.0, 9100.0)
    PRI_BOUNDS_US: tuple[float, float] = (800.0, 1200.0)
    PW_BOUNDS_US: tuple[float, float] = (1.0, 2.0)
    AMP_BOUNDS_DBM: tuple[float, float] = (-65.0, -45.0)
    AOA_BOUNDS_DEG: tuple[float, float] = (0.0, 360.0)
    DUTY_MAX: float = 0.25
    PRI_REGIMES: tuple[str, ...] = ("stable",)
    FREQ_MODES: tuple[str, ...] = ("constant",)

    def __init__(self, radar_id: str = "R_AD", rng: Optional[np.random.Generator] = None, **kwargs):
        rng = rng if rng is not None else np.random.default_rng()
        kwargs.pop("poi", None)
        pri_bounds = tuple(kwargs.pop("pri_bounds_us", self.PRI_BOUNDS_US))
        freq_bounds = tuple(kwargs.pop("freq_bounds_mhz", self.FREQ_BOUNDS_MHZ))
        pw_bounds = tuple(kwargs.pop("pw_bounds_us", self.PW_BOUNDS_US))
        amp_bounds = tuple(kwargs.pop("amp_bounds_dbm", self.AMP_BOUNDS_DBM))
        aoa_bounds = tuple(kwargs.pop("aoa_bounds_deg", self.AOA_BOUNDS_DEG))
        duty_max = float(kwargs.pop("duty_max", self.DUTY_MAX))
        min_gap_us = float(kwargs.pop("min_gap_us", MIN_LEVEL_GAP_US))

        self.pri_regime = str(kwargs.pop("pri_regime", rng.choice(self.PRI_REGIMES)))
        freq_mode = str(kwargs.pop("freq_mode", rng.choice(self.FREQ_MODES)))

        fixed_pri = kwargs.pop("pri_mean", None)
        shape: Optional[Dict[str, Any]] = None
        base_pri = float(fixed_pri) if fixed_pri is not None else 0.0
        for _ in range(10000):
            cand_mu = float(fixed_pri) if fixed_pri is not None else float(rng.uniform(*pri_bounds))
            shape = _draw_varying_pri_shape(self.pri_regime, cand_mu, rng, min_gap_us=min_gap_us)
            if shape is not None:
                base_pri = cand_mu
                break
        if shape is None:
            raise ValueError(f"{radar_id}/{self.pri_regime}: failed to satisfy level-spacing rule")

        f_lo, f_hi = float(freq_bounds[0]), float(freq_bounds[1])
        freq_mean = float(kwargs.pop("freq_mean", f_lo if f_lo == f_hi else rng.uniform(f_lo, f_hi)))

        pw_lo, pw_hi = float(pw_bounds[0]), float(pw_bounds[1])
        pw_cap = max(pw_lo, min(pw_hi, duty_max * base_pri))
        pw_mean = float(kwargs.pop("pw_mean", pw_lo if pw_lo == pw_cap else rng.uniform(pw_lo, pw_cap)))

        amp_mean = float(kwargs.pop("amp_mean", rng.uniform(*amp_bounds)))
        aoa_mean = float(kwargs.pop("aoa_mean", rng.uniform(*aoa_bounds)))

        freq_phase = 0
        if "freq_hopping_values" not in kwargs and freq_mode in ("hopping", "agility"):
            step = max(5.0, 0.02 * freq_mean)
            kwargs["freq_hopping_values"] = [
                max(1.0, freq_mean + (i - 1.5) * step) for i in range(4)
            ]
            if freq_mode == "hopping":
                freq_phase = int(rng.integers(4))

        source_seed = int(rng.integers(0, 2**31 - 1))
        freq_seed = int(rng.integers(0, 2**31 - 1))
        clock_seed = int(rng.integers(0, 2**31 - 1))

        super().__init__(
            radar_id=radar_id,
            freq_mean=freq_mean,
            freq_mode=freq_mode,
            pw_mean=pw_mean,
            amp_mean=amp_mean,
            aoa_mean=aoa_mean,
            poi=1.0,
            rng=rng,
            freq_phase=freq_phase,
            **kwargs,
        )
        self.base_pri = base_pri
        self.duty_max = duty_max
        self.shape_info = shape
        self.source_seed = source_seed
        self.freq_seed = freq_seed
        self.clock_seed = clock_seed
        s_val = float(shape.get("s", shape.get("r", 0.25)))
        self.minimum_pri = max(1.0, (1.0 - min(0.5, 2.0 * s_val)) * base_pri)

    def source_pris(self, count: int) -> np.ndarray:
        if count <= 0:
            return np.empty(0, dtype=float)
        rng = np.random.default_rng(self.source_seed)
        regime = self.pri_regime
        shape = self.shape_info

        if regime == "stable":
            return np.full(count, self.base_pri, dtype=float)
        if regime == "jitter":
            std = float(shape["r"]) * self.base_pri
            return np.maximum(1.0, rng.normal(self.base_pri, std, count))
        if regime in ("stagger", "sliding", "triangular_sliding"):
            levels = np.asarray(shape["levels_us"], dtype=float)
            phase = int(shape["phase"])
            return levels[(np.arange(count) + phase) % len(levels)]
        if regime == "dwell_and_switch":
            levels = np.asarray(shape["levels_us"], dtype=float)
            dwell = int(shape["pulses_per_dwell"])
            phase = int(shape["phase"])
            idx = ((np.arange(count) + phase) // dwell) % len(levels)
            return levels[idx]
        if regime == "sinusoidal":
            s = float(shape["s"])
            period_n = float(shape["period_N"])
            phase_rad = float(shape["phase_rad"])
            return self.base_pri * (1.0 + s * np.sin(2.0 * np.pi * np.arange(count) / period_n + phase_rad))
        if regime == "markov_agile":
            levels = np.asarray(shape["levels_us"], dtype=float)
            tm = np.array([
                [0.10, 0.70, 0.10, 0.10],
                [0.10, 0.10, 0.70, 0.10],
                [0.10, 0.10, 0.10, 0.70],
                [0.70, 0.10, 0.10, 0.10],
            ], dtype=float)
            cumulative = np.cumsum(tm, axis=1)
            cumulative[:, -1] = 1.0
            states = np.empty(count, dtype=int)
            states[0] = int(shape["initial_state"])
            for i, draw in enumerate(rng.random(count - 1), start=1):
                states[i] = np.searchsorted(cumulative[states[i - 1]], draw, side="right")
            return levels[states]
        raise ValueError(f"Unknown PRI regime: {regime}")


class EarlyWarningRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (100.0, 2000.0)
    PRI_BOUNDS_US = (2000.0, 10000.0)
    PW_BOUNDS_US = (5.0, 1000.0)
    PRI_REGIMES = ("stable", "stagger")
    FREQ_MODES = ("constant", "hopping")


class ThreeDAirSurveillanceRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (1000.0, 4000.0)
    PRI_BOUNDS_US = (330.0, 4000.0)
    PW_BOUNDS_US = (1.0, 400.0)
    PRI_REGIMES = ("stagger", "dwell_and_switch")
    FREQ_MODES = ("hopping",)


class HeightFinderRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (2000.0, 6000.0)
    PRI_BOUNDS_US = (1000.0, 5000.0)
    PW_BOUNDS_US = (1.0, 5.0)
    PRI_REGIMES = ("stable", "sliding")
    FREQ_MODES = ("constant",)


class ShoradSearchRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (4000.0, 12000.0)
    PRI_BOUNDS_US = (50.0, 500.0)
    PW_BOUNDS_US = (0.5, 20.0)
    PRI_REGIMES = ("stagger", "dwell_and_switch")
    FREQ_MODES = ("agility",)


class TrackWhileScanRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (4000.0, 18000.0)
    PRI_BOUNDS_US = (200.0, 1250.0)
    PW_BOUNDS_US = (0.2, 1.5)
    PRI_REGIMES = ("stable", "jitter")
    FREQ_MODES = ("constant",)


class TargetTrackingRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (8000.0, 18000.0)
    PRI_BOUNDS_US = (100.0, 1000.0)
    PW_BOUNDS_US = (0.1, 20.0)
    PRI_REGIMES = ("jitter", "stable", "dwell_and_switch")
    FREQ_MODES = ("agility", "constant")


class MultifunctionPhasedArrayRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (2000.0, 12000.0)
    PRI_BOUNDS_US = (5.0, 2000.0)
    PW_BOUNDS_US = (0.5, 200.0)
    PRI_REGIMES = ("dwell_and_switch", "jitter")
    FREQ_MODES = ("agility",)


class MissileIlluminatorRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (8000.0, 18000.0)
    PRI_BOUNDS_US = (3.0, 10.0)
    PW_BOUNDS_US = (0.5, 3.0)
    PRI_REGIMES = ("stable",)
    FREQ_MODES = ("constant",)


class GunFireControlRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (8000.0, 18000.0)
    PRI_BOUNDS_US = (65.0, 330.0)
    PW_BOUNDS_US = (0.1, 0.5)
    PRI_REGIMES = ("stable", "jitter")
    FREQ_MODES = ("constant", "agility")


class AirborneFireControlRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (8000.0, 12000.0)
    PRI_BOUNDS_US = (3.0, 2000.0)
    PW_BOUNDS_US = (0.1, 10.0)
    PRI_REGIMES = ("dwell_and_switch",)
    FREQ_MODES = ("agility",)


class ActiveMissileSeekerRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (8000.0, 18000.0)
    PRI_BOUNDS_US = (3.0, 100.0)
    PW_BOUNDS_US = (0.05, 1.0)
    PRI_REGIMES = ("dwell_and_switch", "stable")
    FREQ_MODES = ("agility",)


class IffInterrogatorRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (1030.0, 1030.0)
    PRI_BOUNDS_US = (2200.0, 10000.0)
    PW_BOUNDS_US = (0.25, 0.8)
    DUTY_MAX = 0.001
    PRI_REGIMES = ("stable",)
    FREQ_MODES = ("constant",)


class ExperimentalRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (100.0, 18000.0)
    PRI_BOUNDS_US = (3.0, 10000.0)
    PW_BOUNDS_US = (0.05, 1000.0)
    PRI_REGIMES = ("sinusoidal", "triangular_sliding", "markov_agile")
    FREQ_MODES = ("constant", "hopping", "agility")


AIR_DEFENSE_RADAR_CLASSES = {
    "early_warning": EarlyWarningRadar,
    "three_d_air_surveillance": ThreeDAirSurveillanceRadar,
    "height_finder": HeightFinderRadar,
    "shorad_search": ShoradSearchRadar,
    "track_while_scan": TrackWhileScanRadar,
    "target_tracking": TargetTrackingRadar,
    "multifunction_phased_array": MultifunctionPhasedArrayRadar,
    "missile_illuminator": MissileIlluminatorRadar,
    "gun_fire_control": GunFireControlRadar,
    "airborne_fire_control": AirborneFireControlRadar,
    "active_missile_seeker": ActiveMissileSeekerRadar,
    "iff_interrogator": IffInterrogatorRadar,
    "experimental": ExperimentalRadar,
}
