"""v002: música del usuario (Gr0za – Pop Pop Music); voz +4 dB con EQ de presencia y compresión suave (como los vídeos 3 y 4 v002); música −1 dB más bajo la voz.
Mezcla de audio del vídeo 5 de Prestaclick, v001 (mismo método y niveles que los vídeos 2–4).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal, +1,5 dB.
- Música pro, distinta a la de los vídeos 1–4 (Pixabay «The Mountain», Mixkit 130, 140 y 726): Mixkit id 33 «Motivating Mornings»
  (licencia gratuita de Mixkit), 02_recursos/audio/musica/mixkit_33.mp3, ~123 BPM, desde 53,60 s (vuelve el bajo tras el redoble
  de 52–53,5 s: el golpe cae en el primer fotograma), cama bajo la voz.
- Efectos DIFERENTES: solo efectos de Mixkit que ningún vídeo anterior de Prestaclick ha usado (los vídeos 1 y 2 usaron la
  biblioteca «SFX 1»; el 3, un banco sintetizado y las monedas Mixkit 1993 y 2003; el 4, los 39 de sfx_v4/FUENTES.md).
  Cada uno en el fotograma de su animación (03_escenas/reel/construir_v001.py), a la misma sonoridad (ponderación K),
  sin repetir ningún archivo. «on» = se alinea el inicio; «pk» = el pico; «pre» = como mucho esos segundos antes del pico.
Uso (desde video-005_prestaclick): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
SFX = A / "sfx_v5"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v002.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)  # incluye la cola congelada de T6 (0,40 s, sin voz)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[len(E) + 1] = FIN_VOZ
MUSICA = A / "musica/usuario_gr0za-pop-pop-music-627566.mp3"  # v002: música del usuario
MUS_INI = 0.02  # v002: la canción entra con todo desde el inicio


def load(path, ss=0.0):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
SFX_LUFS = -13.8


def kmax(x):
    """Sonoridad máxima (ponderación K, ventanas de 100 ms): iguala efectos cortos y largos."""
    y = lfilter(KB2, KA2, lfilter(KB1, KA1, x, axis=0), axis=0)
    w, h = int(0.1 * SR), int(0.025 * SR)
    if len(y) < w:
        y = np.pad(y, ((0, w - len(y)), (0, 0)))
    ms = [(y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)]
    return -0.691 + 10 * np.log10(max(ms) + 1e-12)


def kint(x):
    r = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr.decode())[-1])


# (escena, tiempo local, alineación, id de Mixkit, cola en s[, pre]) — tiempos de 03_escenas/reel/construir_v001.py
EVL = [
    # S1 · punch-in de cámara · clic del enfoque · billetera · billete · «+» · monedas · persiana horizontal
    (1, 0.42, "pk", 772, 0.4), (1, 0.66, "on", 1430, 0.3), (1, 1.08, "on", 1464, 0.3), (1, 1.60, "on", 1104, 0.3),
    (1, 2.02, "on", 2364, 0.2), (1, 2.06, "on", 1936, 0.6), (1, 2.62, "pk", 174, 0.25),
    # S2 · post-it pegado · etiqueta «PENDIENTE» · post-it cae · carrito rueda · bolsa · caja · barrido rápido
    (2, 0.74, "pk", 2384, 0.2), (2, 0.96, "on", 1364, 0.2), (2, 1.24, "on", 1105, 0.45), (2, 1.88, "on", 3094, 0.55),
    (2, 2.58, "on", 3192, 0.25), (2, 2.72, "pk", 2182, 0.2), (2, 3.06, "pk", 1469, 0.3),
    # S3 · esfera · se llena · salpicadura en «liquidez» · cuadrícula
    (3, 0.22, "on", 3000, 0.3), (3, 0.40, "on", 2826, 1.0), (3, 1.42, "pk", 1311, 0.5), (3, 1.58, "on", 960, 0.5),
    # S4 · cronómetro · tictac · botón · «vale» · timbre · «Rápida» · «Personalizada» · papeles · viento · check · giro 3D
    (4, 0.44, "on", 2605, 0.5), (4, 1.24, "on", 1056, 0.44), (4, 1.70, "pk", 2857, 0.15), (4, 1.72, "on", 221, 0.45),
    (4, 2.90, "on", 931, 1.0), (4, 3.66, "pk", 2600, 0.3, 0.25), (4, 4.10, "on", 1124, 0.15), (4, 4.90, "on", 2388, 0.45),
    (4, 5.80, "pk", 2653, 0.4, 0.35), (4, 5.92, "on", 952, 0.7), (4, 6.66, "pk", 2604, 0.3, 0.35),
    # S5 · confeti · balanza · cae el artículo (cámara) · monedas · equilibrio y check · celular · señal · cadena · se rompe · columnas
    (5, 0.24, "on", 2352, 0.6), (5, 0.96, "on", 1485, 0.3), (5, 2.03, "on", 1440, 0.3), (5, 2.22, "on", 3187, 0.3),
    (5, 2.28, "on", 914, 0.6), (5, 2.68, "on", 2578, 0.3), (5, 3.16, "on", 911, 0.5), (5, 3.86, "on", 2838, 0.35),
    (5, 4.18, "pk", 2177, 0.3), (5, 4.92, "pk", 164, 0.25, 0.3),
    # S6 · botón del logo · brillo · avión de papel · número · deslizador · onda final
    (6, 0.20, "on", 2365, 0.2), (6, 0.72, "on", 2350, 0.6), (6, 1.06, "on", 1491, 0.2), (6, 1.30, "on", 2344, 0.8),
    (6, 2.14, "on", 1049, 0.3), (6, 3.04, "on", 2544, 0.5),
    # S7 · v002: sin la «P»; el mismo efecto acompaña ahora el velo crema que descubre el cierre
    (7, 0.10, "pk", 2903, 1.0, 0.6),
]
EV = [(round(S[e[0]] + e[1], 4), e[2], e[3], e[4], e[5] if len(e) > 5 else None) for e in EVL]

SFX_BUS_DB = -7.2  # nivel de efectos aprobado en los vídeos 1–4
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, sid, tail, pre in EV:
    x = load(SFX / f"mixkit_{sid}.mp3")
    env = np.abs(x).max(axis=1)
    on = int(np.argmax(env > 0.05 * env.max()))
    pk = on if kind == "on" else int(np.argmax(env))
    x = x / (env.max() + 1e-9)
    end = min(len(x), pk + int(tail * SR))
    ini = on if kind == "on" else (max(0, pk - int(pre * SR)) if pre else 0)
    x = x[ini:end].copy()
    pk = pk - ini
    if pre and ini > 0:  # entrada suave del tramo recortado antes del pico
        g = min(int(0.08 * SR), pk)
        x[:g] *= np.linspace(0, 1, g)[:, None]
    f = min(int(0.15 * SR), len(x) - pk)
    if f > 0:
        x[len(x) - f:] *= np.linspace(1, 0, f)[:, None]
    x[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))[:, None]
    x = x * db(SFX_LUFS - kmax(x))
    start = int(t * SR) - pk
    a, b = max(0, start), min(n, start + len(x))
    if b > a:
        sfx[a:b] += x[a - start:b - start]

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]
# v002: «subir más y mejorar el volumen de la voz»: menos barro (250 Hz −2 dB), más presencia (3,5 kHz +2,5 dB) y aire,
# compresión suave para que las sílabas débiles se oigan; misma sonoridad que antes y +4 dB (antes +1,5 dB)
k0 = kint(voz)
bv = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af",
                     "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,highshelf=f=9000:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:knee=4",
                     "-f", "f32le", "-"], input=voz.tobytes(), capture_output=True, check=True).stdout
voz = np.frombuffer(bv, np.float32).reshape(-1, 2)[:n].copy()
voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
voz *= db(k0 - kint(voz) + 4.0)

mus = load(MUSICA, MUS_INI)[:n]
mus = mus * db(-12.3 - kint(mus) - 3.0)  # cama a −15,3 LUFS antes de la envolvente (como los vídeos 2–4)
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN_VOZ, db(-7), db(-3)).astype(np.float32)
k = int(0.12 * SR)
base = np.convolve(base, np.ones(k) / k, mode="same").astype(np.float32)
base *= np.clip(tt / 0.03, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
ve = np.abs(voz).max(axis=1)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-5), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]

b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
mix = voz + mus + sfx
mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [i for _, _, i, _, _ in EV]
dup = sorted({i for i in used if used.count(i) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f"mixkit_{i}"} for t, kk, i, _, _ in EV], open(A / "efectos_v002.json", "w"), indent=1, ensure_ascii=False)
