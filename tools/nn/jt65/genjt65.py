"""JT65B recordings (60 s, 12000 Hz): noise plus signals made with the MSHV generator (clean waveforms from
mkjt65clean), frequency shifted with the analytic signal, delayed, scaled to the SNR (2500 Hz)."""
import numpy as np, os, subprocess, wave
from scipy.signal import hilbert
CLEAN = os.environ.get("JT65_CLEAN", "clean")
def clean(msg):
    fn = os.path.join(CLEAN, msg.replace(" ", "_") + ".f32")
    if not os.path.exists(fn):
        subprocess.run([os.environ.get("MKJT65CLEAN", "./mkjt65clean"), CLEAN, msg], check=True, stdout=subprocess.DEVNULL)
    return np.fromfile(fn, dtype=np.float32).astype(np.float64)
_an = {}
def analytic(msg):
    if msg not in _an:
        if len(_an) > 40: _an.clear()
        _an[msg] = hilbert(clean(msg))
    return _an[msg]
def make(path, seed, sigs, secs=60):
    """sigs: list of (msg, snr_db, dt_s, df_hz, fade_hz)"""
    rng = np.random.default_rng(seed); N = secs * 12000; sigma = 1000.0
    w = sigma * rng.standard_normal(N)
    t = np.arange(N) / 12000.0
    for (msg, snr, dt, df, fade) in sigs:
        if msg == "CW":
            A = sigma * np.sqrt(2.0 * 10 ** (snr / 10.0) * 2500.0 / 6000.0)
            w += A * np.cos(2 * np.pi * (1270.0 + df) * t + 2 * np.pi * rng.random())
            continue
        a = analytic(msg)
        A = sigma * np.sqrt(2.0 * 10 ** (snr / 10.0) * 2500.0 / 6000.0)
        s0 = int(round(dt * 12000))
        x = np.zeros(N, dtype=complex)
        if s0 >= 0:
            n = min(len(a), N - s0); x[s0:s0 + n] = a[:n]
        else:
            n = min(len(a) + s0, N); x[:n] = a[-s0:-s0 + n]
        x *= np.exp(2j * np.pi * df * t)
        if fade > 0:
            g = np.zeros(N)
            for k in range(4): g += np.cos(2 * np.pi * fade * (0.5 + rng.random()) * t + 2 * np.pi * rng.random())
            x *= np.abs(g) / np.sqrt(2.0)
        w += A * x.real
    w = np.clip(np.round(w), -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(12000); f.writeframes(w.tobytes())
