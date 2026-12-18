"""Mezcla del vídeo 2 de High Academy (v004): = v003 con el meme 1 cambiado por «¿Te lo juras? ¡Te lo juro!» (2,411 s, un pulso más
  largo que el anterior): la voz desde T2 y los efectos desde 8 s se corren 0,511 s (edl_v004.json). Antes (v003): mismos efectos que v002 sin los tres que acompañaban animaciones del estilo v002
  (vuelta del plano, caja «Miguel Monroy», «no únicos»). Voz + música «Games Worldbeat» + efectos percusivos acordes con la música.
- v002: cada efecto cae en el pulso de la música (ritmo.py, ~117 BPM; la música arranca en el desfase que alinea los cortes)
  y los efectos con nota se afinan a sol mixolidio, la tonalidad del tema. Tambores de mano y tribales para el aire worldbeat/andino.
- Cada efecto se normaliza a la misma sonoridad percibida (K-weighting BS.1770, máximo en ventanas de 100 ms): ninguno suena más que otro.
- Música bajo la voz, más baja durante los memes (se oye su audio, igualado a la voz), sube en el cierre; fundidos.
- Voz +3 dB como en el vídeo 1 v005. Limitador final suave.
- Uso (desde video-002_high-academy): python3 02_recursos/audio/mezcla_v004.py"""
import subprocess, json, pathlib
import numpy as np
from scipy.signal import lfilter

SR = 48000
A = pathlib.Path("02_recursos/audio")
M = A / "mixkit"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v004.wav")
EDL = json.load(open("edl_v004.json"))
FIN = EDL["fin_voz"]
TOTAL = round(FIN + 6.0, 3)   # cierre de 6 s
MEMES = [s for s in EDL["segmentos"] if s["toma"].startswith("MEME")]
SFX_LUFS = -16.0      # sonoridad común de cada efecto (máximo a corto plazo)
VOZ_DB = 3.0         # mismo nivel de voz que el vídeo 1 v005 (aprobado)
SFX_BUS_DB = -6.0     # bus de efectos por debajo de la voz
MUS_DB = -11.0        # cama de música respecto a su original

def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)

db = lambda x: 10 ** (x / 20)
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]

def afinar(x, f):
    import librosa
    y = x[:int(1.5 * SR)].astype(np.float32)
    f0, v, _ = librosa.pyin(y, fmin=80, fmax=2000, sr=SR, frame_length=4096)
    if v.sum() < 8:
        return x
    m = librosa.hz_to_midi(np.nanmedian(f0[v])); pc = int(round(m)) % 12
    paso = 0 if pc in ESCALA else min((d for d in (-1, 1) if (pc + d) % 12 in ESCALA), key=abs)
    corr = (round(m) - m) + paso   # también corrige la desafinación fina
    AFIN.append({"archivo": f, "nota": librosa.midi_to_note(round(m)), "semitonos": round(float(corr), 2)})
    return librosa.effects.pitch_shift(x.astype(np.float32), sr=SR, n_steps=float(corr)).astype(np.float64) if abs(corr) > 0.05 else x

AFIN = []

def kmax(x):
    y = lfilter(B2, A2, lfilter(B1, A1, x)); w, h = int(.1 * SR), int(.025 * SR)
    p = [np.mean(y[i:i + w] ** 2) for i in range(0, max(1, len(y) - w), h)]
    return -0.691 + 10 * np.log10(max(max(p), 1e-12))

# (tiempo de montaje en s, archivo, ajuste fino dB[, duración máxima s]) — cada tiempo pasa por snap(): cae en el pulso de la música
import sys; sys.path.insert(0, str(A)); from ritmo import snap, datos, ESCALA
FIJO = {"short_transition_sweep", "fast_small_sweep", "bubble_pop", "dry_pop", "revealing_bonus"}  # transiciones (terminan en el corte) y palabras de la voz: sin mover
DESP = EDL["desplazamiento_v004"]
mover = lambda t: round(t + DESP["segundos"], 3) if t >= 8.0 else t
EV = [(t if f in FIJO else snap(t), f, adj, *mx) for t, f, adj, *mx in [(mover(t), f, adj, *mx) for t, f, adj, *mx in [
    (0.00, "short_transition_sweep", -4),   # arranque
    (1.19, "hand_tribal_drum", 0),          # CAPO cae de golpe (pulso)
    (1.51, "tribal_dry_drum", -2),          # DE ← → CAPOS (pulso)
    (2.27, "dry_pop", -3),                  # libro en «historia» (snap visual = 2.249)
    (3.19, "drum_bass_hit", -3),            # golpe de zoom en «ven y únete» (pulso)
    (5.23, "toy_drums_bell", -4),           # estrella en «exclusiva» (pulso)
    (6.18, "fast_small_sweep", -1),         # barrido al meme «¿Te lo juras?» (corte 6.38)
    (8.08, "short_transition_sweep", -3),   # vuelve T2 (corte 8.28)
    (9.99, "tribal_ritual_drums", -5, 1.6), # AMAUTA sube (tambores) (pulso)
    (11.93, "hand_tribal_drum", -2),        # acercamiento en «¡Ven!» (pulso)
    (14.18, "correct_answer_reward", -5),   # check en «ingreso» (pulso)
    (14.72, "message_pop", -2),             # escudo de la UNSAAC (pulso)
    (14.91, "fast_small_sweep", -1),        # entra el meme «Ubícate en primer lugar» (corte 15.11)
    (18.61, "short_transition_sweep", -3),  # vuelve T3 (corte 18.81)
    (18.86, "drum_bass_hit", -3),           # logo gira detrás de la cabeza (pulso)
    (21.71, "bad_joke_drums", -1),          # «¡sí exclusivos!» (ba-dum-tss) con acercamiento (pulso)
    (22.81, "short_transition_sweep", -2),  # paso al cierre (corte 23.01)
    (23.03, "revealing_bonus", -2),         # cierre
]]]

n = int(TOTAL * SR)
voz = load("03_escenas/reel/assets/audio/voz_v001.wav")
i0 = int(7.0 * SR); voz = np.concatenate([voz[:i0], np.zeros(int(round(DESP["segundos"] * SR))), voz[i0:]])  # hueco del meme, sin voz
voz = voz[:n] * db(VOZ_DB); voz = np.pad(voz, (0, n - len(voz)))
mus = load(M / "musica_games_worldbeat.mp3")[int(datos()["offset"] * SR):][:n] * db(MUS_DB); mus = np.pad(mus, (0, n - len(mus)))
# envolvente de la música: −4 dB mientras habla, sube 4 dB en el cierre, fundidos de entrada y salida
t = np.arange(n) / SR
env = np.where(t < FIN, db(-4), 1.0)
for m in MEMES:
    env = np.where((t >= m['inicio']) & (t < m['inicio'] + m['duracion']), db(-12), env)  # deja oír el meme
k = int(0.3 * SR); env = np.convolve(env, np.ones(k) / k, mode="same")
env *= np.clip(t / 0.4, 0, 1) * np.clip((TOTAL - t) / 1.2, 0, 1)
mus *= env

sfx = np.zeros(n); cache = {}; log = []
for tt, f, adj, *mx in EV:
    if f not in cache:
        x = load(M / f"{f}.mp3"); x = afinar(x, f); cache[f] = x * db(SFX_LUFS - kmax(x))
    x = cache[f] * db(adj)
    if mx:  # recorte con fundido de salida de 0,3 s
        x = x[:int(mx[0] * SR)].copy(); k3 = int(0.3 * SR); x[-k3:] *= np.linspace(1, 0, k3)
    i = int(tt * SR); x = x[:n - i]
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
json.dump({"efectos": log, "afinacion": AFIN, "musica_desde_s": datos()["offset"]}, open(A / "efectos_v004.json", "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(EV), "efectos")
