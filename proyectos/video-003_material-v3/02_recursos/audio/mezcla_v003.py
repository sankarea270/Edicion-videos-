"""Mezcla de audio del vídeo 3, v003 (basada en v002: voz + música (Mixkit) + efectos de sonido (Mixkit).

- Cada efecto se coloca alineando su PICO con el instante exacto (palabra de la transcripción o corte de toma),
  para que suene justo cuando aparece el texto o entra la toma.
- v003: los efectos son golpes cortos con mucho pico; en la v002 el limitador final los aplastaba y quedaban solo
  1–2 dB por encima de la voz. Ahora el bus de efectos se comprime aparte (más denso, sin picos) y se suma con ganancia.
- Música «Better Times are Coming» (Mixkit, id 173) con atenuación automática bajo la voz (sidechain) y subida en el cierre.
Uso (desde la carpeta del proyecto video-003_material-v3): python3 02_recursos/audio/mezcla_v002.py
Salida: 03_escenas/reel/assets/audio/mezcla_v002.wav (48 kHz estéreo)
"""
import subprocess, pathlib, json
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v003.wav")
TOTAL = 29.0957 + 3.5


def load(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


# Tipos de efecto: (id Mixkit, ganancia dB tras normalizar el pico a 0 dBFS)
FX = {  # ganancia en dB con el pico de cada efecto normalizado a 0 dBFS
    "whoosh": ("1490", -3), "sweep": ("166", -4), "swoosh": ("3115", -3), "accent": ("1464", -4),
    "impact": ("772", -4), "pop": ("2364", 6), "bubble": ("2357", 0), "light": ("3005", -3),
    "coins": ("1993", 0), "moneybag": ("1989", -2), "coins2": ("2003", 0), "msg": ("2354", 6),
    "tech": ("3124", -5), "hit": ("2903", -3),
}
# (instante en segundos del montaje, tipo) — sincronizado con 01_transcripcion/palabras_montaje.json y el EDL
EV = [
    (0.04, "light"), (0.89, "impact"), (1.19, "pop"), (1.19, "coins2"),
    (3.40, "sweep"), (3.83, "impact"),
    (4.5712, "whoosh"), (5.26, "bubble"), (5.79, "bubble"), (6.30, "pop"),
    (7.69, "accent"), (7.77, "pop"), (8.13, "light"),
    (9.29, "swoosh"), (9.48, "impact"),
    (10.8442, "whoosh"), (11.40, "bubble"), (11.43, "tech"), (12.51, "light"), (12.98, "impact"), (13.30, "pop"),
    (14.1475, "whoosh"), (14.66, "sweep"), (14.77, "bubble"), (14.70, "accent"),
    (17.15, "whoosh"), (17.18, "bubble"),
    (19.4861, "whoosh"), (20.71, "sweep"), (21.59, "impact"), (21.97, "swoosh"),
    (22.62, "light"), (22.84, "coins"), (22.86, "moneybag"), (23.43, "coins2"),
    (24.3243, "whoosh"), (25.50, "pop"), (26.63, "pop"), (27.36, "impact"), (28.00, "msg"),
    (29.0957, "whoosh"), (29.30, "hit"), (30.0, "tech"),
]

SFX_BUS_DB = 9  # ganancia del bus de efectos tras la compresión
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
cache = {}
for t, kind in EV:
    fid, g = FX[kind]
    if fid not in cache:
        x = load(A / "mixkit_sfx" / f"{fid}.mp3")
        env = np.abs(x).max(axis=1)
        pk = int(np.argmax(env))
        x = x / (env.max() + 1e-9)
        cache[fid] = (x, pk)
    x, peak = cache[fid]
    start = int(t * SR) - peak
    a, b = max(0, start), min(n, start + len(x))
    sfx[a:b] += x[a - start:b - start] * db(g)

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]

mus = load(A / "musica" / "173.mp3")[:n]
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
# Envolvente de la música: fundido de entrada, cama baja bajo la voz con atenuación por sidechain, subida en el cierre, fundido de salida
tt = np.arange(n) / SR
base = np.where(tt < 29.0957, db(-14), db(-8)).astype(np.float32)
base *= np.clip(tt / 0.6, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
# sidechain: −6 dB extra mientras hay voz (envolvente suavizada de 120 ms)
ve = np.abs(voz).max(axis=1)
k = int(0.12 * SR)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-6), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]

# Bus de efectos: compresión rápida y fuerte para quitarles el pico y darles cuerpo
b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
mix = voz + mus + sfx
raw = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                      "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB",
                      "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos")
json.dump([{"t": t, "tipo": k, "mixkit_id": FX[k][0]} for t, k in EV], open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
