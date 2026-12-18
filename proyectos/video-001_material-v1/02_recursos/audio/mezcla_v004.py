"""Mezcla de audio del vídeo 1 (material V1), v004 (pedido del usuario, 18-12-2026):
- El vídeo termina en 0:29 tras «potenciales compradores» (edl_v005.json): la voz se apaga ahí y entra la tarjeta final.
- Música nueva «Motivating Mornings» (Mixkit, id 33, licencia gratuita de Mixkit) desde el segundo 10 de la pista (parte con ritmo),
  bajo la voz (−6 dB, −4 dB extra mientras habla, −3 dB en el cierre) en lugar de la del usuario.
- Efectos más exactos (cada uno en el fotograma de su animación de construir_v005.py, alineado por su pico) y más altos (+3,5 dB).
v002: + música del usuario (AUD-20261216-WA0014.mp3) y efectos igualados.
Cambios respecto a v001 (pedido del usuario: «los efectos deben tener un volumen sincronizado, no unos más que otros»):
- Cada efecto se iguala por SONORIDAD PERCIBIDA, no por pico: se mide su sonoridad momentánea máxima (ponderación K de la
  norma EBU R128, ventana de 100 ms) y se lleva al mismo objetivo (SFX_LUFS). Se quitan las ganancias distintas por familia.
- 0:33–0:34: se quita el riser con glitch + «WooshAndBoom 5» + «Infographic Swooshes» (sonido tosco); queda un golpe limpio «Tittle 3».
- Cierre con la imagen del usuario: solo golpe grave y destello.
- Música del usuario con la envolvente del vídeo 2 (−7 dB bajo la voz, −4 dB extra mientras habla, −3 dB en el cierre).
Historial v001. Mismo método que los vídeos 2 y 3:

- Voz (03_escenas/reel/assets/audio/voz.wav, generada con voz.py) como elemento principal.
- Sin música por ahora: el usuario la enviará después (MUSICA = None). Cuando llegue, se pone su archivo en MUSICA y se usa
  la misma envolvente del vídeo 2 (−7 dB bajo la voz, −4 dB extra mientras habla, −3 dB en el cierre, fundidos).
- Efectos de la carpeta Drive «SFX 1» del usuario (drive_sfx/) y de los que envió por la app (usuario/):
  un archivo distinto por evento (la máquina de escribir se usa en tramos distintos del archivo para las líneas que se escriben).
- Cada efecto se alinea por su PICO con el fotograma en que arranca su animación (tiempos de 03_escenas/reel/construir_v001.py + EDL);
  los de escritura (ONSET) arrancan con la primera letra.
- Nivel de efectos igual que la versión aprobada del vídeo 3 («40 de 60»).
Uso (desde video-001_material-v1): python3 02_recursos/audio/mezcla_v002.py
"""
import subprocess, pathlib, json, os, collections
from scipy.signal import lfilter
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v004.wav")
E = json.load(open("edl_v005.json"))["segmentos"]
FIN_VOZ = E[-1]["inicio"] + E[-1]["duracion"]
CIERRE = 3.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}  # inicio de cada escena en el montaje
S[7] = FIN_VOZ
MUSICA = A / "musica" / "mixkit_33_motivating-mornings.mp3"  # Mixkit 33 (−9.9 LUFS la pista completa; ~−9 en la parte con ritmo)
MUS_INI = 10.0


def load(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


# Ponderación K (EBU R128 / ITU-R BS.1770) a 48 kHz y sonoridad momentánea máxima (ventanas de 100 ms cada 25 ms, adecuadas para efectos cortos)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
SFX_LUFS = -13.8  # objetivo común de cada efecto antes del bus (mismo nivel total que v001: «40 de 60»)


def kmax(x):
    y = lfilter(KB2, KA2, lfilter(KB1, KA1, x, axis=0), axis=0)
    w, h = int(0.1 * SR), int(0.025 * SR)  # 100 ms: los clics cortos no quedan sobredimensionados
    if len(y) < w:
        y = np.pad(y, ((0, w - len(y)), (0, 0)))
    ms = [(y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)]
    return -0.691 + 10 * np.log10(max(ms) + 1e-12)


G = collections.defaultdict(float)  # v002: todas las familias al mismo nivel (0 dB)
ONSET = {"type"}
TAIL = {"type": 2.4, "hit": 3.0, "riser_ini": 1.5}

# (escena, tiempo local de la escena, familia, archivo[@inicio-fin del tramo]) — tiempos de construir_v001.py
EVL = [
    # S1 · gancho (referencia 7: letras con glitch digital) — sin cambios de imagen
    (1, 0.10, "riser_ini", "usuario:Riser_1"), (1, 0.27, "impact", "subbass_2_hybrid"), (1, 0.27, "type", "digital_text_2"),
    (1, 0.55, "click", "usuario:mouse_click_1"), (1, 1.38, "pop", "garna_pop_02"), (1, 1.98, "click", "bant_clicks_2"),
    (1, 2.74, "pop", "infographic_pop"), (1, 3.33, "type", "digital_text_3"), (1, 4.55, "whoosh", "woosh_9"),
    (1, 4.59, "click", "usuario:mouse_click_2"), (1, 5.04, "impact", "wooshboom_4"), (1, 5.42, "pop", "garna_pop_08"),
    (1, 5.98, "sweep", "paula_air_cut"),
    # S2 · 01 fotos (tarjeta con la casa en 0.85)
    (2, 0.0, "hit", "subbass_7_space"), (2, 0.13, "glitch", "dusty_glitch_2"), (2, 0.25, "error", "ui_error_01"),
    (2, 0.5, "tech", "infographic_hitech"), (2, 0.85, "swoosh", "infographic_swish"), (2, 1.65, "pop", "garna_pop_10"),
    (2, 2.95, "type", "infographic_digital_text"),
    # 02 precio
    (2, 4.45, "sweep", "swoosh_transition_3"), (2, 4.70, "glitch", "dusty_glitch_3"), (2, 4.82, "error", "ui_error_02"),
    (2, 5.10, "click", "bant_clicks_3"), (2, 5.33, "swoosh", "infographic_woosh"), (2, 5.74, "pop", "garna_pop_06"),
    (2, 7.07, "pop", "infographic_plops"), (2, 7.86, "click", "bant_infographic_6"), (2, 8.3, "whoosh", "woosh_5"),
    (2, 8.54, "pop", "garna_pop_03"),
    # 03 estrategia (tomas de marketing: entra 9.39, la segunda se desliza en 11.7)
    (2, 9.15, "sweep", "swoosh_transition_5"), (2, 9.39, "glitch", "dusty_glitch_1"), (2, 9.39, "shutter", "usuario:shutter_12"),
    (2, 9.50, "error", "ui_error_04"), (2, 10.36, "pop", "garna_pop_09"), (2, 11.47, "pop", "garna_pop_07"),
    (2, 11.7, "whoosh", "quickwhoosh_1"), (2, 12.13, "click", "bant_clicks_5"), (2, 12.55, "swoosh", "infographic_slide"),
    (2, 13.12, "click", "bant_clicks_6"), (2, 13.55, "swoosh", "swoosh_transition_4"), (2, 13.8, "whoosh", "woosh_2"),
    # S3 · Habita.pe: logo revelado por barrido de luz (0.2–0.62) y anillo (0.62)
    (3, 0.0, "whoosh", "negativist_camtrans_3"), (3, 0.0, "shutter", "usuario:shutter_6"), (3, 0.12, "pop", "garna_pop_05"),
    (3, 0.4, "whoosh", "woosh_7"), (3, 0.62, "accent", "infographic_shine"), (3, 0.62, "impact", "subbass_5_slow"),
    (3, 1.25, "sweep", "paula_air_swhish"),
    (3, 1.39, "click", "usuario:mouse_click_3"), (3, 2.29, "impact", "subbass_4_dark"), (3, 2.29, "type", "digital_text_4"),
    (3, 2.84, "pop", "garna_pop_01"), (3, 3.0, "click", "usuario:bant_clicks_4"),
    # métricas (3.82–7.58): entra la escena, filas, cifras girando, flechas de subida
    (3, 3.82, "whoosh", "swoosh_transition_1"), (3, 3.87, "click", "usuario:mouse_click_5"), (3, 4.54, "impact", "tittle_4"),
    (3, 4.60, "pop", "bant_infographic_3"), (3, 4.85, "pop", "bant_infographic_7"), (3, 5.10, "pop", "bant_infographic_11"),
    (3, 4.75, "type", "infographic_digital_pops"), (3, 5.07, "pop", "infographic_bubbles"), (3, 6.0, "sweep", "infographic_swoosh"),
    (3, 6.28, "click", "bant_beep_1"), (3, 6.90, "msg", "idea_pop_ding_1"), (3, 7.06, "impact", "tittle_3"),
    (3, 7.5, "whoosh", "woosh_3"),
    # «para llegar a potenciales compradores»
    (3, 7.63, "click", "bant_beep_4"), (3, 8.40, "whoosh", "woosh_4"), (3, 8.49, "pop", "infographic_pops"),
    (3, 9.27, "pop", "infographic_access"),
    # S7 · tarjeta final
    (7, 0.0, "hit", "subbass_6_dark2"), (7, 0.0, "whoosh", "wooshboom_8"), (7, 0.1, "light", "flash_light_5"),
]
EV = [(round(S[sc] + t, 4), k, f) for sc, t, k, f in EVL]

SFX_BUS_DB = -0.8  # v004: +3,5 dB a pedido del usuario («no tan bajos»); antes −4.3  # v003: −2 dB a pedido del usuario.  # v002: compensa la igualación para mantener el nivel total de v001 («40 de 60»)
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
cache = {}
for t, kind, fid in EV:
    g = G[kind]
    if (fid, kind) not in cache:
        name, _, rng = fid.partition("@")
        p = (A / "usuario" / f"{name[8:]}.wav" if name.startswith("usuario:") else A / "drive_sfx" / f"{name}.wav")
        x = load(p)
        if rng:
            a, b = map(float, rng.split("-"))
            x = x[int(a * SR):int(b * SR)].copy()
        env = np.abs(x).max(axis=1)
        pk = int(np.argmax(env))
        x = x / (env.max() + 1e-9)
        end = min(len(x), pk + int(TAIL.get(kind, 1.2) * SR)) if kind not in ONSET else min(len(x), int(TAIL["type"] * SR))
        x = x[:end].copy()
        f = min(int(0.25 * SR), end - (0 if kind in ONSET else pk))
        x[end - f:] *= np.linspace(1, 0, f)[:, None]
        x[:int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))[:, None]
        x = x * db(SFX_LUFS - kmax(x))  # misma sonoridad percibida para todos los efectos
        cache[(fid, kind)] = (x, pk)
    x, peak = cache[(fid, kind)]
    start = int(t * SR) - (0 if kind in ONSET else peak)
    a, b = max(0, start), min(n, start + len(x))
    if b > a:
        sfx[a:b] += x[a - start:b - start] * db(g)

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]
# v004: la voz termina en «compradores» (después venía «Además…» de T4, que ya no está)
f0, f1 = int(30.05 * SR), int(30.25 * SR)
voz[f0:f1] *= np.linspace(1, 0, f1 - f0)[:, None]; voz[f1:] = 0

if MUSICA is None:
    mus = np.zeros((n, 2), np.float32)
else:
    mus = load(MUSICA)[int(MUS_INI * SR):][:n] * db(-12.3 + 9.0)  # cama a ≈ −12.3 LUFS antes de la envolvente
    mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN_VOZ, db(-6), db(-3)).astype(np.float32)
base *= np.clip(tt / 0.6, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
ve = np.abs(voz).max(axis=1)
k = int(0.12 * SR)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-4), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]

b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
if os.environ.get("STEMS"):
    for nm, st in (("voz", voz), ("mus", mus), ("sfx", sfx)):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f"/tmp/claude-0/s/456514653857/scratchpad/stem_{nm}.wav"],
                       input=st.astype(np.float32).tobytes(), check=True)
mix = voz + mus + sfx
mix[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [f for _, _, f in EV]
dup = sorted({f for f in used if used.count(f) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v004.json", "w"), indent=1, ensure_ascii=False)
