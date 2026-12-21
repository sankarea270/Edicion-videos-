"""Efectos nuevos del vídeo 2 de High Academy (v011), sintetizados con numpy (pedido del cliente: «agrega efectos de sonido…
efectos de cámara, animaciones avanzadas, modernas, no robóticas»). Se suman al banco de v010 (sfx_v010/):
whip (barrido rápido de cámara con golpe grave), reverso (platillo al revés que sube hasta el corte), zoom (aire que se cuela
+ golpe, para la transición de zoom), tick y pop (palabras clave y llegada de tarjetas), aire (soplo largo y suave de los
acercamientos lentos), destello (brillo suave de las fugas de luz). Determinista (semilla fija).
Salida: 02_recursos/audio/sfx_v011/*.wav (48 kHz, mono). Uso (desde video-002_high-academy): python3 02_recursos/audio/sintetizar_sfx_v011.py"""
import numpy as np, pathlib, subprocess
from scipy.signal import butter, sosfilt
SR = 48000
O = pathlib.Path("02_recursos/audio/sfx_v011"); O.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(11)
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
def fade(x, a=0.003, b=0.02):
    ka, kb = int(a * SR), int(b * SR); x = x.copy(); x[:ka] *= np.linspace(0, 1, ka); x[-kb:] *= np.linspace(1, 0, kb); return x
def guardar(nombre, x):
    x = norm(fade(x)).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{nombre}.wav")],
                   input=x.tobytes(), check=True)


# whip: barrido de aire muy rápido, de agudo a grave, con un golpe sordo al final
d = 0.3; n = int(d * SR); sh = np.concatenate([np.linspace(0, 1, int(n * .6)) ** 3, np.linspace(1, 0, n - int(n * .6)) ** 2])
x = sweep_noise(d, 6500, 450, 0.6, sh)
th = np.sin(2 * np.pi * np.cumsum(55 + 80 * np.exp(-t_(0.35) * 25)) / SR) * np.exp(-t_(0.35) * 11)
y = np.zeros(int(0.65 * SR)); y[:n] += x; i = int(0.2 * SR); y[i:i + len(th)] += th * 0.8
guardar("whip", verb(y, 0.35, 0.15))
# reverso: platillo al revés (ruido agudo con envolvente que crece)
d = 0.75; e = np.linspace(0, 1, int(d * SR)) ** 3.5
guardar("reverso", hp(noise(d), 3500) * e + 0.3 * bp(noise(d), 800, 3000) * e)
# zoom: aire que se acerca (sube) y golpe con cola
d = 0.45; x = sweep_noise(d, 300, 5000, 0.5, np.linspace(0, 1, int(d * SR)) ** 2.5)
hit = np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-t_(0.6) * 20)) / SR) * np.exp(-t_(0.6) * 6)
y = np.zeros(int(1.1 * SR)); y[:len(x)] += x * 0.8; y[len(x):len(x) + len(hit)] += hit
guardar("zoom", verb(y, 0.5, 0.2))
# tick: clic suave de madera, con cuerpo
x = bp(noise(0.06), 1800, 4200) * np.exp(-t_(0.06) * 90) + 0.6 * np.sin(2 * np.pi * 1760 * t_(0.06)) * np.exp(-t_(0.06) * 70)
guardar("tick", verb(x, 0.2, 0.15))
# pop: burbuja que sube de tono
x = gliss(0.09, 380, 1200) * np.exp(-t_(0.09) * 30); guardar("pop", verb(x, 0.25, 0.15))
# aire: soplo largo y suave (acercamientos lentos)
d = 1.4; guardar("aire", sweep_noise(d, 250, 1800, 0.45, np.sin(np.pi * np.arange(int(d * SR)) / int(d * SR)) ** 1.5))
# destello: brillo corto y suave
x = sum(np.sin(2 * np.pi * f * t_(0.7) + p) * np.exp(-t_(0.7) * (6 + 2 * i)) for i, (f, p) in enumerate([(2093, 0), (2637, .7), (3136, 1.3), (4186, .2)]))
x *= np.minimum(1, t_(0.7) / 0.06); guardar("destello", verb(x, 0.6, 0.35))
print("ok", sorted(p.name for p in O.glob("*.wav")))
