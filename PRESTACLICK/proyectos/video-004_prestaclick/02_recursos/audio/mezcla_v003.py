"""v003 (27-12-2026, «Del seg 0:08 al 0:14 el audio está medio distorsionado, mejorar la calidad; y mejora la voz»): voz nueva (limpiar_v003.py → voz_v003.py);
en la voz en off los efectos bajan 3 dB y la música 1 dB más mientras habla. Música, efectos y tiempos, los mismos de la v002.
v002: música del usuario (Twisterium – Summer Fever) desde el inicio; voz +4 dB con EQ de presencia y compresión suave (como el vídeo 3 v002); música −1 dB más bajo la voz.
Mezcla de audio del vídeo 4 de Prestaclick, v001 (mismo método y niveles que los vídeos 2 y 3).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal, +1,5 dB.
- Música pro, distinta a la de los vídeos 1–3 (Pixabay «The Mountain», Mixkit 130 y Mixkit 140): Mixkit id 726 «Uplifting Bass»
  (licencia gratuita de Mixkit), 02_recursos/audio/musica/mixkit_726.mp3, ~136 BPM, desde 14,37 s (entrada de batería y bajo:
  el golpe cae en el primer fotograma), cama bajo la voz.
- Efectos DIFERENTES (pedido del usuario): solo efectos de Mixkit que ningún vídeo anterior de Prestaclick ha usado
  (los vídeos 1 y 2 usaron la biblioteca «SFX 1»; el 3, un banco sintetizado y las monedas Mixkit 1993 y 2003).
  Cada uno en el fotograma de su animación (03_escenas/reel/construir_v001.py), a la misma sonoridad (ponderación K),
  sin repetir ningún archivo. «on» = se alinea el inicio; «pk» = el pico.
Uso (desde video-004_prestaclick): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
SFX = A / "sfx_v4"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v003.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[len(E) + 1] = FIN_VOZ
MUSICA = A / "musica/usuario_twisterium-summer-fever-644053.mp3"  # v002: música del usuario
MUS_INI = 0.12  # v002: primer golpe de la canción (entra con todo desde ahí)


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


# (escena, tiempo local, alineación, id de Mixkit, cola en s) — tiempos de 03_escenas/reel/construir_v001.py
EVL = [
    # S1 · recibo impreso · sello «POR PAGAR» · piezas del billete · falta una · cortina lima
    (1, 0.30, "on", 2383, 0.9), (1, 1.06, "pk", 2995, 0.5), (1, 2.40, "on", 2577, 0.4), (1, 2.49, "on", 1109, 0.4),
    (1, 2.58, "on", 2568, 0.3), (1, 2.92, "on", 2569, 0.6), (1, 3.12, "pk", 1492, 0.5),
    # S2 · subrayado a mano · logo que gira · ondas y chispas · barrido vertical
    (2, 0.76, "on", 2376, 1.0), (2, 1.60, "on", 3005, 0.4), (2, 1.68, "on", 3083, 1.2), (2, 2.18, "pk", 166, 0.4),
    # S3 · velocímetro · aguja al máximo · circuitos · candado · puertas
    (3, 0.86, "on", 2618, 0.6), (3, 1.40, "pk", 1714, 0.7), (3, 1.96, "on", 2602, 0.9), (3, 2.50, "pk", 2858, 0.4),
    (3, 3.02, "pk", 2608, 0.4),
    # S4 · puertas que se abren · reloj · moneda · tres tarjetas · lío · recta · cortina lima
    (4, 0.04, "on", 2619, 0.6), (4, 0.50, "on", 1063, 1.1), (4, 1.72, "on", 1999, 1.0), (4, 3.38, "on", 2357, 0.5),
    (4, 3.88, "on", 2358, 0.4), (4, 4.76, "on", 2356, 0.3), (4, 4.84, "on", 2369, 0.7), (4, 5.62, "on", 2870, 0.8),
    (4, 6.36, "pk", 1490, 0.5),
    # S5 · teléfono · sincroniza · créditos · avance · semana · día marcado · aviso · campana · barrido vertical
    (5, 1.20, "pk", 1489, 0.6), (5, 1.56, "on", 2574, 0.9), (5, 3.02, "on", 2573, 0.5), (5, 3.22, "on", 1120, 0.3),
    (5, 3.62, "on", 3120, 0.6), (5, 4.04, "on", 2866, 0.5), (5, 4.52, "on", 2354, 0.5), (5, 5.16, "on", 933, 1.0), (5, 5.58, "pk", 175, 0.3),
    # S6 · abanico de billetes · clic del cursor · onda · cortina lima
    (6, 1.50, "on", 2380, 0.8), (6, 2.64, "on", 1117, 0.3), (6, 2.68, "on", 951, 1.0), (6, 3.16, "pk", 3115, 0.3),
    # S7 · cierre
    (7, 0.30, "on", 2867, 1.0),
]
EV = [(round(S[sc] + t, 4), k, i, tail) for sc, t, k, i, tail in EVL]

SFX_BUS_DB = -7.2  # nivel de efectos aprobado en los vídeos 1–3
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, sid, tail in EV:
    x = load(SFX / f"mixkit_{sid}.mp3")
    env = np.abs(x).max(axis=1)
    on = int(np.argmax(env > 0.05 * env.max()))
    pk = on if kind == "on" else int(np.argmax(env))
    x = x / (env.max() + 1e-9)
    end = min(len(x), pk + int(tail * SR))
    x = x[on if kind == "on" else 0:end].copy()
    pk = 0 if kind == "on" else pk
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
NIVEL_V002 = kint(np.pad(load("03_escenas/reel/assets/audio/voz.wav")[:n], ((0, max(0, n - len(load("03_escenas/reel/assets/audio/voz.wav")))), (0, 0)))) + 4.0
voz *= db(NIVEL_V002 - kint(voz))

mus = load(MUSICA, MUS_INI)[:n]
mus = mus * db(-12.3 - kint(mus) - 3.0)  # cama a −15,3 LUFS antes de la envolvente (como los vídeos 2 y 3)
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
off = ((tt > S[4]) & (tt < S[5]) & (ve > 0.02)).astype(np.float32); off = np.convolve(off, np.ones(k) / k, mode="same"); sfx = sfx * db(-3.0 * off)[:, None]      # voz en off: efectos 3 dB más bajos mientras habla
mix = voz + mus + sfx
mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [i for _, _, i, _ in EV]
dup = sorted({i for i in used if used.count(i) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f"mixkit_{i}"} for t, kk, i, _ in EV], open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
