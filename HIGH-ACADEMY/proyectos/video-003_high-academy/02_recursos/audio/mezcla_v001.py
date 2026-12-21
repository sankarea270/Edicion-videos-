"""Mezcla del vídeo 3 de High Academy (v001). Método del vídeo 2 (mezcla_v016.py, aprobado), con material nuevo:
- Voz: voz_v001.wav (paso alto 80 Hz, ruido leve, −16 LUFS), +3 dB.
- Música del usuario («Summer Fever», Twisterium) desde el PRIMER fotograma (tema desde 0 s: la batería entra a 0,16 s).
  Cama a la sonoridad media de la voz −12 dB mientras habla; +6 dB en el cierre; en silencio durante el meme (solo su voz).
  Para que el final real del tema (golpes a 65,4–66,6 s) caiga dentro del cierre de 8 s, en el corte al cierre (FIN_VOZ) el tema
  salta 22 compases hacia delante (88 pulsos de 0,51064 s = 44,936 s: mismo pulso y mismo compás) con un fundido cruzado de 30 ms
  tapado por la caída de sub-grave del cierre. Fundido final de 0,6 s.
- Meme «¡La curiosidad me está matando!»: solo su voz (m02_MEMEcuriosidad_voz.wav, música quitada con separar_voz.py),
  igualada a la voz del profe −1 dB.
- Efectos sintetizados del vídeo 3 (sfx_v001, afinados a la música) en los instantes que escribe construir_v001.py
  (momentos_v001.json): golpes en las palabras grandes y medallas, punch en los golpes de zoom, marimba en etiquetas y marcos,
  campana en las baldosas, muelle en el meme, barridos en las transiciones, arpegio con el logo, subida/caída hacia el cierre.
  Cada efecto normalizado a −16 de sonoridad máxima (K) y el bus de efectos a −6 dB.
- Mezcla +2 dB y limitador a −1,5 dBFS.
Uso (desde video-003_high-academy): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, json, pathlib
import numpy as np
from scipy.signal import lfilter

SR = 48000
A = pathlib.Path("02_recursos/audio")
FX = A / "sfx_v001"
MUSICA = A / "musica_usuario/twisterium-summer-fever-644053.mp3"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v001.wav")
EDL = json.load(open("edl.json"))
MOM = json.load(open("03_escenas/reel/momentos_v001.json"))
FIN = EDL["fin_voz"]; TOTAL = MOM["total"]
MEMES = [s for s in EDL["segmentos"] if s["toma"].startswith("MEME")]
SFX_LUFS, VOZ_DB, SFX_BUS_DB, MUS_BAJO_VOZ = -16.0, 3.0, -6.0, -12.0
PULSO = 0.51064; SALTO = 88 * PULSO      # 22 compases

def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
db = lambda x: 10 ** (x / 20)
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def kw(x): return lfilter(B2, A2, lfilter(B1, A1, x))
def kmax(x):
    y = kw(x); w, h = int(.1 * SR), int(.025 * SR)
    return -0.691 + 10 * np.log10(max(max(np.mean(y[i:i + w] ** 2) for i in range(0, max(1, len(y) - w), h)), 1e-12))
def kmed(x):
    y = kw(x); w = int(.4 * SR); p = np.array([np.mean(y[i:i + w] ** 2) for i in range(0, len(y) - w, w // 2)])
    p = p[p > np.max(p) * 1e-3]; return -0.691 + 10 * np.log10(np.mean(p))

n = int(round(TOTAL * SR)); t = np.arange(n) / SR
voz = np.zeros(n); v = load("03_escenas/reel/assets/audio/voz_v001.wav"); voz[:len(v)] = v[:n]
voz *= db(VOZ_DB)
vz = voz[:int(FIN * SR)]

# ---- música: del tema 0 s hasta FIN; desde FIN, el tema 22 compases más adelante (fundido cruzado de 30 ms)
tema = load(MUSICA)
iF = int(FIN * SR); xf = int(0.03 * SR)
a = tema[:iF + xf]
b = tema[iF + int(round(SALTO * SR)) - 0:][:n - iF]
mus = np.zeros(n); mus[:iF + xf] = a[:n]
r = np.linspace(1, 0, xf)
mus[iF:iF + xf] = a[iF:iF + xf] * r + b[:xf] * (1 - r)
mus[iF + xf:iF + len(b)] = b[xf:]
mus *= db(kmed(vz) + MUS_BAJO_VOZ - kmed(mus[:iF]))
env = np.where(t < FIN, 1.0, db(6.0))
for m in MEMES:
    env = np.where((t >= m["inicio"] - 0.06) & (t < m["inicio"] + m["duracion"] + 0.04), 0.0, env)
k = int(0.12 * SR); env = np.convolve(np.pad(env, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]
env *= np.clip(t / 0.01, 0, 1) * np.clip((TOTAL - t) / 0.6, 0, 1)
mus *= env

# ---- efectos
sfx = np.zeros(n); cache = {}; log = []
for e in MOM["efectos"]:
    f, tt, adj = e["efecto"], e["t"], e["ajuste_db"]
    if f not in cache:
        x = load(FX / f"{f}.wav"); cache[f] = x * db(SFX_LUFS - kmax(x))
    x = cache[f] * db(adj); i = int(tt * SR); x = x[:n - i]
    sfx[i:i + len(x)] += x; log.append({"t": tt, "archivo": f"sfx_v001/{f}.wav", "ajuste_db": adj})
sfx *= db(SFX_BUS_DB)

# ---- voz del meme
for m in MEMES:
    mm = load(A / f"{m['clip']}_voz.wav"); mm = mm * db(kmax(vz) - kmax(mm) - 1.0)
    k2 = int(0.015 * SR); mm[:k2] *= np.linspace(0, 1, k2); mm[-k2:] *= np.linspace(1, 0, k2)
    i = int(m["inicio"] * SR); mm = mm[:n - i]; voz[i:i + len(mm)] += mm

mix = (voz + mus + sfx) * db(2.0)
lim = db(-1.5)
if np.max(np.abs(mix)) > lim:
    from scipy.ndimage import minimum_filter1d   # limitador: mínimo en 10 ms (anticipa el pico) y suavizado de 5 ms
    g = np.minimum(1, lim / np.maximum(np.abs(mix), 1e-9)); k = int(0.005 * SR)
    g = minimum_filter1d(g, 2 * k); g = np.convolve(np.pad(g, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]; mix *= np.minimum(g, 1)
mix = np.clip(mix, -0.98, 0.98)
OUT.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", "-c:a", "pcm_s16le", str(OUT)],
               input=mix.astype(np.float32).tobytes(), check=True)
json.dump({"efectos": log, "musica": str(MUSICA), "musica_desde_s": 0.0, "salto_en_cierre_s": round(SALTO, 3), "fin_voz": FIN},
          open(A / "efectos_v001.json", "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(log), "efectos", TOTAL, "pico", round(20 * np.log10(np.max(np.abs(mix))), 2), "dBFS")
