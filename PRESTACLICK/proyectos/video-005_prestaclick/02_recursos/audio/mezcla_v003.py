"""Mezcla de audio del vídeo 5 de Prestaclick, v003: misma música del usuario (Gr0za – Pop Pop Music) y mismo método que la v002, con la voz limpia de voz_v003.py y los efectos nuevos de las animaciones 3D.
Cada efecto va en el fotograma de su animación, a la misma sonoridad (ponderación K). «on» = se alinea el inicio; «pk» = el pico; el quinto dato = como mucho esos segundos antes del pico. Fuentes en sfx_v5/FUENTES.md.
Uso (desde video-005_prestaclick): python3 02_recursos/audio/mezcla_v003.py [salida.wav]"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
SFX = A / "sfx_v5"
import sys
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "03_escenas/reel/assets/audio/mezcla_v003.wav")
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


EV = [  # (s, alineación, id, cola[, antes del pico])
    # S1 · acercamiento en «tú» · cartera · billetes · monedas · moneda a cámara (vuelo, golpe y giro de puerta)
    (0.50, "pk", 175, .16), (1.08, "on", 1464, .3), (1.56, "on", 1104, .3), (2.00, "on", 1936, .5), (2.32, "on", 3183, .3), (2.78, "pk", 1473, .45),
    # S2 · recibo · sello «PENDIENTE» · cae · carrito · bolsa · caja · bolsa · barrido
    (3.36, "on", 2996, .22), (3.80, "pk", 1364, .2), (4.32, "pk", 1482, .25, .3), (4.72, "on", 3094, .6), (5.32, "on", 3192, .25), (5.48, "pk", 2182, .2), (5.66, "on", 2582, .3), (5.94, "pk", 168, .4),
    # S3 · el dinero sube y gira · «liquidez» · se recoge en una moneda
    (6.25, "on", 2586, 1.05), (7.40, "pk", 1311, .5), (7.98, "pk", 2343, .3, .5),
    # S4 · cronómetro · tictac · pulsador · «ding» · sale · timbre cae · suena · «rápida» · «personalizada» · papeles · viento · hojas · cambio de toma
    (8.16, "on", 1064, .3), (8.62, "on", 1056, .85), (9.64, "pk", 2857, .15), (9.70, "on", 1791, .6), (10.06, "pk", 2605, .25), (10.53, "pk", 3158, .3), (10.86, "on", 931, .9), (11.40, "pk", 2589, .3, .3), (11.80, "on", 3062, .45), (12.52, "on", 2388, .9), (13.86, "pk", 2653, .5, .3), (14.34, "pk", 1097, .3, .4), (14.70, "pk", 1471, .4),
    # S5 · estrella · balanza · cae el mando · monedas · equilibrio · todo entra en el celular · señal · cadena · se rompe · eslabón a cámara
    (14.84, "on", 871, .7), (15.56, "pk", 1485, .35), (16.17, "on", 3138, .3), (16.52, "on", 3187, .45), (16.96, "on", 914, .5), (17.38, "on", 868, .55), (17.72, "on", 911, .5), (18.45, "on", 2838, .4), (19.10, "pk", 833, .4), (19.62, "pk", 3024, .3, .45),
    # S6 · logo · brillo · mensaje · número · torres de monedas · fajo · cursor · clic · cierre
    (19.92, "on", 2365, .2), (20.30, "pk", 2638, .5, .3), (20.72, "on", 2344, .8), (21.86, "pk", 174, .2), (21.70, "on", 1939, .6), (22.25, "on", 1989, .5), (23.16, "pk", 1491, .2), (23.46, "on", 1113, .2), (23.80, "pk", 2902, 1.1, .5),
]
EV = [(e[0], e[1], e[2], e[3], e[4] if len(e) > 4 else None) for e in EV]

VOZ_LUFS = -12.2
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
v = load("03_escenas/reel/assets/audio/voz_v003.wav")
voz[:min(n, len(v))] = v[:n]
# voz_v003.py ya la entrega limpia, igualada y comprimida: aquí solo el nivel (la misma sonoridad que la v002 aprobada, +0,5 dB)
voz *= db(VOZ_LUFS - kint(voz))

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
json.dump([{"t": t, "tipo": kk, "archivo": f"mixkit_{i}"} for t, kk, i, _, _ in EV], open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
