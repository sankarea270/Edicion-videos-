"""Mezcla del vídeo 4 v003 (pedido: «mejoras de audio, agrega música de fondo acorde»).
- Voz limpia y ecualizada (limpiar_v003.py + voz_v003.py) al frente: −13,5 LUFS.
- Música: «Deep Urban», Eugenio Mininni (Mixkit, Stock Music Free License, mixkit.co, id 623): house elegante a 125 ppm. Entra suave en el problema y el bombo arranca
  justo en 13,0 s, al abrirse la puerta de Habita. 15 LU por debajo de la voz mientras habla; sube en el cierre.
- Efectos: biblioteca «SFX 1» y los del usuario (../video-001_material-v1/02_recursos/audio), alineados por su pico con cada animación de construir_v003.py.
Uso (desde video-004_material-v4): python3 02_recursos/audio/mezcla_v003.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../video-001_material-v1/02_recursos/audio")
FIN = sum(e["duracion"] for e in json.load(open("edl.json"))["segmentos"]); TOTAL = FIN + 6.0; OUT = "03_escenas/reel/assets/audio/mezcla_v003.wav"
MUS_INI = 15.515 - 13.0      # golpe donde entra el ritmo → 13,0 s del vídeo
VOZ_LUFS, MUS_BAJO, MUS_CIERRE, SFX_LUFS = -13.5, -15.0, -7.0, -21.5
def ff(args, inp=None): return subprocess.run(["ffmpeg", "-hide_banner", *args], input=inp, capture_output=True)
def load(p): return np.frombuffer(ff(["-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32).reshape(-1, 2).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], x.astype(np.float32).tobytes()).stderr.decode())[-1])
def db(x): return 10 ** (x / 20)
def kmax(x):
    y = lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x, axis=0), axis=0)
    w, h = int(.1 * SR), int(.025 * SR); y = np.pad(y, ((0, max(0, w - len(y))), (0, 0)))
    return -.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)
# (tiempo, archivo, ajuste en dB)
EV = [(.1, "infographic_swoosh", 0), (.62, "tittle_2", 0), (1.62, "garna_pop_02", 0), (1.8, "garna_pop_05", -1), (1.98, "garna_pop_08", -1), (2.2, "garna_pop_03", -1), (2.42, "tittle_1", 0), (3.12, "subbass_4_dark", 0), (3.42, "woosh_5", -1),
  (4.1, "quickwhoosh_1", 0), (5.1, "tittle_3", 0), (5.8, "swoosh_transition_1", 0), (6.05, "infographic_slide", 0), (7.55, "tittle_4", -1), (7.95, "paula_air_swhish", 1), (9.06, "wooshboom_1", -1), (10.4, "infographic_plops", 0),
  (10.92, "swoosh_transition_3", 0), (11.5, "infographic_swish", 0), (12.14, "bant_beep_4", -4), (12.74, "infographic_woosh", 0), (13.02, "wooshboom_3", 2), (13.62, "bant_infographic_3", 0), (13.82, "bant_infographic_6", 0),
  (14.36, "infographic_pop", 0), (14.95, "infographic_shine", 0), (16.5, "woosh_7", -1), (16.78, "idea_pop_ding_1", -2), (17.6, "infographic_bubbles", 0), (18.05, "u:typewriter_3", -4), (19.44, "u:mouse_click_3", 1), (19.74, "swoosh_transition_4", 0),
  (20.42, "garna_pop_06", 0), (20.78, "woosh_8", -1), (21.0, "garna_pop_07", 0), (21.72, "woosh_9", -1), (22.0, "garna_pop_10", 0), (22.72, "infographic_swooshes", -1), (23.28, "bant_infographic_7", 0), (23.7, "bant_clicks_1", 0), (24.62, "garna_pop_01", 0),
  (24.84, "bant_clicks_2", 0), (25.08, "bant_clicks_3", 0), (25.45, "bant_clicks_5", 0), (26.36, "woosh_1", 1), (27.98, "garna_pop_02", 0), (28.18, "garna_pop_05", -1), (28.36, "garna_pop_08", -1), (28.56, "garna_pop_03", -1), (28.76, "garna_pop_09", -1), (29.4, "wooshboom_4", -1),
  (30.4, "negativist_camtrans_3", -1), (30.95, "infographic_access", -1), (32.26, "woosh_2", 0), (33.5, "tittle_2", 0), (34.02, "swoosh_transition_5", 0), (34.25, "garna_pop_06", 1), (35.02, "infographic_hitech", -2), (35.56, "tittle_3", -1), (36.1, "woosh_3", -1),
  (37.05, "infographic_slide", 0), (37.2, "bant_infographic_11", 0), (38.26, "idea_pop_ding_2", -1), (39.24, "woosh_4", 0), (40.2, "infographic_woosh", 0), (40.5, "infographic_digital_pops", -2), (41.95, "paula_air_swhish", 1), (42.5, "garna_pop_07", 0), (43.42, "infographic_accept", -1),
  (44.12, "infographic_bubbles", 0), (44.46, "u:typewriter_3", -5), (45.1, "u:mouse_click_1", 1), (46.2, "infographic_shine", 1), (46.68, "tittle_4", 0), (47.26, "swoosh_transition_1", 0), (47.72, "wooshboom_8", 2), (48.2, "flash_light_5", -2)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1)
    pk = 0 if "typewriter" in f else int(np.argmax(env)); x = x[:min(len(x), pk + int((.9 if "typewriter" in f else 1.1) * SR))]
    ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini   # sin subidas largas que pisen la frase anterior
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel/assets/audio/voz_v003.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
mus = load(A / "musica/mixkit_deep-urban_623.mp3")[int(MUS_INI * SR):][:n]; mus = mus * db(VOZ_LUFS - lufs(mus[:int(FIN * SR)]))
tt = np.arange(n) / SR; g = np.interp(tt, [0, 12.6, 13.0, FIN - .3, FIN + .1, TOTAL], [MUS_BAJO + 2.5, MUS_BAJO + 2.5, MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])      # el tramo sin bombo suena más flojo: +2,5 dB
mus *= (db(g) * np.clip(tt / .25, 0, 1) * np.clip((TOTAL - tt) / 1.6, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]), "cierre", lufs(mix[i:]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
for a, b in [(e["inicio"], e["inicio"] + e["duracion"]) for e in json.load(open("edl.json"))["segmentos"]]: q = slice(int(a * SR), int(b * SR)); print("%.1f–%.1f" % (a, b), "voz", lufs(voz[q]), "música", lufs(mus[q]), "efectos", lufs(sfx[q]))
