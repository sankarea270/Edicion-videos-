"""Mezcla del vídeo 6 v001.
- Voz limpia e igualada toma a toma (limpiar_v001.py + voz_v001.py) al frente: −13,5 LUFS. Las tomas en off suenan al mismo nivel que las de cámara.
- Música: «Close Up», Michael Ramir C. (Mixkit, Stock Music Free License, mixkit.co, id 1167): corporativa moderna a 105 ppm. El ritmo principal entra en 4,00 s, justo cuando se rasga el periódico,
  y vuelve en 24,57 s con «inteligencia artificial» (empalme en línea de compás); el remate final cae sobre el cierre. 15 LU por debajo de la voz mientras habla.
- Efectos: papel, rotulador, rasgado, portón y firma reales (Mixkit, 02_recursos/audio/sfx) y la biblioteca «SFX 1» + los del usuario (../video-001_material-v1/02_recursos/audio), alineados por su pico con cada animación.
Uso (desde video-006_material-v6): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../video-001_material-v1/02_recursos/audio")
J = json.load(open("edl.json")); FIN = 38.87; TOTAL = 1346 / 30; OUT = "03_escenas/reel/assets/audio/mezcla_v001.wav"
DES1, DES2, EMP = 14.386, 48.671, 24.571      # segundo de la canción = segundo del vídeo + DES; empalme en compás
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
# 'm:' = Mixkit (archivo, desde, duración); 'u:' = usuario
EV = [(.1, "paula_air_swhish", -2), (.74, "m:1097:.25:1.25", 1), (1.14, "m:2998:0:.4", 0), (1.42, "m:2998:0:.4", -2), (2.12, "m:1530:0:.6", -2), (3.24, "tittle_1", -3), (3.92, "infographic_woosh", 0), (4.03, "m:2384:0:.3", 3), (4.12, "m:2996:0:1", 3), (4.03, "wooshboom_2", 1),
  (4.64, "m:1105:0:.8", -1), (5.34, "infographic_swish", 0), (5.5, "infographic_shine", -4), (6.0, "idea_pop_ding_3", -4), (6.74, "infographic_slide", -2), (7.18, "garna_pop_06", -2), (8.02, "flash_light_2", -1), (8.6, "swoosh_transition_4", 3),
  (9.2, "infographic_swoosh", -1), (9.5, "bant_clicks_3", -2), (9.86, "bant_beep_1", -5), (10.03, "u:shutter_12", 2), (11.14, "infographic_swooshes", 0), (11.66, "tittle_3", -3), (12.26, "swoosh_transition_5", 2), (12.62, "wooshboom_5", 0), (13.04, "paula_air_cut", -2), (14.26, "woosh_9", -1), (14.84, "infographic_hitech", -2), (15.0, "garna_pop_08", -1),
  (16.3, "infographic_woosh", -1), (16.42, "garna_pop_02", -1), (16.6, "garna_pop_05", -1), (16.78, "garna_pop_09", -1), (17.08, "tittle_4", -3), (17.86, "woosh_5", 0), (18.42, "subbass_4_dark", 0), (18.58, "wooshboom_3", 1), (19.12, "m:1523:0:1.2", 3), (19.3, "m:1908:.9:1.2", -2),
  (19.66, "tittle_2", -3), (20.06, "infographic_swooshes", -2), (20.52, "paula_air_cut", -1), (20.94, "infographic_swish", -1), (21.4, "woosh_7", -2), (22.08, "infographic_slide", -1), (22.5, "bant_clicks_6", -1), (22.6, "bant_clicks_7", -1), (22.7, "idea_pop_ding_1", -4), (22.95, "woosh_2", 0), (23.16, "garna_pop_01", 0), (23.24, "garna_pop_03", -1), (23.32, "garna_pop_07", -1), (23.68, "swoosh_transition_3", 3),
  (24.56, "wooshboom_1", 0), (24.64, "infographic_shine", -2), (25.06, "infographic_bubbles", -2), (25.3, "u:typewriter_3:0:.5", -5), (25.9, "infographic_pops", -1), (26.94, "infographic_accept", -2), (27.42, "swoosh_transition_1", 2),
  (28.3, "tittle_1", -3), (28.98, "u:mouse_click_2", 2), (29.42, "infographic_woosh", 1), (30.1, "tittle_3", -3), (30.48, "woosh_3", 0), (31.26, "wooshboom_4", -2), (31.5, "infographic_swoosh", 0), (31.7, "garna_pop_10", -1), (32.26, "m:1530:0:.6", 0), (32.4, "m:2368:0:1.0", 1), (33.16, "quickwhoosh_1", 2),
  (34.02, "tittle_4", -3), (34.58, "infographic_slide", -1), (35.18, "woosh_8", -1), (35.74, "infographic_swish", -2), (36.12, "subbass_6_dark2", 0), (36.96, "idea_pop_ding_2", -4), (37.8, "garna_pop_06", 1), (37.88, "u:typewriter_3:0:.55", -5), (38.86, "negativist_camtrans_3", 2), (39.2, "infographic_shine", -1)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    f, *q_ = f.split(":", 1) if f[:2] in ("m:", "u:") else (f,); nom, *rec = q_[0].split(":") if q_ else (f,)
    x = load(A / f"sfx/mixkit_{nom}.wav" if f == "m" else D / "usuario" / f"{nom}.wav" if f == "u" else D / "drive_sfx" / f"{nom}.wav"); x = x[int(float(rec[0]) * SR):][:int(float(rec[1]) * SR)].copy() if rec else x
    env = np.abs(x).max(axis=1); tec = "typewriter" in nom; pk = 0 if tec or nom == "2368" else int(np.argmax(env)); x = x[:min(len(x), pk + int(1.1 * SR))]; ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini   # sin subidas largas que pisen la frase anterior
    q = min(int(.25 * SR), max(1, len(x) - pk)); q = int(.05 * SR) if tec else q; x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel/assets/audio/voz_v001.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
M = load(A / "musica/mixkit_close-up_1167.mp3"); k = int(EMP * SR); f = int(.012 * SR); r = np.linspace(0, 1, 2 * f)[:, None]; mus = np.zeros((n, 2), np.float32); i1, i2 = int(DES1 * SR), int(DES2 * SR)
mus[:k + f] = M[i1:i1 + k + f]; w = M[i2 + k - f:i2 + n]; w = np.pad(w, ((0, n - k + f - len(w)), (0, 0))); w[:2 * f] = w[:2 * f] * np.sqrt(r) + mus[k - f:k + f] * np.sqrt(1 - r); mus[k - f:] = w; mus = mus * db(VOZ_LUFS - lufs(mus[:int(FIN * SR)]))
tt = np.arange(n) / SR; g = np.interp(tt, [0, 3.7, 3.86, 4.0, 4.12, 4.7, 5.1, 18.8, 18.92, 19.06, 19.4, FIN - .35, FIN + .3, TOTAL], [MUS_BAJO + 1, MUS_BAJO + 1, MUS_BAJO + 4, MUS_BAJO + 6, MUS_BAJO + 5, MUS_BAJO + 1.5, MUS_BAJO, MUS_BAJO, MUS_BAJO + 4, MUS_BAJO + 4, MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])      # respira cuando se rasga el papel y cuando se abre el portón
mus *= (db(g) * np.clip(tt / .25, 0, 1) * np.clip((TOTAL - tt) / 1.0, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]), "cierre", lufs(mix[i:]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
CO = [s["corte"] / 30 for s in J["segmentos"]] + [FIN]
for a, b in zip(CO, CO[1:]): q = slice(int(a * SR), int(b * SR)); print("%.1f–%.1f" % (a, b), "voz", lufs(voz[q]), "música", lufs(mus[q]), "efectos", lufs(sfx[q]))
