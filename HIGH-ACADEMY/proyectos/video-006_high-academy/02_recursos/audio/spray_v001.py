"""Sonido de pintura en aerosol sintetizado (ruido filtrado con la presión de la boquilla): spray_1.wav (pasada larga) y spray_2.wav (corta). Uso: python3 spray_v001.py (en su carpeta)"""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; R = np.random.default_rng(2)
for k, (d, lo, hi) in enumerate(((.62, 2600, 9000), (.44, 3200, 10500)), 1):
    n = int(SR * d); t = np.arange(n) / SR; y = 0
    for c in range(2):
        x = sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), R.standard_normal(n)) + .35 * sosfilt(butter(2, [700, 1600], "band", fs=SR, output="sos"), R.standard_normal(n)); e = np.minimum(t / .03, 1) * np.minimum((d - t) / .16, 1) ** 1.4 * (1 + .35 * np.exp(-t / .05)) * (1 + .12 * np.interp(t, np.arange(0, d + .05, .035), R.standard_normal(int(d / .035) + 3)[:len(np.arange(0, d + .05, .035))])); y = np.c_[y, x * e] if c else x * e
    sf.write(f"sfx_v001/spray_{k}.wav", (y / np.abs(y).max() * .7).astype(np.float32), SR)
