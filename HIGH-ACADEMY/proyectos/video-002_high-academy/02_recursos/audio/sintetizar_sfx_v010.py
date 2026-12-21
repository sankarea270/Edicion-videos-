"""Banco de efectos modernos del vídeo 2 de High Academy (v010), sintetizados aquí con numpy (pedido del cliente: «efectos más
modernos… incluye efectos de sonido»). Sonidos de reel actual, como los de la referencia ref04: barridos de aire, impactos con
sub-grave, glitch digital entrecortado, «blips», brillo, obturador de cámara, subida (riser) y caída de sub-grave.
Determinista (semilla fija). Salida: 02_recursos/audio/sfx_v010/*.wav (48 kHz, mono).
Uso (desde video-002_high-academy): python3 02_recursos/audio/sintetizar_sfx_v010.py"""
import numpy as np, pathlib, subprocess
from scipy.signal import butter, sosfilt
SR = 48000
O = pathlib.Path("02_recursos/audio/sfx_v010"); O.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(10)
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

# barrido de aire (transición): sube y baja, cola corta
for i, (d, f0, f1) in enumerate([(0.38, 300, 5200), (0.32, 500, 7000), (0.42, 250, 4200)], 1):
    n = int(d * SR); sh = np.concatenate([np.linspace(0, 1, int(n * .75)) ** 2.2, np.linspace(1, 0, n - int(n * .75)) ** 1.5])
    guardar(f"barrido_{i}", verb(sweep_noise(d, f0, f1, 0.5, sh), 0.4, 0.18))
# impacto: golpe de sub-grave + chasquido + cola
t = t_(1.1); sub = np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-t_(1.1) * 18)) / SR) * np.exp(-t * 3.2)
click = hp(noise(0.03), 1500) * np.exp(-t_(0.03) * 120); body = lp(noise(0.25), 900) * np.exp(-t_(0.25) * 16)
x = sub * 1.0; x[:len(body)] += body * 0.5; x[:len(click)] += click * 0.6
guardar("impacto", verb(x, 0.7, 0.2))
# glitch digital entrecortado (ráfagas cuadradas + ruido reducido de bits)
def glitch(d, seed):
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); k = 0
    while k < n:
        L = int(r.uniform(0.012, 0.045) * SR); f = r.choice([180, 360, 720, 1440, 2880])
        tt = np.arange(L) / SR; burst = np.sign(np.sin(2 * np.pi * f * tt)) * 0.5 + r.standard_normal(L) * 0.5
        burst = np.round(burst * 6) / 6                                   # reducción de bits
        q = int(r.choice([2, 4, 8])); burst = np.resize(np.repeat(burst[::q], q), L)   # submuestreo
        if r.random() < 0.25: burst *= 0
        x[k:k + L] = burst[:n - k] * r.uniform(0.5, 1); k += L
    return bp(x, 150, 9000) * np.linspace(1, 0.4, n)
guardar("glitch", glitch(0.32, 1)); guardar("glitch_corto", glitch(0.14, 2))
# blip digital de dos notas
x = np.concatenate([np.sin(2 * np.pi * 1318.5 * t_(0.05)), np.sin(2 * np.pi * 1975.5 * t_(0.09))]) * np.exp(-np.linspace(0, 4, int(0.14 * SR)))
guardar("blip", verb(x, 0.3, 0.2))
# golpe de zoom: thump grave + aire corto
th = np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t_(0.4) * 30)) / SR) * np.exp(-t_(0.4) * 9)
wh = sweep_noise(0.18, 3000, 600, 0.5); x = th.copy(); x[:len(wh)] += wh * 0.45
guardar("golpe_zoom", x)
# brillo: racimo de senos agudos que se apagan
x = sum(np.sin(2 * np.pi * f * t_(1.0) + p) * np.exp(-t_(1.0) * (4 + i)) * (0.4 if i else 1)
        for i, (f, p) in enumerate([(2637, 0), (3136, 1), (3951, 2), (5274, .5), (6272, 1.5)]))
x *= np.minimum(1, t_(1.0) / 0.01) * (1 + 0.3 * np.sin(2 * np.pi * 11 * t_(1.0)))
guardar("brillo", verb(x, 0.6, 0.3))
# obturador de cámara: dos chasquidos
def clic(d=0.025): return hp(noise(d), 2000) * np.exp(-t_(d) * 160)
x = np.zeros(int(0.16 * SR)); c1, c2 = clic(), clic(0.035); x[:len(c1)] += c1; i = int(0.075 * SR); x[i:i + len(c2)] += c2 * 0.8
x[:int(0.12 * SR)] += lp(noise(0.12), 2500) * np.exp(-t_(0.12) * 30) * 0.3
guardar("obturador", x)
# subida (riser) hacia el cierre: ruido que sube + tono que sube
d = 1.0; x = sweep_noise(d, 400, 9000, 0.35, np.linspace(0, 1, int(d * SR)) ** 2) + 0.35 * gliss(d, 220, 880) * np.linspace(0, 1, int(d * SR)) ** 3
guardar("subida", x)
# caída de sub-grave (llegada del cierre)
x = gliss(1.2, 140, 32) * np.exp(-t_(1.2) * 2.2); x[:1440] += clic(0.03) * 0.4
guardar("caida_sub", verb(x, 0.5, 0.15))
print("ok", sorted(p.name for p in O.glob("*.wav")))
