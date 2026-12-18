"""Mezcla del vídeo 1 de High Academy (v003): voz + música Mixkit «Mi Gente» + efectos Mixkit de comedia/transición.
- Cada efecto se normaliza a la misma sonoridad percibida (K-weighting BS.1770, máximo en ventanas de 100 ms): ninguno suena más que otro.
- Música bajo la voz (cama), se agacha un poco más mientras habla y sube en el cierre, con fundidos.
- Limitador final suave. v003: memes «piensa pe chato» completo y «¿de serio? jajaja». v002: montaje sin pausas largas (edl.json) + audio del meme del usuario, igualado a la voz; música más baja durante el meme.
- Uso (desde video-001_high-academy): python3 02_recursos/audio/mezcla_v005.py"""
import subprocess, json, pathlib
import numpy as np
from scipy.signal import lfilter

SR = 48000
A = pathlib.Path("02_recursos/audio")
M = A / "mixkit"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v005.wav")
EDL = json.load(open("edl.json"))
FIN = EDL["fin_voz"]
TOTAL = round(FIN + 6.0, 3)   # v004: cierre de 6 s
MEMES = [s for s in EDL["segmentos"] if s["toma"].startswith("MEME")]
SFX_LUFS = -16.0      # sonoridad común de cada efecto (máximo a corto plazo)
VOZ_DB = 3.0         # v005: el cliente pide más volumen de voz
SFX_BUS_DB = -6.0     # bus de efectos por debajo de la voz
MUS_DB = -11.0        # cama de música respecto a su original

def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)

db = lambda x: 10 ** (x / 20)
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]

def kmax(x):
    y = lfilter(B2, A2, lfilter(B1, A1, x)); w, h = int(.1 * SR), int(.025 * SR)
    p = [np.mean(y[i:i + w] ** 2) for i in range(0, max(1, len(y) - w), h)]
    return -0.691 + 10 * np.log10(max(max(p), 1e-12))

# (tiempo de montaje en s, archivo, ajuste fino dB) — sincronizado con construir_v001.py
EV = [  # sincronizado con construir_v002.py (edl.json)
    (0.00, "air_woosh", -3),            # arranque
    (0.66, "short_bass_hit", 0),        # «2027» cae detrás de la cabeza
    (2.76, "hard_pop_click", 0),        # «UNSAAC»
    (3.55, "fast_whoosh", -1),          # entra el meme «piensa pe chato»
    (8.00, "fast_whoosh", -2),          # vuelve T2
    (8.76, "long_pop", 0),              # icono grupo
    (10.31, "hard_pop_click", -1),       # icono birrete
    (11.49, "whoosh_impact", -2),       # «MATERIAL ACTUALIZADO»
    (12.89, "air_woosh", -3),           # corte a T3
    (13.41, "cool_impact", 0),          # «Tony Montana»: golpe de zoom
    (14.95, "air_woosh", -1),           # entra el meme «¿de serio? jajaja»
    (17.70, "air_woosh", -4),           # vuelve T3
    (18.97, "winning_bonus", -2),       # «elevarás tu nivel»: flecha que sube
    (19.81, "fast_whoosh", -2),         # corte a T4
    (19.93, "boing_hit", 0),            # sello «¡NO LO DUDES MÁS!»
    (20.88, "cartoon_dazzle_birds", -2),# golpe de zoom en «¡más!»
    (23.83, "magic_sparkle_whoosh", -2),# logo detrás de la cabeza
    (24.52, "short_bass_hit", -2),      # paso al cierre
    (24.69, "achievement_win_drums", -3),# cierre
]

n = int(TOTAL * SR)
voz = load("03_escenas/reel/assets/audio/voz_v002.wav")[:n] * db(VOZ_DB); voz = np.pad(voz, (0, n - len(voz)))
mus = load(M / "musica_mi_gente.mp3")[:n] * db(MUS_DB); mus = np.pad(mus, (0, n - len(mus)))
# envolvente de la música: −4 dB mientras habla, sube 4 dB en el cierre, fundidos de entrada y salida
t = np.arange(n) / SR
env = np.where(t < FIN, db(-4), 1.0)
for m in MEMES:
    env = np.where((t >= m['inicio']) & (t < m['inicio'] + m['duracion']), db(-12), env)  # deja oír el meme
k = int(0.3 * SR); env = np.convolve(env, np.ones(k) / k, mode="same")
env *= np.clip(t / 0.4, 0, 1) * np.clip((TOTAL - t) / 1.2, 0, 1)
mus *= env

sfx = np.zeros(n); cache = {}; log = []
for tt, f, adj in EV:
    if f not in cache:
        x = load(M / f"{f}.mp3"); cache[f] = x * db(SFX_LUFS - kmax(x))
    x = cache[f] * db(adj); i = int(tt * SR); x = x[:n - i]
    sfx[i:i + len(x)] += x; log.append({"t": tt, "archivo": f"mixkit/{f}.mp3", "ajuste_db": adj})
sfx *= db(SFX_BUS_DB)
# audio de los memes del usuario, a la misma sonoridad que la voz
vz = voz[int(0.5 * SR):int(FIN * SR)]
for m in MEMES:
    mm = load(A / f"{m['clip']}.wav"); mm = mm * db(kmax(vz) - kmax(mm) - 1.0)
    k2 = int(0.02 * SR); mm[:k2] *= np.linspace(0, 1, k2); mm[-k2:] *= np.linspace(1, 0, k2)
    i = int(m['inicio'] * SR); mm = mm[:n - i]; voz[i:i + len(mm)] += mm

mix = (voz + mus + sfx) * db(2.0)  # nivel final parejo con los demás reels (≈ −15 LUFS)
pk = np.max(np.abs(mix)); lim = db(-1.5)
if pk > lim:  # limitador suave por tramos
    g = np.minimum(1, lim / np.maximum(np.abs(mix), 1e-9));     k = int(0.005 * SR); g = -np.convolve(-g, np.ones(k) / k, mode="same"); mix *= np.minimum(g, 1)
mix = np.clip(mix, -0.98, 0.98)
OUT.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", "-c:a", "pcm_s16le", str(OUT)],
               input=mix.astype(np.float32).tobytes(), check=True)
json.dump(log, open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(EV), "efectos")
