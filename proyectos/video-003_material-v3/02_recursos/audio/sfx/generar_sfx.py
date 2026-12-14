"""Efectos de sonido del reel Habita.pe «Plan de referidos» (video-003), sintetizados desde cero con numpy.

Mismas funciones y niveles que la v008 del vídeo 2 (efectos marcados, +5,5 dB). Sin muestras de terceros.
Tiempos tomados de las animaciones (03_escenas/reel/compositions/*.html) y de 01_transcripcion/palabras_montaje.json.

Uso:  python3 generar_sfx.py <salida.wav>
"""
import sys
import wave

import numpy as np

SR = 48000
DUR = 32.5957
rng = np.random.default_rng(7)  # semilla fija: el resultado es siempre el mismo


def db(x):
    return 10 ** (x / 20)


def env_ar(n, attack, release_curve=4.0):
    """Envolvente de ataque lineal y caída exponencial."""
    a = max(1, int(attack * SR))
    e = np.ones(n)
    e[:a] = np.linspace(0, 1, a)
    t = np.linspace(0, 1, n - a)
    e[a:] = np.exp(-release_curve * t)
    return e


def svf_bandpass(x, fc, q=1.2):
    """Filtro de estado variable con frecuencia de corte que cambia en el tiempo (fc: array por muestra)."""
    y = np.zeros_like(x)
    low = band = 0.0
    f = 2 * np.sin(np.pi * np.clip(fc, 20, SR / 6) / SR)
    damp = 1 / q
    for i in range(len(x)):
        high = x[i] - low - damp * band
        band += f[i] * high
        low += f[i] * band
        y[i] = band
    return y


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def norm(x):
    m = np.max(np.abs(x))
    return x / m if m > 0 else x


# ---------------------------------------------------------------- sonidos (mono, pico 1.0)
def whoosh(dur=0.5, f0=300, f1=3500, peak=0.6, q=1.4):
    """Barrido de aire: ruido filtrado cuyo filtro sube (o baja) y una envolvente que crece y cae."""
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    fc = f0 * (f1 / f0) ** t
    x = svf_bandpass(rng.standard_normal(n), fc, q)
    e = np.where(t < peak, (t / peak) ** 2, np.exp(-6 * (t - peak) / (1 - peak)))
    return norm(x * e)


def impact(dur=0.9, f_hi=110, f_lo=42):
    """Golpe grave: seno con caída de tono, más un chasquido de ruido al inicio."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f_lo + (f_hi - f_lo) * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.5)
    click = onepole_lp(rng.standard_normal(n), 2500) * np.exp(-t * 60) * 0.8
    return norm(np.tanh(1.6 * (body + click)))


def pop(f_hi=950, f_lo=320, dur=0.11):
    """«Pop» corto para las palabras clave."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f_lo + (f_hi - f_lo) * np.exp(-t * 45)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ar(n, 0.002, 7)
    return norm(s)


def tick(f=2600, dur=0.03):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.4 * rng.standard_normal(n) * np.exp(-t * 400)) * np.exp(-t * 160)
    return norm(s)


def click(dur=0.06):
    """Clic de botón: dos transitorios muy cortos."""
    n = int(dur * SR)
    s = np.zeros(n)
    for off, g in [(0, 1.0), (int(0.028 * SR), 0.6)]:
        m = int(0.012 * SR)
        tt = np.arange(m) / SR
        s[off:off + m] += g * np.sin(2 * np.pi * 1800 * tt) * np.exp(-tt * 500)
    return norm(s)


def punch(dur=0.35):
    """Golpe de cámara para los acercamientos: aire corto más un grave pequeño."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    air = svf_bandpass(rng.standard_normal(n), np.full(n, 1800.0), 0.9) * np.exp(-t * 22)
    low = np.sin(2 * np.pi * (60 + 80 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    return norm(0.7 * air + low)


def flick(dur=0.12):
    """Tarjeta que se abre en abanico."""
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    x = svf_bandpass(rng.standard_normal(n), 2500 + 3000 * t, 1.1)
    return norm(x * np.sin(np.pi * t) ** 2)


def shimmer(dur=1.4):
    """Brillo del logo en el cierre: campana suave con parciales inarmónicos."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f, g, d in [(1318.5, 1, 3.0), (1975.5, .6, 3.6), (2637, .4, 4.5), (3951, .25, 6), (5274, .15, 7)]:
        s += g * np.sin(2 * np.pi * f * t) * np.exp(-t * d)
    s *= np.minimum(1, t / 0.004)
    return norm(s)


def riser(dur=0.6):
    n = int(dur * SR)
    t = np.linspace(0, 1, n)
    x = svf_bandpass(rng.standard_normal(n), 400 * (6000 / 400) ** t, 2.0)
    return norm(x * t ** 2.2)


# ---------------------------------------------------------------- línea de tiempo (segundos del montaje)
S1, S2, S3, S4, S5, S6, S7 = 0, 4.5712, 10.8442, 14.1475, 19.4861, 24.3243, 29.0957
G = {"whoosh": -8, "whoosh_big": -5, "impact": -4, "pop": -10, "tick": -19, "click": -12,
     "punch": -8, "flick": -14, "shimmer": -12, "riser": -11}
ev = []
W = lambda t, d=0.45, up=True, big=False, pan=0.0, pk=0.6: ev.append(
    (t - d * pk, whoosh(d, 300 if up else 3200, 3500 if up else 280, pk), "whoosh_big" if big else "whoosh", pan))
I = lambda t, pan=0.0: ev.append((t, impact(), "impact", pan))
P = lambda t, pan=0.0, hi=950: ev.append((t - 0.01, pop(hi), "pop", pan))
T = lambda t, pan=0.0, f=2600: ev.append((t, tick(f), "tick", pan))
K = lambda t: ev.append((t, punch(), "punch", 0))

# S1 · ¿Sabías que puedes GANAR DINERO … vender su PROPIEDAD?
T(S1 + 0.02, 0, 2200)
I(S1 + 0.86); P(S1 + 1.16, hi=1050)
W(S1 + 2.30, 0.3, up=False, pan=-0.3)
W(S1 + 3.45, 0.5, up=True, big=True)              # entra la plataforma (listados)
T(S1 + 3.44, 0.3); I(S1 + 3.80)
# S2 · amigo, vecino, familiar · casa o terreno · oportunidad
W(S2 + 0.10, 0.35, up=False, pan=0.4)             # corte a T2
P(S2 + 0.66, -0.3); P(S2 + 1.20, 0.3, 1050); I(S2 + 1.70)
W(S2 + 2.48, 0.3, up=False)
I(S2 + 3.17); P(S2 + 3.56, hi=1100)
W(S2 + 4.30, 0.3, up=False, pan=-0.3)
K(S2 + 4.74); I(S2 + 4.88)
# S3 · en Habita.pe creamos nuestro PLAN DE REFERIDOS
W(S3 + 0.12, 0.4, up=True, pan=-0.4)
ev.append((S3 + 0.56, shimmer(0.9), "shimmer", 0.2))   # logo
W(S3 + 1.70, 0.28, up=True)
T(S3 + 1.66, -0.2); I(S3 + 2.10); I(S3 + 2.43)
# S4 · tarjeta del plan: 01 / 02
W(S4 + 0.10, 0.35, up=False, pan=0.3)
W(S4 + 0.62, 0.45, up=True)                        # sube la tarjeta
P(S4 + 0.62, -0.2)                                 # paso 01
W(S4 + 3.12, 0.45, up=True, big=True)              # entra la plataforma (CRM)
P(S4 + 3.03, 0.2, 1050)                            # paso 02
W(S4 + 5.20, 0.3, up=False)                        # baja la tarjeta
# S5 · concretamos la VENTA · una COMISIÓN
W(S5 + 0.10, 0.35, up=True, pan=-0.3)
W(S5 + 1.30, 0.4, up=True, big=True)               # entra el panel
T(S5 + 1.26, 0.3); I(S5 + 2.07)
K(S5 + 2.48)
T(S5 + 3.12, -0.2); I(S5 + 3.32)
ev.append((S5 + 3.40, shimmer(1.0), "shimmer", 0.3))
# S6 · tú nos CONECTAS / nosotros nos ENCARGAMOS / y todos GANAMOS
W(S6 + 0.10, 0.35, up=False, pan=0.4)
for t0, pan in ((0.76, -0.3), (2.07, 0.0), (2.62, 0.3)):
    T(S6 + t0, pan); P(S6 + t0 + 0.30, pan, 1000)
I(S6 + 2.92)
W(S6 + 3.70, 0.3, up=True)
ev.append((S7 - 0.6, riser(0.6), "riser", 0))      # el verde sube
W(S7 - 0.05, 0.55, up=True, big=True)
# S7 · cierre
I(S7 + 0.02)
ev.append((S7 + 0.10, shimmer(), "shimmer", 0))    # logo
I(S7 + 0.60)
T(S7 + 1.00, 0, 2400)

# ---------------------------------------------------------------- mezcla
n_total = int(DUR * SR)
bus = np.zeros((n_total, 2))
for t0, snd, kind, pan in ev:
    i0 = int(max(0, t0) * SR)
    snd = snd[: n_total - i0] * db(G[kind])
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    bus[i0:i0 + len(snd), 0] += snd * gl * np.sqrt(2)
    bus[i0:i0 + len(snd), 1] += snd * gr * np.sqrt(2)

# Cola de sala corta (convolución con ruido que decae) para que los efectos no suenen «secos»
ir_n = int(0.5 * SR)
ir = rng.standard_normal((ir_n, 2)) * np.exp(-np.linspace(0, 9, ir_n))[:, None]
ir /= np.sqrt(np.sum(ir ** 2, axis=0))
nfft = 1 << int(np.ceil(np.log2(n_total + ir_n)))
wet = np.stack([np.fft.irfft(np.fft.rfft(bus[:, c], nfft) * np.fft.rfft(ir[:, c], nfft), nfft)[:n_total] for c in range(2)], 1)
bus = bus + 0.18 * wet

peak = np.max(np.abs(bus))
if peak > db(-1):
    bus *= db(-1) / peak
pcm = (np.clip(bus, -1, 1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f"{len(ev)} efectos, pico {20 * np.log10(np.max(np.abs(bus))):.1f} dBFS -> {sys.argv[1]}")
