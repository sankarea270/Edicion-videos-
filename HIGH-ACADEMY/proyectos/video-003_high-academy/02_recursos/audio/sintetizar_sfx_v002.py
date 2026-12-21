"""Efectos de sonido NUEVOS del vídeo 3 de High Academy (v002), sintetizados con numpy, afinados a «Summer Fever»
(mi menor pentatónica: mi, sol, la, si, re). Se suman a los de sfx_v001 (que no cambian):
- rodillo: 15 golpecitos de marimba que se aceleran y frenan (0,6 s), subiendo por la escala — el contador que llega a 35;
- sello: golpe seco de sello de goma (grave corto + chasquido de papel) — «¡NO / LO / OLVIDES!» que se estampan;
- plop: gota grave con «ping» final — el pin de ubicación que cae sobre «Cusco».
Determinista (semilla fija). Salida: 02_recursos/audio/sfx_v002/*.wav (48 kHz, mono).
Uso (desde video-003_high-academy): python3 02_recursos/audio/sintetizar_sfx_v002.py"""
import numpy as np, pathlib, subprocess
from scipy.signal import butter, sosfilt

SR = 48000
O = pathlib.Path("02_recursos/audio/sfx_v002"); O.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "highpass", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def norm(x): return x / (np.max(np.abs(x)) + 1e-9) * 0.9
def fade(x, a=0.002, b=0.02):
    x = x.copy(); na, nb = int(a * SR), int(b * SR); x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def verb(x, d=0.5, mix=0.2):
    ir = noise(d) * np.exp(-t_(d) * 7); ir = bp(ir, 300, 7000); y = np.convolve(x, ir)[:len(x) + int(d * SR)] * 0.02
    return np.concatenate([x, np.zeros(len(y) - len(x))]) * (1 - mix) + y * mix
def guardar(nombre, x):
    x = norm(fade(x)).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{nombre}.wav")],
                   input=x.tobytes(), check=True)
def nota(f, d, dec):
    t = t_(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * dec) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * dec * 2.5)

ESCALA = [329.63, 392.00, 440.00, 493.88, 587.33, 659.26, 783.99, 880.00, 987.77, 1174.66, 1318.51]   # mi4 … mi6

# rodillo: los golpes se reparten con una curva «power3.out» (como el contador en pantalla): rápidos al principio, lentos al final
d = 0.75; x = np.zeros(int(d * SR))
for k in range(15):
    u = k / 14; tk = 0.6 * u ** 1.9   # golpes juntos al principio y separados al final
    f = ESCALA[min(len(ESCALA) - 1, int(u * (len(ESCALA) - 1)))]
    n_ = nota(f, 0.12, 38) * (0.55 + 0.45 * u); i = int(tk * SR); x[i:i + len(n_)] += n_[:len(x) - i]
guardar("rodillo", verb(x, 0.4, 0.15))

# sello: golpe grave muy corto + chasquido de papel + cuerpo de madera
t = t_(0.35); thump = np.sin(2 * np.pi * np.cumsum(70 + 90 * np.exp(-t * 60)) / SR) * np.exp(-t * 18)
slap = bp(noise(0.06), 900, 6000) * np.exp(-t_(0.06) * 70); wood = bp(noise(0.1), 250, 900) * np.exp(-t_(0.1) * 45)
x = thump.copy(); x[:len(slap)] += 0.6 * slap; x[:len(wood)] += 0.5 * wood
guardar("sello", verb(x, 0.3, 0.1))

# plop: gota que baja de tono y «ping» (si5) al posarse
t = t_(0.16); gota = np.sin(2 * np.pi * np.cumsum(900 * np.exp(-t * 14) + 180) / SR) * np.exp(-t * 16)
x = np.zeros(int(0.9 * SR)); x[:len(gota)] += gota; ping = nota(987.77, 0.7, 7); i = int(0.12 * SR); x[i:i + len(ping)] += 0.45 * ping[:len(x) - i]
guardar("plop", verb(x, 0.5, 0.22))
print("ok", sorted(p.name for p in O.glob("*.wav")))
