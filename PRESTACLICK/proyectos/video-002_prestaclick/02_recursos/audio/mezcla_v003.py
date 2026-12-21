"""Mezcla de audio del vídeo 2 de Prestaclick, v003 = v001 con la música que pasó el usuario («cámbiala»): «The Mountain – Beach Vibes» (usuario_the_mountain-beach-vibes-649206.mp3), desde 16,70 s (entrada del ritmo completo, 117 BPM; antes la intro es casi silenciosa). Mismo método y niveles que el vídeo 1 aprobado, v006).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal, +1,5 dB.
- Música (pedida por el usuario: «música acorde»): «Tech House Vibes», Mixkit id 130 (licencia gratuita de Mixkit),
  02_recursos/audio/musica/mixkit_130.mp3, desde 15,77 s (entrada del ritmo, 123 BPM: el golpe cae en el primer fotograma),
  cama bajo la voz (−7 dB, −4 dB extra mientras habla, sube en el cierre), fundidos.
- Efectos distintos a los del vídeo 1 (pedido del usuario): de la misma biblioteca «SFX 1» se usan sobre todo los que el
  vídeo 1 no usó (marcados *), cada uno en el fotograma de su animación (construir_v001.py) y a la misma sonoridad (ponderación K).
Uso (desde video-002_prestaclick): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json, collections
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
SFXD = pathlib.Path("../video-001_prestaclick/02_recursos/audio/sfx")  # biblioteca «SFX 1» (la misma del vídeo 1)
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v003.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[len(E) + 1] = FIN_VOZ
MUSICA = A / "musica/usuario_the_mountain-beach-vibes-649206.mp3"
MUS_INI = 16.70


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

# (escena, tiempo local, familia, archivo) — tiempos de 03_escenas/reel/construir_v001.py; * = no usado en el vídeo 1
EVL = [
    # S1 · Cusco, ¿necesitas dinero rápido? … estos artículos
    (1, 0.0, "impact", "subbass_5_slow"), (1, 0.12, "pop", "bant_infographic_11"), (1, 0.8, "whoosh", "woosh_9"),          # * * *
    (1, 0.88, "swoosh", "infographic_swoosh"), (1, 1.25, "impact", "wooshboom_3"), (1, 1.70, "click", "bant_clicks_1"),   # * * *
    (1, 2.16, "whoosh", "woosh_8"), (1, 3.02, "type", "digital_text_1"),                                                  # * *
    (1, 3.42, "pop", "bant_clicks_4"), (1, 3.52, "pop", "bant_clicks_6"), (1, 3.62, "pop", "bant_clicks_7"), (1, 3.72, "pop", "infographic_bubbles"),  # * * *
    # S2 · como garantía … préstamo con Prestaclick (teléfono)
    (2, 0.0, "whoosh", "negativist_camtrans_3"), (2, 0.67, "impact", "tittle_1"), (2, 1.52, "impact", "wooshboom_5"),     # *   *
    (2, 1.62, "click", "shutter_12"), (2, 1.66, "pop", "infographic_plops"), (2, 2.0, "swoosh", "paula_air_swhish"),      # *
    (2, 2.76, "impact", "wooshboom_8"), (2, 3.46, "riser", "glitchy_riser_1"), (2, 3.5, "light", "flash_light_3"),        # * * *
    # S3 · hasta S/ 2,000 (contador) · sin vender
    (3, 0.0, "whoosh", "quickwhoosh_1"), (3, 1.0, "type", "infographic_digital_text"), (3, 1.80, "accent", "flash_light_5"),  #   * *
    (3, 2.1, "swoosh", "infographic_woosh"), (3, 2.77, "impact", "tittle_2"), (3, 3.05, "glitch", "dusty_glitch_3"),      #     *
    (3, 3.3, "pop", "infographic_pop"),
    # S4 · voz en off: escena azul con la lista (pagar una cuota, imprevisto, dinero extra)
    (4, 0.0, "riser", "glitchy_riser_2"), (4, 0.02, "light", "flash_light_4"), (4, 0.13, "type", "typewriter_3"),         # * * *
    (4, 0.8, "swoosh", "infographic_slide"), (4, 1.9, "swoosh", "swoosh_transition_3"), (4, 3.05, "whoosh", "woosh_3"),
    (4, 4.05, "impact", "subbass_7_space"), (4, 4.57, "swoosh", "infographic_shine"), (4, 4.97, "click", "mouse_click_3"),
    (4, 5.02, "accent", "idea_pop_ding_1"),
    # S5 · rápido, seguro, profesional (botones 3D) · te damos en un click
    (5, 0.0, "whoosh", "dusty_glitch_2"), (5, 0.12, "pop", "garna_pop_05"), (5, 0.72, "pop", "garna_pop_07"),             # *
    (5, 1.2, "pop", "garna_pop_09"), (5, 1.95, "whoosh", "woosh_4"), (5, 2.73, "impact", "wooshboom_1"),
    (5, 3.38, "impact", "tittle_3"), (5, 3.68, "accent", "infographic_accept"), (5, 3.83, "click", "mouse_click_5"),
    (5, 3.88, "accent", "bant_beep_4"),
    # S6 · cierre
    (6, 0.0, "hit", "subbass_6_dark2"), (6, 0.1, "light", "flash_light_2"),
]
EV = [(round(S[sc] + t, 4), k, f) for sc, t, k, f in EVL]

SFX_BUS_DB = -7.2  # v006: −1,5 dB más
_OLD_SFX = -5.71  # v005: −15 % (×0,85 = −1,41 dB) a pedido del usuario; antes −4.3  # nivel de los efectos aprobado en Habita (vídeo 1 v004)
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, fid in EV:
    x = load(SFXD / f"{fid}.wav")
    env = np.abs(x).max(axis=1)
    pk = 0 if kind in ONSET else int(np.argmax(env))
    x = x / (env.max() + 1e-9)
    end = min(len(x), pk + int(TAIL.get(kind, 1.2) * SR))
    x = x[:end].copy()
    f = min(int(0.25 * SR), end - pk)
    if f > 0:
        x[end - f:] *= np.linspace(1, 0, f)[:, None]
    x[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
    x = x * db(SFX_LUFS - kmax(x))
    start = int(t * SR) - pk
    a, b = max(0, start), min(n, start + len(x))
    if b > a:
        sfx[a:b] += x[a - start:b - start] * db(G[kind])

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]
voz *= db(1.5)  # como el vídeo 1 v006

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
duck = np.where(ve > 0.02, db(-4), 1.0).astype(np.float32)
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
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v003.json", "w"), indent=1, ensure_ascii=False)
