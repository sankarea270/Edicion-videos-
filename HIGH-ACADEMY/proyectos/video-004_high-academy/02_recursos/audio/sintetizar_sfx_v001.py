"""Efectos con nota del vídeo 4, sintetizados y afinados a la música («Just Keep Walking», La mayor, 96 pulsos/min).
Los de aire/golpe sin nota vienen del banco del vídeo 3 (sfx_v001, sfx_v002) y de Mixkit (02_recursos/audio/mixkit).
Uso (desde la carpeta del proyecto): python3 02_recursos/audio/sintetizar_sfx_v001.py"""
import numpy as np, subprocess, pathlib
from scipy.signal import butter, sosfilt
SR = 48000; O = pathlib.Path("02_recursos/audio/sfx_v001"); O.mkdir(exist_ok=True); rng = np.random.default_rng(4)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def nota(f, d, dec):
    t = t_(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dec * (1 + .5 * (m - 1))) for m, a in ((1, 1), (4, .3), (10, .08)) if f * m < 20000)
def verb(x, d=.7, mix=.22):
    n = int(d * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 7); ir = bp(ir, 300, 6000); L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); y /= np.max(np.abs(y)) + 1e-9; z = np.zeros(L); z[:len(x)] = x / np.max(np.abs(x)); return z + mix * y
def guarda(n, x):
    x = x / np.max(np.abs(x)) * .9; k = int(.02 * SR); x[-k:] *= np.linspace(1, 0, k); x[:96] *= np.linspace(0, 1, 96)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{n}.wav")], input=x.astype(np.float32).tobytes(), check=True)
def suma(L, ns):
    x = np.zeros(int(L * SR))
    for t0, f, a, d, dec in ns: y = nota(f, d, dec) * a; i = int(t0 * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y
    return x
A5, CS6, E6, A6, E5, FS5, B5 = 880, 1108.73, 1318.51, 1760, 659.26, 739.99, 987.77
guarda("arpegio", verb(suma(.8, [(k * .065, f, .7 + .1 * k, .5, 8) for k, f in enumerate((A5, CS6, E6, A6))])))
guarda("marimba_1", verb(suma(.5, [(0, E5, .8, .4, 10), (.08, A5, 1, .4, 9)]), .4, .15))
guarda("marimba_2", verb(suma(.5, [(0, A5, .8, .4, 10), (.08, CS6, .9, .4, 10), (.16, E6, 1, .34, 9)]), .4, .15))
guarda("pisos", verb(suma(1.1, [(k * .135, f, .55 + .15 * k, .5, 8 - k) for k, f in enumerate((A5 / 2, CS6 / 2, E5, A5))] + [(.55, A5, 1, .5, 6), (.55, CS6, .55, .5, 6)]), .6, .2))   # v002: un paso por piso y acorde al llegar al cuarto
t = t_(.9); guarda("golpe", np.sin(2 * np.pi * np.cumsum(55 * 1.0 + 75 * np.exp(-t * 22) + 27.5 * np.exp(-t * 3)) / SR) * np.exp(-t * 4.5) + .25 * bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 60))
t = t_(1.6); guarda("caida", np.sin(2 * np.pi * np.cumsum(55 + 130 * np.exp(-t * 5)) / SR) * np.exp(-t * 2.2) + .2 * bp(rng.standard_normal(len(t)), 300, 5000) * np.exp(-t * 9))
t = t_(.55); e = t / .55; f = 440 * 2 ** (e * 1.0); guarda("subida", (np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)) * e ** 1.5 * .5 + .4 * bp(rng.standard_normal(len(t)), 1500, 8000) * e ** 2)
guarda("destello", verb(suma(1.0, [(rng.uniform(0, .5), f, rng.uniform(.3, 1), .4, 12) for f in (A6, 2217.46, 2637, 3520, 2217.46, 4434.9, 3520, 2637)]), .8, .35))
print("ok", sorted(p.name for p in O.glob("*.wav")))
