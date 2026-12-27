"""Efectos propios de la v006, serios: golpe grave de cine y soplo de aire del aura. Afinados a la nota que se pida (por defecto sol, la de la música).
Uso (desde la carpeta del proyecto): python3 02_recursos/audio/sintetizar_sfx_v006.py [frecuencia de la nota grave en Hz] [carpeta]"""
import sys, pathlib, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; F = float(sys.argv[1]) if len(sys.argv) > 1 else 49.0 / 1.02; O = pathlib.Path("02_recursos/audio") / (sys.argv[2] if len(sys.argv) > 2 else "sfx_v006"); O.mkdir(exist_ok=True); rng = np.random.default_rng(6)
T = lambda d: np.arange(int(d * SR)) / SR; bp = lambda x, a, b, n=2: sosfilt(butter(n, [a, b], "bandpass", fs=SR, output="sos"), x); lp = lambda x, a, n=2: sosfilt(butter(n, a, "lowpass", fs=SR, output="sos"), x)
sala = lambda d, a, b: bp(rng.standard_normal(int(d * SR)) * np.exp(-T(d) * 6.9 / d), a, b); norm = lambda x: x / np.abs(x).max()
def rev(x, d, a, b, m): c = fftconvolve(x, sala(d, a, b))[:len(x)]; return x + m * c / (np.abs(c).max() + 1e-9) * np.abs(x).max()
def guarda(n, x):
    x = norm(x) * .9; k = int(.05 * SR); x[-k:] *= np.linspace(1, 0, k)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{n}.wav")], input=x.astype(np.float32).tobytes(), check=True)
# impacto: cuerpo grave que cae a la nota, pegada corta de piel y madera, cola de sala oscura
t = T(1.9); f = F * (1 + 1.9 * np.exp(-t * 34)); fase = 2 * np.pi * np.cumsum(f) / SR; cu = np.sin(fase) * np.exp(-t * 3.6) + .42 * np.sin(2 * fase) * np.exp(-t * 6.5) + .16 * np.sin(3 * fase) * np.exp(-t * 10)
cu = np.tanh(1.8 * cu); pe = bp(rng.standard_normal(len(t)), 160, 2600) * np.exp(-t * 46) * .8 + bp(rng.standard_normal(len(t)), 2500, 7500) * np.exp(-t * 110) * .28
guarda("impacto", rev(cu + pe, 1.8, 90, 1500, .34))
guarda("impacto_corto", rev((cu * np.exp(-t * 4.5) + pe), .9, 120, 1800, .22)[:int(.9 * SR)])
# aura: soplo que se abre y se queda flotando; quinta grave muy suave debajo
t = T(1.7); env = np.clip(t / .16, 0, 1) ** 1.4 * np.exp(-np.clip(t - .2, 0, None) * 2.3); r = rng.standard_normal(len(t)); x = np.zeros(len(t))
for a, b, w0, fi in ((260, 620, .9, 0), (620, 1400, .7, 1.7), (1400, 3200, .42, 3.1), (3200, 7600, .20, 4.4)): x += w0 * bp(r, a, b) * (1 + .45 * np.sin(2 * np.pi * 2.7 * t + fi)) * np.clip(t / (.10 + .05 * fi), 0, 1)
pad = sum(g * np.sin(2 * np.pi * F * m * (1 + d) * t + p) for m, g, d, p in ((2, .5, 0, 0), (3, .34, .0015, 1), (4, .24, -.0015, 2), (6, .10, .002, .5)))
guarda("aura", rev((x / np.abs(x).max() + .34 * pad) * env, 1.5, 250, 5000, .4))
# aura_sube: el soplo crece hasta el cierre (0,62 s) y se apaga
t = T(1.25); u = np.clip(t / .62, 0, 1); env = u ** 2.6 * np.where(t > .62, np.exp(-(t - .62) * 7), 1); r = rng.standard_normal(len(t)); x = (1 - u) * bp(r, 220, 900) + u * bp(r, 700, 5200)
guarda("aura_sube", rev((x / np.abs(x).max() + .22 * np.sin(2 * np.pi * np.cumsum(F * 2 * (1 + u)) / SR)) * env, 1.0, 300, 6000, .3))
print("ok", F, O)
