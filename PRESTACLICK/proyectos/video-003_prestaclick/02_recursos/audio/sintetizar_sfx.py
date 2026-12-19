"""Banco de efectos del vídeo 3 de Prestaclick, sintetizados aquí (numpy) para cada animación: distintos a los de los vídeos 1 y 2.
Salida: 02_recursos/audio/sfx_v3/*.wav (48 kHz, estéreo). Determinista (semilla fija).
Uso (desde video-003_prestaclick): python3 02_recursos/audio/sintetizar_sfx.py"""
import numpy as np, pathlib, subprocess
from scipy.signal import butter, sosfilt
SR = 48000
O = pathlib.Path("02_recursos/audio/sfx_v3"); O.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(3)
t_ = lambda d: np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, "lowpass", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "highpass", fs=SR, output="sos"), x)
def env(n, a, d, curve=4):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4)); return e
def noise(d): return rng.standard_normal(int(d * SR))
def sweep_noise(d, f0, f1, q=0.35, shape=None):
    """ruido filtrado con banda que se desplaza (whoosh)"""
    x = noise(d); n = len(x); out = np.zeros(n); blk = 480
    for k in range(0, n, blk):
        f = f0 * (f1 / f0) ** (k / n); lo, hi = max(40, f * (1 - q)), min(SR / 2 - 100, f * (1 + q))
        out[k:k + blk] = bp(x[max(0, k - 2000):k + blk], lo, hi)[-len(x[k:k + blk]):]
    s = shape if shape is not None else np.sin(np.pi * np.arange(n) / n) ** 2
    return out * s
def tone(d, f, dec, harm=(1,), amp=(1,)):
    t = t_(d); return sum(a * np.sin(2 * np.pi * f * h * t) for h, a in zip(harm, amp)) * np.exp(-t * dec)
def gliss(d, f0, f1, dec=0.0):
    t = t_(d); ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR; return np.sin(ph) * np.exp(-t * dec)
def ster(x, w=0.0006, pan=0.0):
    k = int(w * SR); l = x; r = np.concatenate([np.zeros(k), x])[:len(x)]
    return np.stack([l * (1 - max(0, pan)), r * (1 + min(0, pan))], 1)
def rev(x, d=0.6, mix=0.25):
    ir = noise(d) * np.exp(-np.arange(int(d * SR)) / SR * 7); ir = lp(ir, 6000) * 0.02
    y = np.convolve(x, ir)[:len(x) + int(d * SR)]; xx = np.pad(x, (0, len(y) - len(x))); return xx + mix * y / (np.abs(y).max() + 1e-9) * np.abs(x).max()
def save(name, x):
    if x.ndim == 1: x = ster(x)
    x = x / (np.abs(x).max() + 1e-9) * 0.9
    x[:48] *= np.linspace(0, 1, 48)[:, None]; x[-480:] *= np.linspace(1, 0, 480)[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{name}.wav")],
                   input=x.astype(np.float32).tobytes(), check=True)

# cinta lima que se despliega (Cusco): rasgado de cinta adhesiva corto
d = 0.36; x = hp(noise(d), 1500) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 90 * t_(d)))) * env(int(d * SR), 0.01, 0.3, 3)
save("cinta_rasgar", x)
# chincheta que cae y rebota
x = np.zeros(int(0.5 * SR))
for k, (tt, a) in enumerate([(0.0, 1), (0.16, 0.45), (0.27, 0.2)]):
    c = tone(0.12, 2600 - k * 200, 60, (1, 2.7), (1, .4)) + 0.5 * hp(noise(0.12), 3000) * np.exp(-t_(0.12) * 120)
    i = int(tt * SR); x[i:i + len(c)] += a * c
save("chincheta", x)
# calendario: aparece (golpe suave de papel) y hojas que pasan
x = lp(noise(0.25), 3000) * env(int(0.25 * SR), 0.005, 0.18, 4) + 0.6 * tone(0.25, 140, 25); save("tarjeta_golpe", x)
for k in (1, 2):
    d = 0.22; x = bp(noise(d), 1800 + 500 * k, 7000) * env(int(d * SR), 0.03, 0.16, 3) * (1 + 0.6 * np.sin(2 * np.pi * 38 * t_(d)))
    save(f"hoja_{k}", x)
# rotulador que marca un círculo
d = 0.42; x = bp(noise(d), 2200, 5200) * (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 7 * t_(d)))) * env(int(d * SR), 0.02, 0.4, 2)
save("rotulador", x)
# barra que se llena (sube de tono) y se atasca
d = 0.72; x = gliss(d, 330, 760) * 0.5 + 0.25 * gliss(d, 660, 1520); x *= np.minimum(1, t_(d) / 0.05) * np.exp(-np.maximum(0, t_(d) - 0.6) * 25)
save("barra_sube", x)
d = 0.34; x = (np.sign(np.sin(2 * np.pi * 110 * t_(d))) * 0.4 + tone(d, 220, 0)) * env(int(d * SR), 0.005, 0.3, 3); x = lp(x, 1800)
save("atasco", x)
# golpe de zoom («esto te interesa»)
d = 0.8; x = 1.2 * np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t_(d) * 18)) / SR) * env(int(d * SR), 0.004, 0.6, 4) + 0.4 * lp(noise(d), 900) * env(int(d * SR), 0.002, 0.08, 4)
save("golpe_zoom", x)
# marcador lima que pasa
d = 0.32; x = sweep_noise(d, 900, 4000, 0.3) ; save("marcador", x)
# brillo / destello (logo)
d = 1.1; x = sum(np.sin(2 * np.pi * f * t_(d)) * np.exp(-t_(d) * (3 + i)) * np.minimum(1, np.maximum(0, t_(d) - i * 0.045) / 0.01)
               for i, f in enumerate([2093, 2637, 3136, 3951, 4699, 5274])); save("destello", rev(x, 0.8, 0.4))
# barridos (transiciones laterales)
for k, (d, f0, f1) in enumerate([(0.42, 300, 3200), (0.38, 3500, 400), (0.45, 250, 2600), (0.36, 2800, 350)], 1):
    save(f"barrido_{k}", ster(sweep_noise(d, f0, f1, 0.45), 0.0012))
# líneas de velocidad («rápidos»): zip rápido
d = 0.3; x = sweep_noise(d, 1200, 7000, 0.25, np.exp(-t_(d) * 6)) + 0.3 * gliss(d, 800, 3000, 9); save("zip", x)
# odómetro: tictac que acelera y frena
x = np.zeros(int(1.0 * SR)); tt = 0.0; k = 0
while tt < 0.9:
    c = tone(0.03, 3200 + (k % 3) * 300, 200) + 0.4 * hp(noise(0.03), 4000) * np.exp(-t_(0.03) * 250)
    i = int(tt * SR); x[i:i + len(c)] += c[:len(x) - i]; k += 1; tt += 0.028 + 0.11 * (tt / 0.9) ** 2.2
save("odometro", x)
# cinta transportadora: zumbido mecánico con golpecitos
d = 2.4; x = 0.35 * lp(noise(d), 300) + 0.25 * np.sin(2 * np.pi * 60 * t_(d)) * (0.5 + 0.5 * np.sin(2 * np.pi * 2 * t_(d)))
for i in np.arange(0.1, d, 0.25): j = int(i * SR); c = tone(0.05, 900, 90); x[j:j + len(c)] += 0.6 * c[:len(x) - j]
x *= np.minimum(1, t_(d) / 0.25) * np.minimum(1, (d - t_(d)) / 0.4); save("banda", x)
# sello que golpea
d = 1.0; x = 1.4 * np.sin(2 * np.pi * np.cumsum(48 + 70 * np.exp(-t_(d) * 25)) / SR) * env(int(d * SR), 0.002, 0.5, 4) + 0.7 * bp(noise(d), 200, 2500) * env(int(d * SR), 0.001, 0.06, 4)
save("sello", rev(x, 0.7, 0.3))
# estrellas: campanitas
x = np.zeros(int(0.9 * SR))
for i, f in enumerate([2349, 3136, 2794, 3729]):
    c = tone(0.5, f, 9, (1, 2.01, 3.03), (1, .3, .12)); j = int(i * 0.05 * SR); x[j:j + len(c)] += c[:len(x) - j]
save("estrellas", rev(x, 0.6, 0.35))
# etiqueta que se balancea / tachones / caída
save("balanceo", sweep_noise(0.5, 500, 1400, 0.4) * 0.7 + 0.2 * tone(0.5, 180, 6))
for k in (1, 2):
    d = 0.16; x = sweep_noise(d, 2500 + 800 * k, 6000, 0.3, np.exp(-t_(d) * 10)); save(f"tachon_{k}", x)
d = 0.5; save("caida", sweep_noise(d, 2600, 300, 0.4) + 0.25 * gliss(d, 900, 180, 3))
# anillo que se completa y «check»
d = 1.15; x = gliss(d, 392, 784) * 0.45 + 0.2 * gliss(d, 588, 1176); x *= np.minimum(1, t_(d) / 0.08) * np.minimum(1, (d - t_(d)) / 0.05); save("anillo", x)
x = np.zeros(int(0.8 * SR))
for i, f in enumerate([1047, 1319, 1568]):
    c = tone(0.6, f, 7, (1, 2), (1, .25)); j = int(i * 0.07 * SR); x[j:j + len(c)] += c[:len(x) - j]
save("check", rev(x, 0.5, 0.3))
# apertura circular (escena clara)
d = 0.6; x = sweep_noise(d, 200, 5000, 0.5, (t_(d) / d) ** 2 * np.exp(-np.maximum(0, t_(d) - 0.5) * 30)); save("apertura", rev(x, 0.6, 0.35))
# peana / artículo que sube
d = 0.5; save("sube", 0.6 * gliss(d, 220, 660, 3) + 0.4 * sweep_noise(d, 400, 2400, 0.4))
# lupa que entra y escaneo
save("lupa", sweep_noise(0.4, 600, 2000, 0.35))
d = 0.7; x = 0.5 * np.sin(2 * np.pi * (1400 + 500 * np.sin(2 * np.pi * 1.4 * t_(d))) * t_(d)) * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * t_(d)))
x *= np.minimum(1, t_(d) / 0.04) * np.minimum(1, (d - t_(d)) / 0.1); save("escaneo", x)
# píldoras: pulsación con cuerpo
for k, f in ((1, 523), (2, 659)):
    d = 0.35; x = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.6 * np.exp(-t_(d) * 40))) / SR) * np.exp(-t_(d) * 14); save(f"pulsa_{k}", x)
# chat: puntos de escritura, burbuja y número
x = np.zeros(int(0.7 * SR))
for i in range(6):
    c = tone(0.06, 1100 + 120 * (i % 3), 70); j = int(i * 0.1 * SR); x[j:j + len(c)] += c[:len(x) - j]
save("escribiendo", x)
d = 0.25; save("burbuja", np.sin(2 * np.pi * np.cumsum(300 + 900 * (t_(d) / d)) / SR) * np.exp(-t_(d) * 20))
x = np.zeros(int(0.55 * SR))
for i in range(9):
    c = tone(0.025, 2400 + 150 * (i % 4), 250); j = int(i * 0.05 * SR); x[j:j + len(c)] += c[:len(x) - j]
save("teclas", x)
# cierre: impacto suave con brillo
d = 1.6; x = 1.0 * np.sin(2 * np.pi * np.cumsum(45 + 40 * np.exp(-t_(d) * 10)) / SR) * env(int(d * SR), 0.01, 1.2, 4)
save("cierre", rev(x + 0.3 * sum(np.sin(2 * np.pi * f * t_(d)) * np.exp(-t_(d) * 4) for f in (1568, 2093, 2637)), 1.0, 0.4))
print("ok", len(list(O.glob("*.wav"))))
