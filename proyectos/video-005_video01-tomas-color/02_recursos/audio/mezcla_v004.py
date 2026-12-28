"""Mezcla de la v004: igual que la v001 (voz, efectos y niveles idénticos), con 2 s más de música en el cierre. Pedido original: «bajar el volumen de los efectos de sonido y la música de fondo y subir la voz».
- Voz (montar.py) al frente: −13,5 LUFS. Música del usuario («Funky», Nastelbom) 15 LU por debajo mientras habla; sube en el cierre.
- Efectos: biblioteca «SFX 1» y los del usuario (../video-001_material-v1/02_recursos/audio), alineados por su pico con cada animación
  de construir_v001.py, unos 6 dB más bajos que en la v010 del montaje anterior.
Uso (desde video-005_video01-tomas-color): python3 02_recursos/audio/mezcla_v004.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../video-001_material-v1/02_recursos/audio")
E = json.load(open("edl.json")); FIN = E["fin_voz"]; ANTES = FIN + 4.0; TOTAL = FIN + 6.0
OUT = "03_escenas/reel/assets/audio/mezcla_v004.wav"
MUS_INI = 17.80  # golpe donde entra el ritmo completo
VOZ_LUFS, MUS_BAJO, MUS_CIERRE, SFX_LUFS = -13.5, -15.0, -7.0, -21.0
def ff(args, inp=None): return subprocess.run(["ffmpeg", "-hide_banner", *args], input=inp, capture_output=True)
def load(p): return np.frombuffer(ff(["-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32).reshape(-1, 2).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], x.astype(np.float32).tobytes()).stderr.decode())[-1])
def db(x): return 10 ** (x / 20)
def kmax(x):
    y = lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x, axis=0), axis=0)
    w, h = int(.1 * SR), int(.025 * SR); y = np.pad(y, ((0, max(0, w - len(y))), (0, 0)))
    return -.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)
# (tiempo, archivo, ajuste en dB)
EV = [(.12, "infographic_swoosh", 0), (1.5, "tittle_2", 0), (1.68, "garna_pop_02", 0), (1.85, "garna_pop_05", 0), (2.02, "garna_pop_08", 0), (2.68, "subbass_4_dark", 0), (2.98, "woosh_5", -1),
  (4.12, "quickwhoosh_1", 0), (5.72, "tittle_3", 0), (6.02, "subbass_2_hybrid", 0),
  (6.68, "tittle_1", 0), (7.5, "swoosh_transition_1", 1), (8.2, "u:shutter_6", 1), (8.76, "u:shutter_12", 1), (9.8, "infographic_shine", 1), (10.42, "infographic_swish", 0), (10.78, "infographic_slide", 0),
  (11.22, "tittle_2", 0), (12.0, "swoosh_transition_3", 1), (12.5, "infographic_pop", 0), (13.5, "infographic_swooshes", -2), (13.95, "infographic_plops", 0), (15.0, "paula_air_swhish", 0),
  (16.02, "tittle_3", 0), (16.76, "swoosh_transition_4", 1), (17.95, "woosh_7", 0), (18.36, "tittle_4", 0), (19.24, "woosh_8", 0), (19.8, "subbass_5_slow", 0),
  (20.36, "woosh_2", 1), (21.2, "garna_pop_06", 0), (21.5, "infographic_accept", -2), (22.0, "infographic_woosh", 0), (22.5, "u:mouse_click_3", 0),
  (24.1, "swoosh_transition_5", 0), (24.9, "infographic_digital_pops", -3), (25.45, "infographic_access", 0),
  (26.5, "bant_infographic_3", 0), (26.68, "bant_infographic_6", 0), (26.84, "bant_infographic_7", 0), (27.92, "woosh_3", 0), (29.32, "tittle_1", 0),
  (30.3, "woosh_9", 0), (31.4, "infographic_hitech", -2), (32.24, "idea_pop_ding_1", -2), (33.05, "woosh_1", 0), (33.68, "garna_pop_10", 0), (34.4, "bant_clicks_1", 0), (35.28, "bant_clicks_2", 0), (36.1, "bant_clicks_3", 0), (36.56, "idea_pop_ding_2", -1),
  (36.95, "woosh_4", 0), (39.4, "subbass_7_space", 0), (41.25, "infographic_slide", -2), (41.7, "garna_pop_01", 0), (42.72, "u:mouse_click_1", 0), (43.48, "garna_pop_03", 0), (45.0, "u:mouse_click_2", 0), (45.62, "garna_pop_07", 0), (47.3, "u:mouse_click_5", 0),
  (47.7, "wooshboom_3", 0), (50.4, "wooshboom_1", 0), (50.62, "bant_beep_1", -4), (50.98, "infographic_bubbles", 0), (51.2, "u:typewriter_3", -4), (52.32, "bant_beep_4", -3), (53.16, "tittle_4", 0),
  (54.24, "wooshboom_8", 1), (54.5, "flash_light_5", -2)]
# los tiempos de arriba son de la transcripción; la voz quedó recolocada por toma
def real(t): return t + (0 if t < 20.4 else .042 if t < 30.26 else .109 if t < 36.9 else .175 if t < 47.66 else .209)
EV = [(t if t > 53.6 else real(t), f, g) for t, f, g in EV]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1)
    pk = 0 if "typewriter" in f else int(np.argmax(env)); x = x[:min(len(x), pk + int((.9 if "typewriter" in f else 1.1) * SR))]
    ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini   # sin subidas largas que pisen la frase anterior
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel/assets/audio/voz.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
mus = load(A / "musica/usuario_nastelbom-funky-412552.mp3")[int(MUS_INI * SR):][:n]; mus = mus * db(VOZ_LUFS - lufs(mus[:int(ANTES * SR)]))   # mismo nivel que en la v001
tt = np.arange(n) / SR; g = np.interp(tt, [0, FIN - .3, FIN + .1, TOTAL], [MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])
mus *= (db(g) * np.clip(tt / .15, 0, 1) * np.clip((TOTAL - tt) / 1.6, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
fs = [f for _, f, _ in EV]; print(len(EV), "efectos; repetidos:", sorted({f for f in fs if fs.count(f) > 1}) or "ninguno")
