"""Efectos de sonido del reel Habita.pe «Encuentra tu propiedad» (video-004), sintetizados desde cero con numpy.

Mismas funciones y niveles que la v008 del vídeo 2 (efectos marcados, +5,5 dB; v002 del vídeo 4: +3 dB y capa moderna). Sin muestras de terceros.
Tiempos tomados de las animaciones (03_escenas/reel/compositions/*.html) y de 01_transcripcion/palabras_montaje.json.

Uso:  python3 generar_sfx.py <salida.wav>
"""
import sys
import wave

import numpy as np

SR = 48000
DUR = 51.2002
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


def boom(dur=1.1):
    """Golpe grave moderno (tipo 808): seno que cae de 70 a 38 Hz con saturación suave y clic de ataque."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 38 + 32 * np.exp(-t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    x = np.tanh(2.2 * x)
    x[: int(0.004 * SR)] += rng.standard_normal(int(0.004 * SR)) * 0.6
    return norm(x * np.minimum(1, t / 0.002))


def glitch(dur=0.28):
    """Corte digital: ráfagas tartamudeadas de ruido y tono con reducción de bits."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    seg = int(0.022 * SR)
    for k in range(0, n, seg):
        if (k // seg) % 3 == 2:
            continue
        m = min(seg, n - k)
        f = 400 + 2600 * ((k * 7919) % 97) / 97
        x[k:k + m] = 0.6 * np.sign(np.sin(2 * np.pi * f * t[:m])) + 0.5 * rng.standard_normal(m)
    x = np.round(x * 6) / 6
    return norm(x * np.exp(-t * 6))


def blip(f0=1500, f1=2600, dur=0.09):
    """Pitido de interfaz: seno corto que sube de tono."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 + (f1 - f0) * t / dur
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.25 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return norm(x * np.minimum(1, t / 0.003) * np.exp(-t * 28))


def swipe(dur=0.22, up=True):
    """Barrido rápido y brillante (deslizar de pantalla)."""
    n = int(dur * SR)
    u = np.linspace(0, 1, n)
    fc = (1500 * (8000 / 1500) ** u) if up else (8000 * (1500 / 8000) ** u)
    x = svf_bandpass(rng.standard_normal(n), fc, 2.5)
    return norm(x * np.sin(np.pi * u) ** 1.5)


# ---------------------------------------------------------------- línea de tiempo (segundos del montaje)
S1, S2, S3, S4, S5, S6, S7 = 0, 5.7667, 13.0001, 19.7335, 32.2335, 39.2002, 47.7002
# v002: todo +3 dB respecto a la v001 y sonidos modernos nuevos (boom, glitch, blip, swipe)
G = {"whoosh": -5, "whoosh_big": -2, "impact": -1, "pop": -7, "tick": -16, "click": -9,
     "punch": -5, "flick": -11, "shimmer": -9, "riser": -8, "boom": -3, "glitch": -12, "blip": -12, "swipe": -10}
ev = []
W = lambda t, d=0.45, up=True, big=False, pan=0.0, pk=0.6: ev.append(
    (t - d * pk, whoosh(d, 300 if up else 3200, 3500 if up else 280, pk), "whoosh_big" if big else "whoosh", pan))
I = lambda t, pan=0.0: ev.append((t, impact(), "impact", pan))
P = lambda t, pan=0.0, hi=950: ev.append((t - 0.01, pop(hi), "pop", pan))
T = lambda t, pan=0.0, f=2600: ev.append((t, tick(f), "tick", pan))
K = lambda t: ev.append((t, punch(), "punch", 0))


def TY(t, dur, pan=0.0):
    """Texto que se escribe letra a letra: ráfaga corta de ticks."""
    n = max(3, min(7, int(dur / 0.12)))
    for k in range(n):
        T(t + k * dur / n, pan + (0.15 if k % 2 else -0.15), 2400 + 180 * (k % 3))


# S1 · ¿Cuántas PROPIEDADES … y ninguna SE AJUSTA
TY(S1 + 0.0, 0.45); I(S1 + 0.64)
W(S1 + 2.72, 0.3, up=False, pan=-0.3)
TY(S1 + 2.89, 0.4); K(S1 + 2.88); I(S1 + 3.54)
# S2 · papel editorial: PRESUPUESTO / CONVENCEN · negro: POCA INFORMACIÓN
W(S2 + 0.02, 0.5, up=True, big=True)              # salto a papel
TY(S2 + 0.08, 1.5, 0.2); I(S2 + 1.72)
W(S2 + 2.82, 0.3, up=False, pan=0.3)
TY(S2 + 2.98, 1.1, -0.2); I(S2 + 4.24)
K(S2 + 5.06)                                       # corte a negro
TY(S2 + 5.1, 0.55); P(S2 + 5.98, -0.2, 1050); I(S2 + 6.32)
# S3 · Por eso creamos · logo · SENCILLA · CUSCO
W(S3 + 0.05, 0.45, up=True, pan=-0.4)
TY(S3 + 0.1, 0.7)
ev.append((S3 + 1.22, shimmer(0.9), "shimmer", 0.2)); P(S3 + 1.24, 0, 1100)
TY(S3 + 2.32, 1.2, 0.2); I(S3 + 3.72)
W(S3 + 5.62, 0.3, up=False)
T(S3 + 5.8); I(S3 + 6.02)
# S4 · tarjeta con la web: casas / departamentos / terrenos · filtros · mapa · encuentra
W(S4 + 0.1, 0.55, up=True, big=True)               # sube la tarjeta
TY(S4 + 0.02, 0.5); P(S4 + 0.66, -0.3); P(S4 + 1.19, 0.0, 1050); P(S4 + 2.10, 0.3, 1100)
W(S4 + 2.80, 0.35, up=True, pan=0.3); ev.append((S4 + 2.80, flick(), "flick", 0))
TY(S4 + 2.82, 0.5)
for t0, pan in ((3.52, -0.3), (3.92, 0.3), (4.86, 0.0)):
    P(S4 + t0, pan, 1000); ev.append((S4 + t0, click(), "click", pan))
W(S4 + 6.42, 0.35, up=False, pan=-0.3); ev.append((S4 + 6.42, flick(), "flick", 0))
TY(S4 + 6.42, 1.2, -0.2); TY(S4 + 7.83, 1.4, 0.2)
I(S4 + 9.59)
W(S4 + 10.30, 0.3, up=False)
TY(S4 + 10.42, 0.8); ev.append((S4 + 10.45, flick(), "flick", 0)); I(S4 + 11.32)
# S5 · Y si necesitas AYUDA · asistente con INTELIGENCIA ARTIFICIAL · PREFERENCIAS
W(S5 + 0.05, 0.4, up=False, pan=0.4)
TY(S5 + 0.1, 0.5); I(S5 + 1.20)
W(S5 + 1.92, 0.5, up=True, big=True)               # entra el asistente
TY(S5 + 1.95, 0.75, 0.2); I(S5 + 2.72); ev.append((S5 + 3.25, shimmer(0.9), "shimmer", 0.3)); P(S5 + 3.25)
W(S5 + 3.86, 0.3, up=False)
TY(S5 + 5.5, 0.35); I(S5 + 5.88)
# S6 · Deja de buscar entre CIENTOS de anuncios · HABITA.PE · PROPIEDAD
W(S6 + 0.04, 0.4, up=True, pan=-0.3)
TY(S6 + 0.02, 0.85); I(S6 + 1.28); P(S6 + 1.97, 0.2)
W(S6 + 2.56, 0.3, up=False)
TY(S6 + 4.78, 0.3); K(S6 + 5.30); I(S6 + 5.32)
TY(S6 + 6.02, 0.9, 0.2); I(S6 + 7.42)
ev.append((S7 - 0.6, riser(0.6), "riser", 0))      # sube el papel
W(S7 - 0.05, 0.55, up=True, big=True)
# S7 · cierre
I(S7 + 0.02)
ev.append((S7 + 0.10, shimmer(), "shimmer", 0))    # logo
TY(S7 + 0.35, 0.45); I(S7 + 0.70); I(S7 + 0.90)
T(S7 + 1.10, 0, 2400)

# ---------------------------------------------------------------- capa moderna (v002)
B = lambda t: ev.append((t, boom(), "boom", 0))
GL = lambda t, pan=0.0: ev.append((t, glitch(), "glitch", pan))
BL = lambda t, pan=0.0, f0=1500, f1=2600: ev.append((t, blip(f0, f1), "blip", pan))
SW = lambda t, pan=0.0, up=True: ev.append((t - 0.08, swipe(0.22, up), "swipe", pan))
# golpes graves en las palabras clave principales
for t in (S1 + 0.64, S1 + 3.54, S2 + 1.72, S2 + 4.24, S2 + 5.98, S3 + 3.72, S3 + 6.02,
          S4 + 9.59, S4 + 11.32, S5 + 2.72, S5 + 5.88, S6 + 1.28, S6 + 5.32, S6 + 7.42, S7 + 0.70):
    B(t)
# glitch en los cortes de plano y cambios de toma
for t, pan in ((S2, 0.0), (S2 + 5.06, 0.2), (S3, -0.2), (S4, 0.0), (S4 + 2.80, 0.3), (S4 + 6.42, -0.3),
               (S4 + 10.45, 0.2), (S5, 0.0), (S5 + 1.90, 0.3), (S5 + 3.86, -0.3), (S6, 0.0)):
    GL(t, pan)
# barridos al aparecer cada frase
for t, pan in ((S1 + 0.0, -0.3), (S1 + 2.89, 0.3), (S2 + 0.08, -0.3), (S2 + 2.98, 0.3), (S2 + 5.10, 0),
               (S3 + 0.10, -0.3), (S3 + 2.32, 0.3), (S4 + 0.02, -0.2), (S4 + 2.82, 0.2), (S4 + 6.42, -0.2),
               (S4 + 10.42, 0.2), (S5 + 0.10, -0.3), (S5 + 1.95, 0.3), (S5 + 5.50, 0), (S6 + 0.02, -0.3),
               (S6 + 4.78, 0.3), (S6 + 6.02, -0.2), (S7 + 0.35, 0)):
    SW(t, pan)
# pitidos de interfaz en el logo, los chips, el mapa y el asistente
for t, pan, f0, f1 in ((S3 + 1.22, 0, 1800, 3000), (S4 + 3.52, -0.3, 1400, 2200), (S4 + 3.92, 0.3, 1600, 2500),
                       (S4 + 4.86, 0, 1800, 2900), (S4 + 9.59, 0, 2000, 3200), (S5 + 2.27, 0.3, 1600, 2800),
                       (S5 + 3.25, -0.3, 2000, 3300), (S6 + 5.32, 0, 1800, 3000), (S7 + 0.10, 0, 2000, 3400)):
    BL(t, pan, f0, f1)
ev.append((S6 + 3.90, riser(0.9), "riser", 0))     # sube la tensión antes de «Entra a Habita.pe»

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
