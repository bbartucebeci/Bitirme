import numpy as np
import pandas as pd
from typing import List, Optional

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
                 pattern_phase: int = 0, track_source_ids: bool = False, **kwargs):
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
        self.radar_id = radar_id
        self.freq_mean = freq_mean
        self.prop_distance = prop_distance
        self.freq_mode = freq_mode
        self.freq_hopping_values = freq_hopping_values if freq_hopping_values else [freq_mean]
        self.poi = poi
        self.multipath_prob = multipath_prob
        self.multipath_delay_mean = multipath_delay_mean
        self.multipath_delay_std = multipath_delay_std
        self.stretch_pw_on_multipath = stretch_pw_on_multipath
        
        self.pw_mean = pw_mean
        self.amp_mean = amp_mean
        self.aoa_mean = aoa_mean
        self.scan_period = scan_period
        self.scan_phase = np.random.uniform(0, 360.0) if scan_period > 0 else 0.0
        self.aoa_drift_rate = aoa_drift_rate
        self.pattern_phase = int(pattern_phase)
        self.track_source_ids = bool(track_source_ids)
        self.clock_bias = getattr(self, "clock_bias", 0.0)
        self.clock_offset = getattr(self, "clock_offset", 0.0)
        self.clock_drift = getattr(self, "clock_drift", 0.0)
        self.jitter_k = getattr(self, "jitter_k", 0.0)
        self.jitter_std = getattr(self, "jitter_std", 0.0)

    def _generate_frequencies(self, num_pulses: int, freq_noise_std: float = 0.0) -> np.ndarray:
        if self.freq_mode == "constant":
            freqs = np.full(num_pulses, self.freq_mean)
        elif self.freq_mode == "hopping":
            cycles = np.tile(self.freq_hopping_values, int(np.ceil(num_pulses / len(self.freq_hopping_values))))
            freqs = cycles[:num_pulses]
        elif self.freq_mode == "agility":
            freqs = np.random.choice(self.freq_hopping_values, num_pulses)
        else:
            freqs = np.full(num_pulses, self.freq_mean)
        
        if freq_noise_std > 0:
            freqs += np.random.normal(0, freq_noise_std, num_pulses)
        
        return freqs

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        raise NotImplementedError("This method should be overridden by subclasses")

    def _finalize_df(self, toas: np.ndarray, pris: np.ndarray, duration: float, start_time: float, 
                     toa_noise_std: float, freq_noise_std: float,
                     pw_noise_std: float, amp_noise_std: float, aoa_noise_std: float) -> pd.DataFrame:
        
        # 1. Filter by duration
        valid_idx = toas <= (start_time + duration)
        toas = toas[valid_idx]
        pris = pris[valid_idx]
        num_pulses = len(toas)
        
        # 2. Generate frequencies BEFORE POI drop, so the internal hopper state advances correctly!
        freqs = self._generate_frequencies(num_pulses, freq_noise_std)

        # 3. Apply the shared transmitter clock-noise model to the pulse timing law.
        pris = apply_transmitter_clock_noise(
            pris,
            self.clock_bias,
            self.clock_offset,
            self.clock_drift,
            self.jitter_k,
            self.jitter_std,
        )
        toas = start_time + np.cumsum(pris) - pris[0]

        # 4. Apply Emitter-Level POI (Missing Pulses)
        if self.poi < 1.0:
            intercepted = np.random.rand(num_pulses) < self.poi
            toas = toas[intercepted]
            pris = pris[intercepted]
            freqs = freqs[intercepted]
            num_pulses = len(toas)

        if toa_noise_std > 0 and num_pulses > 0:
            toas += np.random.normal(0, toa_noise_std, num_pulses)
            
        # Generate Secondary Parameters
        pws = np.random.normal(self.pw_mean, pw_noise_std, num_pulses)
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
        amps += np.random.normal(0, amp_noise_std, num_pulses)
        aoas = (aoas + np.random.normal(0, aoa_noise_std, num_pulses)) % 360.0
        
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
            echo_mask = np.random.rand(num_pulses) < self.multipath_prob
            num_echoes = np.sum(echo_mask)
            if num_echoes > 0:
                delays = np.random.normal(self.multipath_delay_mean, self.multipath_delay_std, num_echoes)
                delays = np.abs(delays)
                
                if self.stretch_pw_on_multipath:
                    # Echo merges with main pulse, stretching its Pulse Width
                    # Using loc to safely modify the DataFrame
                    df.loc[echo_mask, 'PW'] += delays
                else:
                    # Create separate delayed echo pulses
                    echo_toas = toas[echo_mask] + delays
                    echo_freqs = freqs[echo_mask] + np.random.normal(0, freq_noise_std, num_echoes)
                    
                    # Echoes: Same PW, lower Amplitude, random AOA
                    echo_pws = pws[echo_mask] + np.random.normal(0, 0.05, num_echoes) # Slight distortion in PW
                    echo_amps = amps[echo_mask] - np.random.uniform(5.0, 15.0, num_echoes) # 5 to 15 dB lower
                    echo_aoas = np.random.uniform(0.0, 360.0, num_echoes) # Completely random AOA
                    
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
                                 jitter_std: float = 0.0) -> np.ndarray:
    t = np.asarray(periods, dtype=float)
    jitter = np.zeros_like(t, dtype=float)
    for i in range(1, t.size):
        jitter[i] = jitter_k * jitter[i - 1] + np.random.normal(0.0, jitter_std)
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
# Pulse regime block
# ---------------------------------------------------------------------------

class StableRadar(Radar):

    clock_bias = 2.0e-6
    clock_offset = 1.0e-6
    clock_drift = 5.0e-14
    jitter_k = 0.9
    jitter_std = 1.0e-7

    def __init__(self, radar_id: str, pri: float, freq_mean: float, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.pri = pri

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        num_pulses_est = int(np.ceil(duration / self.pri)) + 2
        pris = np.full(num_pulses_est, self.pri)
        toas = start_time + np.cumsum(pris) - self.pri
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std, freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


class JitterRadar(Radar):
    clock_bias = 2.0e-6
    clock_offset = 2.0e-6
    clock_drift = 1.0e-13
    jitter_k = 0.9
    jitter_std = 1.0e-7

    def __init__(self, radar_id: str, pri_mean: float, pri_jitter_std: float, freq_mean: float, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.pri_mean = pri_mean
        self.pri_jitter_std = pri_jitter_std

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        num_pulses_est = int(np.ceil(duration / max(1.0, (self.pri_mean - self.pri_jitter_std*3)))) + 5
        pris = np.random.normal(self.pri_mean, self.pri_jitter_std, num_pulses_est)
        pris = np.maximum(pris, 1.0) # Prevent negative PRIs
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std, freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


class StaggerRadar(Radar):
    clock_bias = 5.0e-7
    clock_offset = 3.0e-6
    clock_drift = 8.0e-14
    jitter_k = 0.8
    jitter_std = 1.5e-7

    def __init__(self, radar_id: str, stagger_pris: List[float], freq_mean: float, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.stagger_pris = stagger_pris

    def source_pris(self, count: int) -> np.ndarray:
        pattern = np.asarray(self.stagger_pris, dtype=float)
        return pattern[(np.arange(count) + self.pattern_phase) % len(pattern)]

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        avg_pri = np.mean(self.stagger_pris)
        num_pulses_est = int(np.ceil(duration / avg_pri)) + len(self.stagger_pris)
        pris = self.source_pris(num_pulses_est)
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std, freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


class DwellAndSwitchRadar(Radar):
    clock_bias = 1.0e-6
    clock_offset = 4.0e-6
    clock_drift = 1.2e-13
    jitter_k = 0.7
    jitter_std = 2.0e-7

    def __init__(self, radar_id: str, dwell_pris: List[float], pulses_per_dwell: int, freq_mean: float, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.dwell_pris = dwell_pris
        self.pulses_per_dwell = pulses_per_dwell

    def source_pris(self, count: int) -> np.ndarray:
        pattern = np.repeat(np.asarray(self.dwell_pris, dtype=float), self.pulses_per_dwell)
        return pattern[(np.arange(count) + self.pattern_phase) % len(pattern)]

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        avg_pri = np.mean(self.dwell_pris)
        num_pulses_est = int(np.ceil(duration / avg_pri)) + self.pulses_per_dwell * len(self.dwell_pris)
        
        pris = self.source_pris(num_pulses_est)
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std, freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


class SlidingRadar(Radar):
    clock_bias = 1.5e-6
    clock_offset = 5.0e-6
    clock_drift = 1.5e-13
    jitter_k = 0.85
    jitter_std = 2.5e-7

    def __init__(self, radar_id: str, pri_start: float, pri_end: float, pulses_per_slide: int, freq_mean: float, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.pri_start = pri_start
        self.pri_end = pri_end
        self.pulses_per_slide = pulses_per_slide

    def source_pris(self, count: int) -> np.ndarray:
        pattern = np.linspace(self.pri_start, self.pri_end, self.pulses_per_slide)
        return pattern[(np.arange(count) + self.pattern_phase) % len(pattern)]

    def generate_pdws(self, duration: float, start_time: float = 0.0, 
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0) -> pd.DataFrame:
        avg_pri = min(self.pri_start, self.pri_end)
        num_pulses_est = int(np.ceil(duration / avg_pri)) + self.pulses_per_slide
        pris = self.source_pris(num_pulses_est)
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std, freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


# ---------------------------------------------------------------------------
class SourceLawRadar(Radar):
    """New source laws enter the existing clock/POI/receiver pipeline unchanged.

    These new types use the base Radar clock defaults (zero). Existing classes'
    clock settings and the shared clock function are not changed.
    """

    def generate_pdws(self, duration: float, start_time: float = 0.0,
                      toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                      pw_noise_std: float = 0.1, amp_noise_std: float = 2.0,
                      aoa_noise_std: float = 1.0) -> pd.DataFrame:
        # The lower bound guarantees sufficient source events, at any phase/state.
        count = int(np.ceil(duration / self.minimum_pri)) + 2
        pris = self.source_pris(count)
        toas = start_time + np.cumsum(pris) - pris[0]
        return self._finalize_df(toas, pris, duration, start_time, toa_noise_std,
                                 freq_noise_std, pw_noise_std, amp_noise_std, aoa_noise_std)


class SinusoidalRadar(SourceLawRadar):
    def __init__(self, radar_id: str, pri_mean: float, amplitude: float,
                 period: float, freq_mean: float, phase_rad: float = 0.0, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        if not 0 < amplitude < pri_mean or not np.isfinite(period) or period <= 0:
            raise ValueError("Sinusoidal PRI requires 0 < amplitude < mean and positive finite period")
        self.pri_mean, self.amplitude, self.period = pri_mean, amplitude, period
        self.phase_rad = phase_rad
        self.minimum_pri = pri_mean - amplitude

    def source_pris(self, count: int) -> np.ndarray:
        return self.pri_mean + self.amplitude * np.sin(2 * np.pi * np.arange(count) / self.period + self.phase_rad)


class TriangularSlidingRadar(SourceLawRadar):
    def __init__(self, radar_id: str, pri_min: float, pri_max: float,
                 freq_mean: float, steps_per_leg: int = 10, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        if not 0 < pri_min < pri_max or steps_per_leg < 1:
            raise ValueError("Triangular PRI requires positive ordered bounds and positive steps")
        self.minimum_pri = pri_min
        self.pattern = np.r_[np.linspace(pri_min, pri_max, steps_per_leg, endpoint=False),
                             np.linspace(pri_max, pri_min, steps_per_leg, endpoint=False)]

    def source_pris(self, count: int) -> np.ndarray:
        return self.pattern[(np.arange(count) + self.pattern_phase) % len(self.pattern)]


class MarkovAgileRadar(SourceLawRadar):
    """Four PRI states with an explicit row-current / column-next transition matrix."""

    def __init__(self, radar_id: str, pri_levels: List[float], freq_mean: float,
                 transition_matrix: Optional[List[List[float]]] = None, initial_state: int = 0,
                 source_seed: int = 0, **kwargs):
        super().__init__(radar_id, freq_mean, **kwargs)
        self.levels = np.asarray(pri_levels, dtype=float)
        if transition_matrix is None:
            transition_matrix = [[.7 if j == (i + 1) % 4 else .1 for j in range(4)] for i in range(4)]
        self.transition_matrix = np.asarray(transition_matrix, dtype=float)
        if (len(self.levels) != 4 or not np.isfinite(self.levels).all() or
                (self.levels <= 0).any() or self.transition_matrix.shape != (4, 4) or
                not np.isfinite(self.transition_matrix).all() or (self.transition_matrix < 0).any() or
                not np.allclose(self.transition_matrix.sum(axis=1), 1.0, rtol=0, atol=1e-12) or
                not np.allclose(self.transition_matrix.sum(axis=0), 1.0, rtol=0, atol=1e-12) or
                not 0 <= initial_state < len(self.levels)):
            raise ValueError("Invalid Markov levels, transition probabilities or initial state")
        self.initial_state, self.source_seed = initial_state, source_seed
        self.minimum_pri = float(self.levels.min())

    def source_pris(self, count: int) -> np.ndarray:
        # Reconstruct the same source prefix if the capture duration is retried.
        rng = np.random.default_rng(self.source_seed)
        states = np.empty(count, dtype=int)
        if count:
            states[0] = self.initial_state
            cumulative = np.cumsum(self.transition_matrix, axis=1)
            cumulative[:, -1] = 1.0
            for i, draw in enumerate(rng.random(count - 1), start=1):
                states[i] = np.searchsorted(cumulative[states[i - 1]], draw, side="right")
        return self.levels[states]


# ---------------------------------------------------------------------------
# Air Defense Radar Classes (12 Operational Classes + Experimental)
# Each class uniformly samples its numerical parameters within its bounds and
# uniformly selects one of its allowed PRI and RF regimes on initialization.
# Missing pulses are NOT applied inside these classes (poi is always 1.0).
# ---------------------------------------------------------------------------

class AirDefenseRadar(SourceLawRadar):
    """Base class for air-defense radar classes with uniform bound & regime sampling."""

    FREQ_BOUNDS_MHZ: tuple[float, float] = (8900.0, 9100.0)
    PRI_BOUNDS_US: tuple[float, float] = (800.0, 1200.0)
    PW_BOUNDS_US: tuple[float, float] = (1.0, 2.0)
    AMP_BOUNDS_DBM: tuple[float, float] = (-65.0, -45.0)
    AOA_BOUNDS_DEG: tuple[float, float] = (0.0, 360.0)
    PRI_REGIMES: tuple[str, ...] = ("stable",)
    FREQ_MODES: tuple[str, ...] = ("constant",)

    def __init__(self, radar_id: str = "R_AD", rng: Optional[np.random.Generator] = None, **kwargs):
        rng = rng if rng is not None else np.random.default_rng()
        self.rng = rng
        kwargs.pop("poi", None)

        freq_mean = float(kwargs.pop("freq_mean", rng.uniform(*self.FREQ_BOUNDS_MHZ)))
        base_pri = float(kwargs.pop("pri_mean", rng.uniform(*self.PRI_BOUNDS_US)))
        pw_mean = float(kwargs.pop("pw_mean", rng.uniform(*self.PW_BOUNDS_US)))
        amp_mean = float(kwargs.pop("amp_mean", rng.uniform(*self.AMP_BOUNDS_DBM)))
        aoa_mean = float(kwargs.pop("aoa_mean", rng.uniform(*self.AOA_BOUNDS_DEG)))

        self.pri_regime = str(kwargs.pop("pri_regime", rng.choice(self.PRI_REGIMES)))
        freq_mode = str(kwargs.pop("freq_mode", rng.choice(self.FREQ_MODES)))

        if "freq_hopping_values" not in kwargs and freq_mode in ("hopping", "agility"):
            step = max(5.0, 0.02 * freq_mean)
            kwargs["freq_hopping_values"] = [
                max(1.0, freq_mean + (i - 1.5) * step) for i in range(4)
            ]

        super().__init__(
            radar_id=radar_id,
            freq_mean=freq_mean,
            freq_mode=freq_mode,
            pw_mean=pw_mean,
            amp_mean=amp_mean,
            aoa_mean=aoa_mean,
            poi=1.0,
            **kwargs,
        )
        self.base_pri = base_pri
        self.source_seed = int(rng.integers(0, 2**31 - 1))
        self.minimum_pri = max(1.0, 0.7 * base_pri)

    def source_pris(self, count: int) -> np.ndarray:
        if count <= 0:
            return np.empty(0, dtype=float)
        rng = np.random.default_rng(self.source_seed)
        p = self.base_pri
        regime = self.pri_regime

        if regime == "stable":
            return np.full(count, p, dtype=float)
        if regime == "jitter":
            std = float(rng.uniform(0.04, 0.08)) * p
            return np.maximum(1.0, rng.normal(p, std, count))
        if regime == "stagger":
            n_levels = int(rng.integers(2, 9))
            levels = np.linspace(0.85 * p, 1.15 * p, n_levels)
            rng.shuffle(levels)
            return levels[np.arange(count) % n_levels]
        if regime == "dwell_and_switch":
            n_dwells = int(rng.integers(2, 6))
            dwell_pris = rng.uniform(0.85 * p, 1.15 * p, n_dwells)
            pulses_per_dwell = int(rng.integers(8, 33))
            return dwell_pris[(np.arange(count) // pulses_per_dwell) % n_dwells]
        if regime == "sliding":
            pulses_per_slide = int(rng.integers(8, 25))
            phase = (np.arange(count) % pulses_per_slide) / max(1, pulses_per_slide - 1)
            return 0.85 * p + phase * (0.30 * p)
        if regime == "sinusoidal":
            amp = 0.15 * p
            period = float(rng.uniform(6.0, 16.0))
            return p + amp * np.sin(2.0 * np.pi * np.arange(count) / period)
        if regime == "triangular_sliding":
            steps = int(rng.integers(6, 15))
            up = np.linspace(0.85 * p, 1.15 * p, steps, endpoint=False)
            down = np.linspace(1.15 * p, 0.85 * p, steps, endpoint=False)
            cycle = np.concatenate([up, down])
            return cycle[np.arange(count) % len(cycle)]
        if regime == "markov_agile":
            levels = np.array([0.85 * p, 0.95 * p, 1.05 * p, 1.15 * p], dtype=float)
            tm = np.array([
                [0.10, 0.70, 0.10, 0.10],
                [0.10, 0.10, 0.70, 0.10],
                [0.10, 0.10, 0.10, 0.70],
                [0.70, 0.10, 0.10, 0.10],
            ], dtype=float)
            cumulative = np.cumsum(tm, axis=1)
            cumulative[:, -1] = 1.0
            states = np.empty(count, dtype=int)
            states[0] = int(rng.integers(0, len(levels)))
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
    FREQ_BOUNDS_MHZ = (1030.0, 1090.0)
    PRI_BOUNDS_US = (2200.0, 10000.0)
    PW_BOUNDS_US = (0.25, 0.8)
    PRI_REGIMES = ("stable",)
    FREQ_MODES = ("constant",)


class ExperimentalRadar(AirDefenseRadar):
    FREQ_BOUNDS_MHZ = (100.0, 18000.0)
    PRI_BOUNDS_US = (3.0, 10000.0)
    PW_BOUNDS_US = (0.05, 1000.0)
    PRI_REGIMES = ("sinusoidal", "triangular_sliding", "markov_agile")
    FREQ_MODES = ("constant", "hopping", "agility")


# ---------------------------------------------------------------------------
# Shared environment / receiver effects
# This block does not depend on a specific radar type and remains independent
# of the transmitter-only subclass definitions above.
# ---------------------------------------------------------------------------

class Environment:
    def __init__(self, N: float = 0.0, rain: float = 0.0, fog: float = 0.0):
        self.radars = []
        self.N = N  # radio refractivity
        self.rain = rain  # rain intensity parameter
        self.fog = fog  # fog intensity parameter

    def add_radar(self, radar: Radar):
        self.radars.append(radar)

    def generate(self, duration: float, start_time: float = 0.0, 
                 toa_noise_std: float = 0.0, freq_noise_std: float = 0.0,
                 pw_noise_std: float = 0.1, amp_noise_std: float = 2.0, aoa_noise_std: float = 1.0,
                 global_drop_rate: float = 0.0, noise_rate: float = 0.0,
                 quantize: bool = False, toa_res: float = 0.01, freq_res: float = 1.0,
                 pw_res: float = 0.05, amp_res: float = 0.5, aoa_res: float = 0.1) -> pd.DataFrame:
        dfs = []
        for radar in self.radars:
            offset = np.random.uniform(0, 2000)
            df = radar.generate_pdws(
                duration=duration, 
                start_time=start_time + offset, 
                toa_noise_std=toa_noise_std, 
                freq_noise_std=freq_noise_std,
                pw_noise_std=pw_noise_std,
                amp_noise_std=amp_noise_std,
                aoa_noise_std=aoa_noise_std
            )
            df = apply_environmental_impacts(df, N=self.N, rain=self.rain, fog_intensity=self.fog, prop_distance=radar.prop_distance)
            dfs.append(df)
            
        if not dfs:
            interleaved_df = pd.DataFrame(columns=["Radar_ID", "TOA", "PRI", "Frequency", "PW", "Amplitude", "AOA"])
        else:
            interleaved_df = pd.concat(dfs, ignore_index=True)
            
        # Add Global Random Noise Pulses
        duration_seconds = duration / 1_000_000.0
        num_noise_pulses = int(np.random.poisson(noise_rate * duration_seconds))
        if num_noise_pulses > 0:
            noise_toas = np.random.uniform(start_time, start_time + duration, num_noise_pulses)
            noise_freqs = np.random.uniform(2000.0, 18000.0, num_noise_pulses)
            noise_pws = np.random.uniform(0.1, 10.0, num_noise_pulses)
            noise_amps = np.random.uniform(-90.0, -50.0, num_noise_pulses)
            noise_aoas = np.random.uniform(0.0, 360.0, num_noise_pulses)
            
            noise_df = pd.DataFrame({
                "Radar_ID": "NOISE",
                "TOA": noise_toas,
                "PRI": 0.0,
                "Frequency": noise_freqs,
                "PW": noise_pws,
                "Amplitude": noise_amps,
                "AOA": noise_aoas
            })
            interleaved_df = pd.concat([interleaved_df, noise_df], ignore_index=True)

        interleaved_df = interleaved_df.sort_values(by="TOA").reset_index(drop=True)
        
        # Pulse-on-Pulse Collision (Receiver Dead Time)
        filtered_indices = []
        if len(interleaved_df) > 0:
            current_end_time = -1
            current_max_amp = -np.inf
            current_idx = -1
            
            for i in range(len(interleaved_df)):
                toa = interleaved_df.at[i, "TOA"]
                pw = interleaved_df.at[i, "PW"]
                amp = interleaved_df.at[i, "Amplitude"]
                
                if toa >= current_end_time:
                    # No overlap with previous processed group
                    if current_idx != -1:
                        filtered_indices.append(current_idx)
                    current_idx = i
                    current_end_time = toa + pw
                    current_max_amp = amp
                else:
                    # Overlap! Pulse collision detected.
                    # Keep the one with the higher amplitude.
                    if amp > current_max_amp:
                        current_idx = i
                        current_end_time = max(current_end_time, toa + pw)
                        current_max_amp = amp
                        
            if current_idx != -1:
                filtered_indices.append(current_idx)
                
            interleaved_df = interleaved_df.iloc[filtered_indices].reset_index(drop=True)

        # Apply Global Drop Rate
        if global_drop_rate > 0 and len(interleaved_df) > 0:
            keep_mask = np.random.rand(len(interleaved_df)) >= global_drop_rate
            interleaved_df = interleaved_df[keep_mask].reset_index(drop=True)
            
        # Apply Digital Quantization (Optional)
        if quantize and len(interleaved_df) > 0:
            interleaved_df["TOA"] = np.round(interleaved_df["TOA"] / toa_res) * toa_res
            interleaved_df["Frequency"] = np.round(interleaved_df["Frequency"] / freq_res) * freq_res
            interleaved_df["PW"] = np.round(interleaved_df["PW"] / pw_res) * pw_res
            interleaved_df["Amplitude"] = np.round(interleaved_df["Amplitude"] / amp_res) * amp_res
            interleaved_df["AOA"] = np.round(interleaved_df["AOA"] / aoa_res) * aoa_res
        
        interleaved_df["Measured_Delta_TOA"] = interleaved_df["TOA"].diff().fillna(0)
        
        return interleaved_df
