"""v007 (28-12-2026), sobre la v005 aprobada: «bajar el volumen de los efectos de sonido y música y subir el volumen de la voz» y 2 s más de cierre.
Mismos sonidos y mismos tiempos; solo cambian los niveles: voz a −12,5 LUFS (antes −15,2) y pareja entre tomas, música a 16 LU por debajo (antes 8) y efectos a 13 LU por debajo (antes 7).
Uso (desde video-002_material-v2): python3 02_recursos/audio/mezcla_v007.py

v003 (18-12-2026): efectos −2 dB, música −2 dB, voz +2 dB; sonidos del chat (mensaje del cliente y respuesta de Habita).
Mezcla de audio del vídeo 2 (material V2), v001. Mismo método que el vídeo 3 (mezcla_v012 de video-003):

- Voz (03_escenas/reel/assets/audio/voz.wav, generada con voz.py) como elemento principal.
- Música de fondo enviada por el usuario (musica_fondo_AUD-20261215-WA0044.mp3), igualada en sonoridad a la del vídeo 3,
  −7 dB bajo la voz con atenuación automática de −4 dB mientras habla, −3 dB en el cierre y fundidos.
- Efectos de la carpeta Drive «SFX 1» del usuario (drive_sfx/) y de los que envió por la app (usuario/):
  un archivo distinto por evento (la máquina de escribir se usa en tramos distintos del archivo para las líneas que se escriben).
- Cada efecto se alinea por su PICO con el fotograma en que arranca su animación (tiempos de construir_v001.py + EDL);
  los de escritura (ONSET) arrancan con la primera letra.
- Nivel de efectos igual que la versión aprobada del vídeo 3 («40 de 60»).
Uso (desde video-002_material-v2): python3 02_recursos/audio/mezcla_v001.py
"""
import subprocess, pathlib, json, re
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v007.wav")
E = json.load(open("edl.json"))["segmentos"]
FIN_VOZ = E[-1]["inicio"] + E[-1]["duracion"]
CIERRE = 5.5
TOTAL = FIN_VOZ + CIERRE
S = {s["seg"]: s["inicio"] for s in E}  # inicio de cada escena en el montaje
S[8] = FIN_VOZ


def load(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


def lufs(x):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


VOZ_LUFS, MUS_LUFS, MUS_CIERRE_LUFS, SFX_LUFS = -12.5, -28.5, -20.5, -25.5


G = {"whoosh": -3, "sweep": -4, "swoosh": -3, "accent": -4, "impact": -4, "pop": 4, "click": 6, "shutter": 7,
     "light": -3, "msg": 4, "tech": -5, "hit": -3, "riser": -5, "riser_ini": -3, "type": -2}
ONSET = {"type"}
TAIL = {"type": 2.4, "hit": 3.0, "riser_ini": 1.5}

# (escena, tiempo local de la escena, familia, archivo[@inicio-fin del tramo]) — tiempos de construir_v001.py
EVL = [
    # S1 · gancho
    (1, 0.39, "riser_ini", "usuario:Riser_1"), (1, 0.39, "impact", "subbass_2_hybrid"), (1, 0.79, "pop", "garna_pop_02"),
    (1, 2.13, "click", "usuario:mouse_click_1"), (1, 2.50, "whoosh", "woosh_9"), (1, 2.52, "pop", "infographic_pop"),
    (1, 3.02, "click", "bant_clicks_2"), (1, 3.45, "swoosh", "infographic_swish"), (1, 3.51, "pop", "garna_pop_08"),
    # S2 · papel (referencia 2)
    (2, 0.0, "whoosh", "woosh_2"), (2, 0.22, "type", "usuario:typewriter_3@0.15-2.35"), (2, 0.31, "accent", "infographic_shine"),
    (2, 2.75, "type", "digital_text_1"), (2, 3.16, "pop", "garna_pop_10"), (2, 3.56, "pop", "infographic_pops"),
    (2, 4.66, "impact", "tittle_2"), (2, 5.61, "pop", "garna_pop_06"),
    # S3 · herramientas
    (3, 0.0, "whoosh", "swoosh_transition_3"), (3, 0.0, "shutter", "usuario:shutter_6"), (3, 0.13, "pop", "garna_pop_03"),
    (3, 1.06, "click", "usuario:mouse_click_2"), (3, 2.43, "sweep", "infographic_slide"), (3, 3.21, "pop", "infographic_plops"),
    (3, 3.60, "click", "usuario:mouse_click_3"), (3, 4.40, "impact", "subbass_4_dark"), (3, 4.95, "tech", "infographic_hitech"),
    (3, 5.05, "pop", "infographic_digital_pops"),
    # S4 · CRM, procesos, chatbots (papel → negro)
    (4, 0.0, "sweep", "paula_air_cut"), (4, 0.13, "type", "usuario:typewriter_3@1.10-2.70"), (4, 0.23, "impact", "tittle_4"),
    (4, 0.55, "swoosh", "swoosh_transition_5"), (4, 2.26, "pop", "bant_clicks_3"), (4, 2.40, "click", "bant_clicks_7"),
    (4, 3.12, "pop", "infographic_accept"), (4, 3.67, "impact", "subbass_5_slow"), (4, 3.81, "msg", "idea_pop_ding_1"),
    (4, 4.2, "pop", "infographic_bubbles"), (4, 4.51, "click", "bant_clicks_1"), (4, 4.9, "msg", "infographic_swooshes"), (4, 5.28, "pop", "infographic_access"),
    (4, 5.78, "pop", "garna_pop_07"),
    # S5 · marketing
    (5, 0.0, "whoosh", "woosh_7"), (5, 0.0, "shutter", "usuario:shutter_12"), (5, 0.15, "click", "usuario:mouse_click_5"),
    (5, 2.51, "pop", "garna_pop_09"), (5, 2.96, "whoosh", "infographic_woosh"), (5, 3.76, "impact", "wooshboom_4"),
    (5, 4.44, "click", "bant_clicks_5"), (5, 4.50, "light", "flash_light_1"), (5, 4.62, "light", "flash_light_3"),
    (5, 4.74, "light", "flash_light_4"), (5, 5.44, "pop", "garna_pop_01"),
    # S6 · negro: capacitación, respaldo legal, equipo, creciendo
    (6, 0.0, "impact", "subbass_6_dark2"), (6, 0.21, "accent", "tittle_1"), (6, 1.30, "accent", "tittle_3"),
    (6, 2.58, "click", "usuario:bant_clicks_4"), (6, 3.76, "click", "bant_clicks_6"), (6, 4.15, "riser", "glitchy_riser_1"),
    (6, 4.23, "pop", "garna_pop_05"),
    # S7 · únete
    (7, 0.0, "whoosh", "negativist_camtrans_3"), (7, 0.95, "impact", "wooshboom_5"), (7, 2.18, "msg", "idea_pop_ding_2"),
    (7, 3.28, "swoosh", "swoosh_transition_1"), (7, 4.19, "click", "flash_light_5"), (7, 5.35, "whoosh", "quickwhoosh_1"),
    (7, 5.37, "impact", "wooshboom_2"),
    # S8 · cierre
    (8, 0.0, "sweep", "paula_air_swhish"), (8, 0.15, "hit", "subbass_7_space"),  # v002: cierre con la imagen del usuario
]
EV = [(round(S[sc] + t, 4), k, f) for sc, t, k, f in EVL]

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
        cache[(fid, kind)] = (x, pk)
    x, peak = cache[(fid, kind)]
    start = int(t * SR) - (0 if kind in ONSET else peak)
    a, b = max(0, start), min(n, start + len(x))
    if b > a:
        sfx[a:b] += x[a - start:b - start] * db(g)

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]
voz *= 10 ** (2.0 / 20)  # nivel de la v003, el que usa la atenuación automática de la música

# Música del usuario: −7.4 LUFS; −4.9 dB para igualarla a la cama del vídeo 3 (−12.3 LUFS antes de la envolvente)
mus = load(A / "musica_fondo_AUD-20261215-WA0044.mp3")[:n] * db(-4.9 - 2.0)  # v003: música −2 dB
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
tt = np.arange(n) / SR
base = np.where(tt < FIN_VOZ, db(-7), db(-3)).astype(np.float32)
base *= np.clip(tt / 0.6, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
ve = np.abs(voz).max(axis=1)
k = int(0.12 * SR)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-4), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]
i = int(FIN_VOZ * SR)
g = np.interp(tt, [0, FIN_VOZ - 0.05, FIN_VOZ + 0.25, TOTAL], [MUS_LUFS - lufs(mus[:i])] * 2 + [MUS_CIERRE_LUFS - lufs(mus[i:])] * 2)
mus *= db(g).astype(np.float32)[:, None]
# picos de la voz suavizados antes de subirla (compresión ligera): así el limitador final casi no trabaja y no distorsiona
voz = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "acompressor=threshold=0.14:ratio=2.6:attack=3:release=110:knee=5",
                                    "-f", "f32le", "-"], input=voz.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)[:n].copy()
voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
# voz pareja: cada toma al mismo nivel (los tramos en off venían hasta 2 dB más bajos), con cambio suave de 40 ms en cada corte
cor = [s_["inicio"] for s_ in E]; niv = [VOZ_LUFS - lufs(voz[int(s_["inicio"] * SR):int((s_["inicio"] + s_["duracion"]) * SR)]) for s_ in E]
voz *= db(np.interp(tt, [x for c in cor[1:] for x in (c - 0.02, c + 0.02)], [x for a_, b_ in zip(niv, niv[1:]) for x in (a_, b_)])).astype(np.float32)[:, None]

b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0)))
sfx *= db(SFX_LUFS - lufs(sfx[:i]))
mix = voz + mus + sfx
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "cierre", lufs(mus[i:]), "efectos", lufs(sfx[:i]), "pico de la suma", round(20 * np.log10(np.abs(mix).max()), 1))
mix[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                "-af", "aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000",
                "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
used = [f for _, _, f in EV]
dup = sorted({f for f in used if used.count(f) > 1})
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos; repetidos:", dup or "ninguno")
json.dump([{"t": t, "tipo": kk, "archivo": f} for t, kk, f in EV], open(A / "efectos_v007.json", "w"), indent=1, ensure_ascii=False)
