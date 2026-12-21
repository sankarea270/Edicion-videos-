"""v002: música del usuario (Kulakovka – Dance Upbeat Pop) desde 16,02 s; voz +4 dB con EQ de presencia y compresión suave; música −1 dB más bajo la voz.
Mezcla de audio del vídeo 3 de Prestaclick, v001 (mismo método y niveles que el vídeo 2 aprobado).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal, +1,5 dB.
- Música (pedida: «música acorde», distinta a la del vídeo 2): Mixkit id 140 (licencia gratuita de Mixkit),
  02_recursos/audio/musica/mixkit_140.mp3, ~99 BPM, desde 19,27 s (entrada del bajo y la batería), cama bajo la voz.
- Efectos DIFERENTES (pedido del usuario): banco nuevo sintetizado para cada animación de este vídeo
  (02_recursos/audio/sintetizar_sfx.py → sfx_v3/), dos monedas de Mixkit (1993, 2003) y los únicos efectos de la biblioteca
  «SFX 1» que los vídeos 1 y 2 no usaron (Riser_1, ui_error_01, wooshboom_4). Cada uno en el fotograma de su animación
  (03_escenas/reel/construir_v001.py), a la misma sonoridad (ponderación K). «on» = se alinea el inicio; «pk» = el pico.
Uso (desde video-003_prestaclick): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json, collections
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
LIB = pathlib.Path("../video-001_prestaclick/02_recursos/audio/sfx")  # biblioteca «SFX 1» (solo los no usados)
V3 = A / "sfx_v3"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v002.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[len(E) + 1] = FIN_VOZ
MUSICA = A / "musica/usuario_kulakovka-dance-upbeat-pop-611603.mp3"  # v002: música del usuario
MUS_INI = 16.02  # v002: golpe de entrada del ritmo completo (117 BPM)


def load(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
SFX_LUFS = -13.8


def kmax(x):
    y = lfilter(KB2, KA2, lfilter(KB1, KA1, x, axis=0), axis=0)
    w, h = int(0.1 * SR), int(0.025 * SR)
    if len(y) < w:
        y = np.pad(y, ((0, w - len(y)), (0, 0)))
    ms = [(y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)]
    return -0.691 + 10 * np.log10(max(ms) + 1e-12)


G = collections.defaultdict(float)
ONSET = {"type"}
TAIL = {"type": 1.6, "hit": 3.0}



def load_from(path, ss):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def kint(x):
    r = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True)
    import re
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr.decode())[-1])

# (escena, tiempo local, alineación, archivo) — tiempos de 03_escenas/reel/construir_v001.py
EVL = [
    # S1 · Cusco · fecha de pago (calendario) · dinero incompleto (barra) · esto te interesa
    (1, 0.10, "on", "cinta_rasgar"), (1, 0.30, "on", "chincheta"), (1, 1.20, "on", "tarjeta_golpe"),
    (1, 1.45, "on", "hoja_1"), (1, 1.69, "on", "hoja_2"), (1, 2.40, "on", "rotulador"),
    (1, 3.20, "on", "barra_sube"), (1, 3.92, "on", "atasco"), (1, 3.95, "on", "lib:ui_error_01"),
    (1, 4.48, "pk", "barrido_2"), (1, 4.87, "on", "golpe_zoom"), (1, 5.08, "on", "marcador"), (1, 5.52, "pk", "barrido_1"),
    # S2 · logo · préstamos rápidos · hasta S/ 2,000 (odómetro, monedas) · cinta de artículos · sello de garantía
    (2, 0.25, "on", "destello"), (2, 2.40, "on", "zip"), (2, 3.36, "on", "odometro"),
    (2, 4.27, "pk", "mixkit:1993"), (2, 4.80, "on", "banda"), (2, 6.28, "pk", "lib:Riser_1"), (2, 6.52, "on", "sello"),
    (2, 7.30, "pk", "barrido_3"),
    # S3 · y lo mejor (estrellas) · no tienes que vender (etiqueta tachada que cae)
    (3, 0.45, "on", "estrellas"), (3, 1.00, "on", "balanceo"), (3, 1.56, "on", "tachon_1"), (3, 1.72, "on", "tachon_2"),
    (3, 2.00, "on", "caida"), (3, 2.55, "pk", "barrido_4"),
    # S4 · recuperarlo (el artículo vuelve) · anillo que se completa · check
    (4, 0.35, "on", "sube"), (4, 0.91, "on", "anillo"), (4, 2.05, "on", "check"),
    # S5 · voz en off: escena clara · tasación (peana, lupa, escaneo) · rápida · sin compromiso
    (5, 0.00, "on", "apertura"), (5, 2.62, "on", "lib:wooshboom_4"), (5, 2.70, "on", "mixkit:2003"), (5, 3.70, "on", "lupa"), (5, 4.46, "on", "escaneo"),
    (5, 4.95, "on", "pulsa_1"), (5, 5.38, "on", "pulsa_2"), (5, 6.28, "pk", "barrido_1"),
    # S6 · escríbenos (chat) · somos Prestaclick (logo)
    (6, 0.20, "on", "escribiendo"), (6, 0.88, "on", "burbuja"), (6, 0.95, "on", "teclas"), (6, 3.00, "on", "destello"),
    # S7 · cierre
    (7, 0.00, "on", "cierre"),
]
EV = [(round(S[sc] + t, 4), k, f) for sc, t, k, f in EVL]

SFX_BUS_DB = -7.2  # v006: −1,5 dB más
_OLD_SFX = -5.71  # v005: −15 % (×0,85 = −1,41 dB) a pedido del usuario; antes −4.3  # nivel de los efectos aprobado en Habita (vídeo 1 v004)
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, fid in EV:
    x = load(LIB / f"{fid[4:]}.wav" if fid.startswith("lib:") else V3 / f"mixkit_{fid[7:]}.mp3" if fid.startswith("mixkit:") else V3 / f"{fid}.wav")
    env = np.abs(x).max(axis=1)
    on = int(np.argmax(env > 0.05 * env.max()))
    pk = on if kind == "on" else int(np.argmax(env))
    x = x / (env.max() + 1e-9)
    end = min(len(x), pk + int(TAIL.get(kind, 2.4) * SR))
    x = x[:end].copy()
    f = min(int(0.25 * SR), end - pk)
    if f > 0:
        x[end - f:] *= np.linspace(1, 0, f)[:, None]
    x[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
    x = x * db(SFX_LUFS - kmax(x))
    start = int(t * SR) - pk
    a, b = max(0, start), min(n, start + len(x))
    if b > a:
        sfx[a:b] += x[a - start:b - start] * 1.0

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

mus = load_from(MUSICA, MUS_INI)[:n]
mus = mus * db(-12.3 - kint(mus) - 3.0)  # cama a −15,3 LUFS antes de la envolvente (como el vídeo 1 v006)
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN_VOZ, db(-7), db(-3)).astype(np.float32)
base *= np.clip(tt / 0.4, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
ve = np.abs(voz).max(axis=1)
k = int(0.12 * SR)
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
mix[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [f for _, _, f in EV]
dup = sorted({f for f in used if used.count(f) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v002.json", "w"), indent=1, ensure_ascii=False)
