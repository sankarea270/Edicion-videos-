"""Efectos de sonido del reel Habita.pe (v007), sintetizados desde cero con numpy.

No usan muestras de terceros: cada sonido se genera con ruido y osciladores, así que no tienen derechos de autor
ajenos. Los tiempos salen de las animaciones de cada escena (03_escenas/reel/compositions/*.html) y de la
transcripción palabra por palabra (01_transcripcion/palabras_final_corregidas.json).

Uso:  python3 generar_sfx.py <salida.wav>
"""
import sys
import wave

import numpy as np

SR = 48000
DUR = 45.6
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
# Inicio de cada escena en el montaje (index.html)
S1, S2, S3, S4, S5, S6, S7, S8 = 0, 4.4667, 10.8333, 17.0333, 24.5667, 30.5, 35.4333, 41.9667
# Volúmenes (dB de pico). Estilo «marcado tipo reel», siempre por debajo de la voz (-12 LUFS).
# v008: +5 dB sobre la v007 a petición del usuario
G = {"whoosh": -8, "whoosh_big": -5, "impact": -4, "pop": -10, "tick": -19, "click": -12,
     "punch": -8, "flick": -14, "shimmer": -12, "riser": -11}

ev = []  # (tiempo de inicio, sonido, tipo de ganancia, paneo -1..1)
W = lambda t, d=0.45, up=True, big=False, pan=0.0, pk=0.6: ev.append(
    (t - d * pk, whoosh(d, 300 if up else 3200, 3500 if up else 280, pk), "whoosh_big" if big else "whoosh", pan))
I = lambda t, pan=0.0: ev.append((t, impact(), "impact", pan))
P = lambda t, pan=0.0, hi=950: ev.append((t - 0.01, pop(hi), "pop", pan))
T = lambda t, pan=0.0, f=2600: ev.append((t, tick(f), "tick", pan))

# S1 · gancho
I(S1 + 0.82); W(S1 + 0.82, 0.35)
P(S1 + 1.26)                                   # «inmobiliario»
W(S1 + 1.85, 0.3, up=False, pan=-0.2)           # salida del titular
ev.append((2.86, punch(), "punch", 0)); P(2.88, hi=1050)        # punch-in + «carrera»
ev.append((3.82, punch(), "punch", 0)); P(3.84, hi=1150)        # reencuadre + «nivel?»
W(S1 + 4.40, 0.6, up=True, big=True)            # inundación blanca desde abajo
# S2 · logo y ecosistema
T(S2 + 0.25, -0.3, 1900); T(S2 + 0.31, 0.3, 1900)   # barras del isotipo caen
W(S2 + 0.55, 0.35)                              # la casa sube
W(S2 + 1.10, 0.35, up=False, pan=-0.4)          # el isotipo se desplaza
ev.append((S2 + 1.28, shimmer(0.9), "shimmer", 0.2))   # el wordmark se revela
W(S2 + 2.20, 0.5, up=True)                      # el logo sube y aparece él
for i in range(8):
    T(S2 + 3.30 + i * 0.09, -0.6 if i % 2 == 0 else 0.6, 2200 + 120 * i)   # 8 servicios
P(7.84)                                          # «ecosistema»
W(S2 + 4.62, 0.4, up=False)                     # salida de las etiquetas
W(S2 + 5.15, 0.55, up=True, big=True)           # iris de vuelta al exterior
ev.append((S2 + 5.77, punch(), "punch", 0))
P(9.52)                                          # «potenciar»
# S3 · BENEFICIO 01 (tasaciones, análisis, IA)
W(S3 + 0.40, 0.55, up=False, big=True)          # el panel cae desde arriba
I(S3 + 0.42)
P(S3 + 0.50); T(S3 + 1.32, 0.3)                 # tasaciones / automáticas
W(S3 + 2.48, 0.28, up=False, pan=0.3); P(S3 + 2.50); T(S3 + 3.17, 0.3)     # análisis / de mercado
W(S3 + 3.82, 0.28, up=False, pan=-0.3); P(S3 + 4.66); T(S3 + 5.38, 0.3)    # inteligencia / artificial
W(S3 + 6.10, 0.45, up=True, big=True)           # el panel llena el cuadro
# S4 · BENEFICIO 02 (CRM, procesos, chatbots 24 h)
I(S4 + 0.38); P(S4 + 0.40, hi=800)              # «CRM»
for i in range(3):
    T(S4 + 1.12 + i * 0.36, 0.2)                # para · gestionar · clientes
P(S4 + 1.84)                                     # «clientes»
W(S4 + 2.62, 0.45, up=True)                     # barrido blanco
P(S4 + 2.50, hi=850); P(S4 + 3.20)              # automatizar / procesos
for i in range(5):
    T(S4 + 2.62 + i * 0.18, -0.5 + 0.25 * i, 1700)   # nodos del flujo
W(S4 + 3.85, 0.4, up=True, pan=0.4)             # iris verde
W(S4 + 4.20, 0.35, up=False)                    # entra el chat
T(S4 + 4.64, 0)
I(S4 + 5.40)                                     # aparece «24 HORAS»
v_prev = 0
for k in range(1, 63):                           # contador 00→24 (power2.out en 0,62 s): un tic cada 2 horas
    tt = k / 100
    v = 24 * (1 - (1 - tt / 0.62) ** 2)
    if int(v // 2) > v_prev // 2:
        T(S4 + 5.5 + tt, 0, 3000)
        v_prev = int(v)
P(S4 + 6.55)                                     # «por ti.»
W(S5 + 0.12, 0.55, up=True, big=True)           # salida hacia arriba + látigo de entrada en S5
# S5 · BENEFICIO 03 (agencia de marketing)
W(S5 + 3.0, 0.7, up=False, big=False)           # el parque se oscurece tras él
I(S5 + 3.00)                                     # BENEFICIO 03
P(S5 + 3.40, hi=1000)                            # «marketing»
W(S5 + 4.25, 0.3, up=False, pan=0.3)            # sale el titular
for i, pan in enumerate([-0.6, -0.2, 0.2, 0.6]):
    ev.append((S5 + 4.30 + i * 0.08, flick(), "flick", pan))   # fotos en abanico
P(29.84)                                         # «propiedades»
W(S5 + 5.85, 0.4, up=True, pan=0.5)             # barrido blanco horizontal
# S6 · BENEFICIO 04 (capacitación, respaldo legal, equipo)
I(S6 + 0.25)
for t0 in (0.44, 1.32, 2.36, 2.90):
    W(S6 + t0 + 0.12, 0.22, up=True, pan=-0.3)   # cada línea sube
W(S6 + 0.65, 0.4, up=True, pan=0.3)              # franja de vídeo
W(S6 + 3.95, 0.35, up=False)                     # salen las líneas
P(S6 + 4.20)                                     # «creciendo.»
ev.append((S6 + 4.69 - 0.6 + 0.24, riser(0.6), "riser", 0))   # la casa crece hasta llenar el cuadro
# S7 · únete
I(S7 + 0.0); W(S7 + 0.22, 0.45, up=True, big=True)   # iris desde el verde
I(S7 + 0.95)                                     # «únete»
P(37.52)                                         # «Habita.pe»
W(S7 + 3.15, 0.45, up=True)                      # sube la tarjeta del formulario
ev.append((S7 + 4.20, click(), "click", 0))      # botón «Únete»
W(S7 + 4.60, 0.3, up=False)                      # baja la tarjeta
ev.append((S7 + 4.57, punch(), "punch", 0))      # punch-in final
P(40.72)                                         # «crecer»
W(S7 + 6.45, 0.45, up=False, big=True)           # el blanco del cierre baja
# S8 · cierre
ev.append((S8 + 0.08, shimmer(), "shimmer", 0))  # logo
for i in range(3):
    T(S8 + 0.45 + i * 0.08, 0, 2400)              # «Únete al equipo»
P(S8 + 0.90, hi=900)                              # botón
ev.append((S8 + 1.70, click(), "click", 0))       # pulsación del botón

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
