"""Mezcla del vídeo 2, v006. Pedido: «bajar el volumen de los efectos y la música y subir la voz». Mismos niveles que el vídeo 1 aprobado:
voz −13,5 LUFS; música del usuario (la misma de antes) 15 LU por debajo mientras habla; efectos del usuario alineados por su pico
con cada animación de construir_v006.py. Uso (desde video-002_material-v2): python3 02_recursos/audio/mezcla_v006.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../video-001_material-v1/02_recursos/audio")
E = json.load(open("edl_v006.json")); FIN = E["fin_voz"]; TOTAL = FIN + 4.0
OUT = "03_escenas/reel_v006/assets/audio/mezcla_v006.wav"
MUS_INI = 0.0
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
EV = [(.4, "infographic_swoosh", 0), (.86, "garna_pop_02", 0), (2.52, "infographic_pop", 0), (2.94, "woosh_9", 0), (3.12, "garna_pop_01", -2), (3.32, "garna_pop_05", -2), (3.52, "garna_pop_08", -1), (4.2, "woosh_2", 1),
  (4.62, "infographic_shine", 1), (6.1, "tittle_2", 0), (7.05, "swoosh_transition_3", 0), (7.36, "infographic_pops", 0), (7.78, "infographic_plops", 0), (8.9, "infographic_digital_pops", -3), (9.4, "infographic_access", 0), (9.86, "garna_pop_06", 0), (10.36, "woosh_7", 0),
  (10.74, "infographic_slide", 0), (11.46, "tittle_3", 0), (12.84, "infographic_swish", 0), (13.6, "garna_pop_10", 0), (14.12, "quickwhoosh_1", 0), (14.82, "infographic_hitech", -2), (15.46, "subbass_4_dark", 0), (16.16, "swoosh_transition_5", 1),
  (16.42, "tittle_4", 0), (17.12, "u:mouse_click_1", 0), (17.44, "u:mouse_click_2", 0), (17.8, "u:mouse_click_3", 0), (18.42, "woosh_5", -1), (18.98, "bant_clicks_1", 0), (19.25, "bant_clicks_2", 0), (19.52, "bant_clicks_3", 0),
  (19.96, "infographic_woosh", 0), (20.04, "idea_pop_ding_1", -2), (20.54, "idea_pop_ding_2", -1), (21.44, "subbass_2_hybrid", 0), (21.96, "garna_pop_07", 0), (22.5, "garna_pop_03", 0),
  (23.18, "swoosh_transition_1", 1), (25.46, "tittle_1", 0), (25.92, "woosh_3", 0), (26.72, "subbass_5_slow", 0), (27.06, "u:shutter_6", 1), (27.74, "u:shutter_12", 1), (28.42, "infographic_swooshes", -2),
  (29.24, "woosh_1", 0), (29.8, "infographic_accept", -2), (30.6, "swoosh_transition_4", 1), (31.0, "bant_clicks_5", 0), (31.62, "woosh_4", 0), (32.05, "bant_clicks_6", 0), (32.95, "paula_air_swhish", 0), (33.44, "garna_pop_09", 0), (34.0, "woosh_8", 0),
  (34.98, "wooshboom_3", 0), (36.24, "infographic_bubbles", 0), (37.4, "bant_infographic_3", 0), (37.86, "bant_clicks_7", 0), (38.55, "u:mouse_click_5", 0), (38.9, "bant_infographic_6", 0), (39.42, "wooshboom_1", 0), (40.42, "bant_infographic_7", 0),
  (41.02, "wooshboom_8", 1), (41.3, "flash_light_5", -2)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1)
    pk = 0 if "typewriter" in f else int(np.argmax(env)); x = x[:min(len(x), pk + int((.9 if "typewriter" in f else 1.1) * SR))]
    ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini   # sin subidas largas que pisen la frase anterior
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel_v006/assets/audio/voz.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
mus = load(A / "musica_fondo_AUD-20261215-WA0044.mp3")[int(MUS_INI * SR):][:n]; mus = mus * db(VOZ_LUFS - lufs(mus))
tt = np.arange(n) / SR; g = np.interp(tt, [0, FIN - .3, FIN + .1, TOTAL], [MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])
mus *= (db(g) * np.clip(tt / .15, 0, 1) * np.clip((TOTAL - tt) / 1.6, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
fs = [f for _, f, _ in EV]; print(len(EV), "efectos; repetidos:", sorted({f for f in fs if fs.count(f) > 1}) or "ninguno")
