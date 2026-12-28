"""v003 (28-12-2026, «Del Seg 0:17 al Seg 0:22 mejorar la calidad de la voz»): voz nueva (limpiar_v003.py → voz_v003.py);
en las dos voces en off los efectos bajan 3 dB y la música 1 dB más mientras habla. Música, efectos y tiempos, los mismos de la v002.
v002: música del usuario (Ikoliks_aj – Upbeat Pop Music) desde 17,02 s; voz +4 dB con EQ de presencia y compresión suave (como los vídeos 3–5 v002); música −1 dB más bajo la voz.
Mezcla de audio del vídeo 6 de Prestaclick, v001 (mismo método y niveles que los vídeos 2–5).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal, +1,5 dB.
- Música pro, distinta a la de los vídeos 1–5 (Pixabay «The Mountain», Mixkit 130, 140, 726 y 33): Mixkit id 173
  «Better Times are Coming» (Alejandro Magaña (A. M.), synthpop, licencia gratuita de Mixkit), 02_recursos/audio/musica/mixkit_173.mp3,
  ~117 BPM, desde 2,68 s: el relleno de 24,7–26,7 s de la pista cae bajo «así es, Prestaclick» y la vuelta del ritmo (27,17 s)
  coincide con la imagen de cierre.
- Efectos DIFERENTES: solo efectos de Mixkit que ningún vídeo anterior de Prestaclick ha usado (los vídeos 1 y 2 usaron la
  biblioteca «SFX 1»; el 3, un banco sintetizado y las monedas Mixkit 1993 y 2003; el 4 y el 5, los de sfx_v4 y sfx_v5/FUENTES.md).
  Cada uno en el fotograma de su animación (03_escenas/reel/construir_v001.py), a la misma sonoridad (ponderación K),
  sin repetir ningún archivo. «on» = se alinea el inicio; «pk» = el pico; «pre» = como mucho esos segundos antes del pico.
Uso (desde video-006_prestaclick): python3 02_recursos/audio/mezcla_v003.py
"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
SFX = A / "sfx_v6"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v003.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[len(E) + 1] = FIN_VOZ
MUSICA = A / "musica/usuario_ikoliks_aj-upbeat-pop-music-423118.mp3"  # v002: música del usuario
MUS_INI = 17.02  # v002: golpe de entrada del ritmo completo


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
    # S1 · el plano se enfoca · golpe de cámara en «rápido» · latido en el pico del pulso · campana suave en «tranquilidad» · tijera
    (1, 0.30, "pk", 1168, 0.4, 0.3), (1, 1.52, "pk", 2625, 0.25, 0.3), (1, 1.63, "on", 498, 0.5), (1, 2.50, "on", 3109, 0.9),
    (1, 3.72, "pk", 2378, 0.25, 0.1),
    # S2 · la tijera se abre · tarjeta del logo · brillo · artículos · campana de cristal · teléfono · botones (2) · absorción ·
    #      perilla · clic en «créditos» · tictac y barrido del reloj
    (2, 0.25, "pk", 2632, 0.3, 0.3), (2, 0.52, "on", 1107, 0.45), (2, 1.00, "pk", 869, 0.4, 0.3), (2, 1.34, "on", 732, 0.4),
    (2, 1.75, "pk", 2183, 0.2), (2, 2.56, "on", 1461, 0.3), (2, 3.16, "on", 3124, 0.1), (2, 3.31, "on", 2580, 0.1),
    (2, 4.02, "pk", 1465, 0.25, 0.35), (2, 4.26, "on", 1062, 0.55), (2, 4.80, "pk", 1131, 0.2, 0.05), (2, 5.26, "on", 1059, 0.3),
    (2, 5.50, "pk", 2607, 0.2, 0.3),
    # S3 · el reloj se abre · tarjeta de pago · lupa · «pagar» · salen · reloj de arena · se voltea · tictac en «quedan» · diafragma
    (3, 0.20, "pk", 1474, 0.3, 0.3), (3, 0.30, "on", 2386, 0.45), (3, 0.55, "pk", 1484, 0.25, 0.25), (3, 1.36, "on", 2000, 0.6),
    (3, 1.72, "pk", 2639, 0.25, 0.3), (3, 1.80, "on", 2925, 0.2), (3, 2.40, "pk", 1493, 0.25, 0.35), (3, 2.56, "on", 1047, 0.5),
    (3, 3.30, "pk", 1133, 0.15),
    # S4 · notificaciones (2 campanas) · se van · flash de cámara · fotos en abanico · «artículos» · ondas concéntricas
    (4, 0.48, "pk", 592, 0.35, 0.1), (4, 0.76, "on", 586, 0.3), (4, 1.20, "pk", 3161, 0.3, 0.3), (4, 1.66, "on", 1137, 0.15),
    (4, 1.86, "pk", 1530, 0.15), (4, 2.66, "on", 3193, 0.4), (4, 3.30, "pk", 1146, 0.5, 0.4),
    # S5 · artículos · escudo eléctrico · insignia · destellos · sube la bóveda · portazo · rueda · luz lima «seguro» · zoom
    (5, 1.06, "on", 729, 0.3), (5, 1.80, "on", 600, 0.5), (5, 1.90, "pk", 2596, 0.4, 0.35), (5, 2.46, "on", 866, 0.5),
    (5, 3.10, "pk", 1468, 0.3, 0.2), (5, 3.88, "pk", 201, 0.6, 0.15), (5, 4.04, "on", 2856, 0.4), (5, 4.38, "on", 3151, 0.3),
    (5, 5.12, "pk", 2919, 0.2, 0.45),
    # S6 · se abre la puerta · medalla escudo · medalla corazón · salen · sello del logo · franjas
    (6, 0.04, "on", 1534, 0.55), (6, 0.26, "on", 2068, 0.5), (6, 1.18, "on", 938, 0.55), (6, 1.80, "pk", 1481, 0.25, 0.3),
    (6, 2.38, "pk", 2655, 0.35), (6, 2.92, "pk", 3114, 0.2, 0.25),
    # S7 · las franjas descubren la imagen de cierre
    (7, 0.04, "on", 2909, 1.1),
]
EV = [(round(S[e[0]] + e[1], 4), e[2], e[3], e[4], e[5] if len(e) > 5 else None) for e in EVL]

SFX_BUS_DB = -7.2  # nivel de efectos aprobado en los vídeos 1–5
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
# v003: la voz ya viene limpia, igualada y comprimida de voz_v003.py; aquí solo se pone a la sonoridad que tenía en la v002
ant = np.zeros((n, 2), np.float32); a0 = load("03_escenas/reel/assets/audio/voz.wav")[:n]; ant[:len(a0)] = a0
voz *= db(kint(ant) + 4.0 - kint(voz))

mus = load(MUSICA, MUS_INI)[:n]
mus = mus * db(-12.3 - kint(mus) - 3.0)  # cama a −15,3 LUFS antes de la envolvente (como los vídeos 2–5)
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN_VOZ, db(-7), db(-3)).astype(np.float32)
k = int(0.12 * SR)
base = np.convolve(base, np.ones(k) / k, mode="same").astype(np.float32)
base *= np.clip(tt / 0.03, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
ve = np.abs(voz).max(axis=1)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-6), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]

b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
en_off = ((tt > S[2]) & (tt < S[3])) | ((tt > S[5]) & (tt < S[6])); off = (en_off & (ve > 0.02)).astype(np.float32); off = np.convolve(off, np.ones(k) / k, mode="same"); sfx = sfx * db(-3.0 * off)[:, None]      # voces en off: efectos 3 dB más bajos mientras habla
mix = voz + mus + sfx
mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [i for _, _, i, _, _ in EV]
dup = sorted({i for i in used if used.count(i) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f"mixkit_{i}"} for t, kk, i, _, _ in EV], open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
