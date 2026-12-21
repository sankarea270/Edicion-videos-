"""Efectos de sonido del vídeo 3 de High Academy, sintetizados con numpy (distintos a los de los vídeos 1 y 2, mismo uso).
Afinados a la música del usuario («Summer Fever», ~117,5 BPM; notas de mi menor pentatónica: mi, sol, la, si, re):
- golpe: tom grave en mi (82 Hz) con chasquido — palabras grandes que caen detrás de la cabeza;
- punch: bombo corto con aire — golpes de zoom sobre la cara;
- barrido_a / barrido_b: soplo de aire con fase que gira — destello de salida de cada toma;
- marimba_1 / marimba_2: notas de marimba (si5, mi6) — palabras clave del subtítulo;
- campana: campanita (sol6 + si6 + re7) — iconos de línea;
- arpegio: mi–sol–si–mi rápido — el logo que entra girando;
- muelle: «boing» de dibujo animado — entrada del meme;
- subida: riser tonal hacia el cierre; caida: caída de sub-grave al llegar el cierre;
- aire: soplo suave (el logo vuela a su sitio); destello: brillo de los reflejos del cierre.
Determinista (semilla fija). Salida: 02_recursos/audio/sfx_v001/*.wav (48 kHz, mono).
Uso (desde video-003_high-academy): python3 02_recursos/audio/sintetizar_sfx_v001.py"""
import numpy as np, pathlib, subprocess
from scipy.signal import butter, sosfilt

SR = 48000
O = pathlib.Path("02_recursos/audio/sfx_v001"); O.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(3)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, "lowpass", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "highpass", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def sweep_noise(d, f0, f1, q=0.4, shape=None):
    x = noise(d); n = len(x); out = np.zeros(n); blk = 480
    for k in range(0, n, blk):
        f = f0 * (f1 / f0) ** (k / n); lo, hi = max(40, f * (1 - q)), min(SR / 2 - 100, f * (1 + q))
        seg = x[k:k + blk]; out[k:k + blk] = bp(x[max(0, k - 2000):k + blk], lo, hi)[-len(seg):]
    s = shape if shape is not None else np.sin(np.pi * np.arange(n) / n) ** 2
    return out * s
def gliss(d, f0, f1):
    t = t_(d); return np.sin(2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR)
def verb(x, d=0.6, mix=0.25):
    n = int(d * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 7); ir = lp(ir, 5000)
    y = np.convolve(x, ir)[:len(x) + n] / np.sqrt(n) * 3; return np.pad(x, (0, len(y) - len(x))) + mix * y
def norm(x): return x / (np.max(np.abs(x)) + 1e-9) * 0.9
def fade(x, a=0.002, b=0.02):
    ka, kb = int(a * SR), int(b * SR); x = x.copy(); x[:ka] *= np.linspace(0, 1, ka); x[-kb:] *= np.linspace(1, 0, kb); return x
def guardar(nombre, x):
    x = norm(fade(x)).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{nombre}.wav")],
                   input=x.tobytes(), check=True)
def nota(f, d, dec, arm=((1, 1.0), (4, 0.35), (10, 0.12))):   # marimba: fundamental + parciales inarmónicos que se apagan antes
    t = t_(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * dec * (1 + 0.6 * i)) for i, (k, a) in enumerate(arm))

MI2, SI5, MI6, SOL6, SI6, RE7 = 82.41, 987.77, 1318.51, 1567.98, 1975.53, 2349.32

# golpe: tom grave en mi con caída de tono, chasquido y cuerpo
t = t_(0.9); tom = np.sin(2 * np.pi * np.cumsum(MI2 + 70 * np.exp(-t * 22)) / SR) * np.exp(-t * 4.5)
snap = hp(noise(0.02), 2500) * np.exp(-t_(0.02) * 200); body = bp(noise(0.12), 180, 1200) * np.exp(-t_(0.12) * 30)
x = tom.copy(); x[:len(body)] += 0.45 * body; x[:len(snap)] += 0.5 * snap
guardar("golpe", verb(x, 0.5, 0.18))
# punch: bombo corto + aire que entra
t = t_(0.45); kick = np.sin(2 * np.pi * np.cumsum(50 + 160 * np.exp(-t * 40)) / SR) * np.exp(-t * 10)
air = sweep_noise(0.16, 900, 4500, 0.5, np.linspace(0, 1, int(0.16 * SR)) ** 2)
x = np.zeros(int(0.6 * SR)); x[:len(air)] += 0.35 * air; i = len(air) - int(0.01 * SR); x[i:i + len(kick)] += kick[:len(x) - i]
guardar("punch", x)
# barridos: soplo de aire con una muesca de fase que gira (sensación de paso de cámara)
for nombre, (d, f0, f1) in {"barrido_a": (0.36, 700, 6000), "barrido_b": (0.30, 5000, 900)}.items():
    n = int(d * SR); sh = np.sin(np.pi * np.arange(n) / n) ** 1.6
    a = sweep_noise(d, f0, f1, 0.35, sh); b = sweep_noise(d, f0 * 1.5, f1 * 1.5, 0.25, sh)
    guardar(nombre, verb(a + 0.6 * b * np.sin(2 * np.pi * 7 * t_(d)), 0.3, 0.15))
# marimbas (palabras clave)
guardar("marimba_1", verb(nota(SI5, 0.6, 9), 0.35, 0.2))
guardar("marimba_2", verb(nota(MI6, 0.6, 10), 0.35, 0.2))
# campana (iconos)
x = sum(a * np.sin(2 * np.pi * f * t_(1.2) + p) * np.exp(-t_(1.2) * dk) for f, a, p, dk in
        [(SOL6, 1, 0, 3.5), (SI6, .7, .4, 4), (RE7, .5, 1.1, 5), (SOL6 * 2.76, .2, .3, 9)])
guardar("campana", verb(x * np.minimum(1, t_(1.2) / 0.004), 0.6, 0.3))
# arpegio mi–sol–si–mi (logo que entra girando)
x = np.zeros(int(0.75 * SR))
for k, f in enumerate([659.26, 783.99, 987.77, 1318.51]):
    nn = nota(f, 0.4, 8); i = int(k * 0.06 * SR); x[i:i + len(nn)] += nn * (0.7 + 0.1 * k)
guardar("arpegio", verb(x, 0.5, 0.25))
# muelle: «boing» (tono que oscila y baja) con resorte metálico
t = t_(0.7); f = 260 * (1 + 0.35 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 4)) * (1 - 0.25 * t)
x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 3.01) / SR) * np.exp(-t * 7)
guardar("muelle", verb(x, 0.3, 0.12))
# subida: riser tonal (quinta que sube) + ruido que se abre
d = 1.0; e = np.linspace(0, 1, int(d * SR))
x = 0.5 * (gliss(d, 164.8, 659.3) + 0.6 * gliss(d, 247.0, 987.8)) * e ** 2.5 + sweep_noise(d, 500, 9000, 0.35, e ** 2)
guardar("subida", x)
# caida: sub-grave que cae, con chasquido
x = gliss(1.3, 120, 30) * np.exp(-t_(1.3) * 2.4); x[:960] += hp(noise(0.02), 2000) * np.exp(-t_(0.02) * 160) * 0.4
guardar("caida", verb(x, 0.5, 0.12))
# aire: soplo suave
d = 0.9; guardar("aire", sweep_noise(d, 400, 2600, 0.4, np.sin(np.pi * np.arange(int(d * SR)) / int(d * SR)) ** 1.4))
# destello: brillo con trémolo
x = sum(np.sin(2 * np.pi * f * t_(0.8) + p) * np.exp(-t_(0.8) * (5 + 2 * i)) for i, (f, p) in enumerate([(SI6, 0), (RE7, .6), (2637.0, 1.2), (3951.1, .3)]))
x *= np.minimum(1, t_(0.8) / 0.05) * (1 + 0.25 * np.sin(2 * np.pi * 9 * t_(0.8)))
guardar("destello", verb(x, 0.6, 0.35))
print("ok", sorted(p.name for p in O.glob("*.wav")))
