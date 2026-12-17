"""Mezcla de audio del vídeo 1 de Prestaclick, v006: sin el «swoosh» de succión de 0:07 (infographic_swooshes),
efectos −1,5 dB, música −1 dB y voz +1,5 dB (a pedido del usuario).
v005 (efectos −15 % de volumen: −1,4 dB en el bus).
v004 (T2 recortada: eventos de S2 adelantados 1.05 s).
v003 (voz de voz_v002.py: sin la voz de hombre de fondo cerca de 0:04).
v002 (igual que v001 + un pop para la 4.ª baldosa de S4).
v001 (mismo método que los vídeos de Habita aprobados).
- Voz (03_escenas/reel/assets/audio/voz.wav, de voz.py) como elemento principal.
- Música del usuario: «the_mountain-new-pop-131377.mp3» (original en PRESTACLICK/brutos/video-001/), bajo la voz
  (−7 dB de cama, −4 dB extra mientras habla, sube −3 dB en el cierre), con fundidos.
- Efectos de la carpeta Drive «SFX 1» y de los que el usuario envió (sfx/, copiados de proyectos/video-001_material-v1).
  Un archivo distinto por evento; cada efecto alineado por su pico con el fotograma de su animación (construir_v001.py)
  y llevado a la misma sonoridad percibida (ponderación K, ventana de 100 ms).
Uso (desde video-001_prestaclick): python3 02_recursos/audio/mezcla_v002.py
"""
import subprocess, pathlib, json, collections
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v006.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = round(sum(s["duracion"] for s in E), 4)
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}
S[8] = FIN_VOZ
MUSICA = pathlib.Path("../../brutos/video-001/the_mountain-new-pop-131377.mp3")
MUS_LUFS = -9.4  # medida con ebur128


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

# (escena, tiempo local, familia, archivo) — tiempos de 03_escenas/reel/construir_v001.py
EVL = [
    # S1 · gancho
    (1, 0.15, "whoosh", "paula_air_swhish"), (1, 0.62, "impact", "subbass_2_hybrid"), (1, 0.65, "pop", "garna_pop_02"),
    (1, 1.08, "swoosh", "infographic_swish"), (1, 1.58, "click", "mouse_click_1"), (1, 1.66, "pop", "garna_pop_08"),
    (1, 2.09, "whoosh", "quickwhoosh_1"), (1, 2.62, "type", "digital_text_2"), (1, 2.7, "pop", "infographic_pop"),
    (1, 3.14, "accent", "idea_pop_ding_1"), (1, 3.9, "whoosh", "woosh_1"),
    # S2 · más mercadería, productos, oportunidades… más capital
    (2, 0.0, "shutter", "shutter_6"), (2, 0.08, "impact", "tittle_1"), (2, 0.4, "pop", "garna_pop_03"),
    (2, 0.9, "swoosh", "swoosh_transition_1"), (2, 1.07, "pop", "garna_pop_05"), (2, 1.26, "pop", "garna_pop_06"),
    (2, 1.95, "pop", "garna_pop_09"), (2, 3.25, "click", "bant_clicks_2"),
    (2, 4.0, "impact", "subbass_4_dark"), (2, 4.5, "accent", "infographic_shine"), (2, 4.9, "pop", "garna_pop_10"),
    (2, 4.95, "click", "mouse_click_2"), (2, 5.01, "accent", "idea_pop_ding_2"),
    # S3 · Prestaclick, préstamos de hasta dos mil soles
    (3, 0.0, "whoosh", "woosh_2"), (3, 0.6, "accent", "infographic_accept"), (3, 1.26, "swoosh", "infographic_woosh"),
    (3, 1.98, "impact", "tittle_2"), (3, 2.5, "swoosh", "paula_air_cut"), (3, 2.98, "impact", "wooshboom_1"),
    (3, 3.1, "pop", "garna_pop_01"), (3, 3.55, "click", "mouse_click_3"), (3, 3.6, "accent", "idea_pop_ding_3"),
    # S4 · artículos electrónicos como garantía
    (4, 0.0, "whoosh", "woosh_3"), (4, 0.82, "type", "digital_text_3"), (4, 0.88, "pop", "garna_pop_07"),
    (4, 1.13, "pop", "infographic_plops"), (4, 1.38, "pop", "infographic_bubbles"), (4, 1.63, "pop", "bant_infographic_7"), (4, 2.1, "swoosh", "swoosh_transition_3"),
    (4, 2.36, "impact", "tittle_3"), (4, 2.45, "pop", "infographic_access"),
    # S5 · y lo mejor, sin vender
    (5, 0.0, "whoosh", "woosh_4"), (5, 0.14, "accent", "infographic_hitech"), (5, 0.86, "swoosh", "infographic_slide"),
    (5, 1.4, "impact", "subbass_7_space"), (5, 1.84, "glitch", "dusty_glitch_1"), (5, 1.92, "pop", "infographic_digital_pops"),
    # S6 · impulso extra a tu negocio
    (6, 0.0, "whoosh", "woosh_5"), (6, 1.12, "impact", "tittle_4"), (6, 1.25, "pop", "infographic_pops"),
    (6, 1.64, "click", "bant_clicks_3"), (6, 2.0, "swoosh", "swoosh_transition_4"), (6, 2.32, "impact", "wooshboom_2"),
    (6, 2.4, "pop", "bant_infographic_3"),
    # S7 · escríbenos · te prestamos en un click
    (7, 0.0, "whoosh", "woosh_7"), (7, 0.12, "type", "digital_text_4"), (7, 0.55, "pop", "bant_infographic_6"),
    (7, 0.88, "click", "bant_beep_1"), (7, 2.2, "swoosh", "swoosh_transition_5"), (7, 2.32, "click", "bant_clicks_5"),
    (7, 3.15, "impact", "subbass_1_heartbeat"), (7, 3.8, "accent", "flash_light_1"), (7, 4.11, "click", "mouse_click_5"),
    (7, 4.16, "accent", "bant_beep_4"),
    # S8 · cierre
    (8, 0.0, "hit", "subbass_6_dark2"), (8, 0.1, "light", "flash_light_2"),
]
EV = [(round(S[sc] + t, 4), k, f) for sc, t, k, f in EVL]

SFX_BUS_DB = -7.2  # v006: −1,5 dB más
_OLD_SFX = -5.71  # v005: −15 % (×0,85 = −1,41 dB) a pedido del usuario; antes −4.3  # nivel de los efectos aprobado en Habita (vídeo 1 v004)
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
for t, kind, fid in EV:
    x = load(A / "sfx" / f"{fid}.wav")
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
voz *= db(1.5)  # v006: voz +1,5 dB

mus = load(MUSICA)[:n] * db(-12.3 - MUS_LUFS - 3.0)  # v006: −1 dB  # cama a −14.3 LUFS antes de la envolvente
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
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v006.json", "w"), indent=1, ensure_ascii=False)
