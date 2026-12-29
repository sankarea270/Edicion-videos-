"""Mezcla del vídeo 5 v001 (pedido: «agrega música, efectos de sonido, transiciones dinámicas»).
- Voz limpia y ecualizada (limpiar_v001.py + voz_v001.py) al frente: −13,5 LUFS.
- Música: «House 02», Lily J (Mixkit, Stock Music Free License, mixkit.co, id 744): house elegante a 123 ppm. La introducción sin platillos acompaña la pregunta
  y el ritmo entra completo en 4,05 s, sobre «Habita.pe». 15 LU por debajo de la voz mientras habla; sube en el cierre. Los cortes entre tomas caen al pulso.
- Efectos: biblioteca «SFX 1» y los del usuario (../video-001_material-v1/02_recursos/audio), alineados por su pico con cada animación de construir_v001.py y cada transición de montar_v001.py.
Uso (desde video-005_material-v5): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../video-001_material-v1/02_recursos/audio")
J = json.load(open("edl.json")); FIN = 31.6; TOTAL = 38.2; OUT = "03_escenas/reel/assets/audio/mezcla_v001.wav"
MUS_INI = 8.09 - 4.05      # compás donde entra el ritmo completo → 4,05 s del vídeo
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
EV = [(.1, "infographic_swoosh", -1), (.78, "tittle_2", 0), (1.2, "garna_pop_06", 1), (2.0, "woosh_8", -2), (2.42, "infographic_digital_text", -3), (2.92, "infographic_shine", 1), (3.1, "infographic_hitech", -2),
  (3.58, "swoosh_transition_1", 3), (4.06, "wooshboom_3", 2), (4.42, "infographic_pop", 0), (4.78, "infographic_shine", -1), (5.6, "tittle_3", 0), (6.5, "infographic_slide", 0), (6.62, "garna_pop_02", 0), (7.24, "woosh_5", -1), (7.56, "tittle_4", 0), (7.8, "infographic_hitech", -3), (8.24, "wooshboom_1", 2),
  (8.86, "infographic_woosh", 1), (9.42, "tittle_1", -1), (9.48, "paula_air_cut", -2), (9.78, "idea_pop_ding_1", -2), (10.0, "garna_pop_07", 1), (10.36, "quickwhoosh_1", -2), (10.72, "garna_pop_03", -1), (10.96, "infographic_bubbles", -1), (11.58, "swoosh_transition_3", 3),
  (12.16, "tittle_2", -1), (12.62, "woosh_1", 1), (12.74, "tittle_3", 0), (13.64, "swoosh_transition_4", 2), (13.98, "infographic_access", -1), (14.6, "u:mouse_click_3", 0), (14.82, "tittle_4", -1), (15.24, "swoosh_transition_5", 3),
  (15.6, "garna_pop_06", 1), (16.24, "infographic_plops", 0), (16.64, "garna_pop_08", 0), (16.88, "tittle_1", -1), (17.72, "woosh_9", 0), (18.14, "wooshboom_4", 1), (18.66, "tittle_3", 0), (18.98, "bant_clicks_1", 1), (19.18, "swoosh_transition_1", 2),
  (20.12, "infographic_woosh", 0), (20.22, "subbass_4_dark", 1), (20.36, "garna_pop_02", -1), (20.5, "garna_pop_05", -2), (20.64, "garna_pop_08", -2), (21.4, "infographic_swooshes", 0), (21.72, "bant_clicks_2", 0), (21.92, "infographic_digital_pops", -1), (22.68, "infographic_swish", 0), (22.98, "garna_pop_10", 0), (23.54, "infographic_slide", 0), (23.96, "infographic_accept", 0),
  (24.5, "wooshboom_5", 2), (24.9, "infographic_swoosh", 1), (25.0, "garna_pop_01", -1), (25.38, "woosh_7", -1), (25.76, "infographic_swoosh", 1), (25.84, "infographic_pops", -1), (26.24, "woosh_8", -2), (26.5, "garna_pop_03", 0), (26.68, "garna_pop_05", 0), (26.86, "garna_pop_09", 0), (27.34, "tittle_2", -1), (27.68, "tittle_4", 0), (28.4, "swoosh_transition_3", 3),
  (28.84, "tittle_1", 0), (29.22, "infographic_bubbles", 0), (29.42, "u:typewriter_3", -4), (29.95, "u:mouse_click_1", 1), (30.2, "quickwhoosh_1", 1), (30.44, "garna_pop_07", 1), (30.98, "bant_clicks_5", 0), (31.24, "idea_pop_ding_2", -1), (31.64, "swoosh_transition_1", 1), (32.12, "wooshboom_8", 2), (32.6, "flash_light_5", -2)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1)
    pk = 0 if "typewriter" in f else int(np.argmax(env)); x = x[:min(len(x), pk + int((.9 if "typewriter" in f else 1.1) * SR))]
    ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini   # sin subidas largas que pisen la frase anterior
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel/assets/audio/voz_v001.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
mus = load(A / "musica/mixkit_house-02_744.mp3")[int(MUS_INI * SR):][:n]; mus = mus * db(VOZ_LUFS - lufs(mus[:int(FIN * SR)]))
tt = np.arange(n) / SR; g = np.interp(tt, [0, 3.4, 3.62, 3.96, 4.06, 4.7, 5.1, FIN - .1, FIN + .4, TOTAL], [MUS_BAJO + 1, MUS_BAJO + 1, MUS_BAJO + 5, MUS_BAJO + 6, MUS_BAJO + 5, MUS_BAJO + 1.5, MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])      # respira en el hueco entre la pregunta y la respuesta
mus *= (db(g) * np.clip(tt / .25, 0, 1) * np.clip((TOTAL - tt) / 1.6, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]), "cierre", lufs(mix[i:]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
CO = [s["corte"] / 30 for s in J["segmentos"]] + [FIN]
for a, b in zip(CO, CO[1:]): q = slice(int(a * SR), int(b * SR)); print("%.1f–%.1f" % (a, b), "voz", lufs(voz[q]), "música", lufs(mus[q]), "efectos", lufs(sfx[q]))
