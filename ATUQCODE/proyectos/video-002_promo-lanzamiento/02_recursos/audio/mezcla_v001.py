"""Mezcla de AtuqCode vídeo 2 v001. Música Mixkit 470 «Golden Storm» (Diego Nava, licencia libre de Mixkit), 127 ppm: compases 1–15 y salto al 22 para que
los dos golpes de la pista caigan en «Somos Atuq Code» (13,23 s) y en el paso de la cámara al móvil (32,13 s). Voz −13,5 LUFS; música 14,5 LU por debajo mientras
se habla y más presente en los tramos sin voz. Efectos del banco del usuario, alineados por su pico con cada animación.
Uso (desde la carpeta del proyecto): python 02_recursos/audio/mezcla_v001.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../../../proyectos/video-001_material-v1/02_recursos/audio")
J = json.load(open("01_transcripcion/palabras.json")); W = J["palabras"]; B = J["pulso"]; TOTAL = J["total"]; OUT = "03_escenas/reel/assets/audio/mezcla_v001.wav"
VOZ_LUFS, MUS_BAJO, MUS_LIBRE, SFX_LUFS = -13.5, -14.5, -8.0, -22.0
def ff(args, inp=None): return subprocess.run(["ffmpeg", "-hide_banner", *args], input=inp, capture_output=True)
def load(p, f=[]): return np.frombuffer(ff(["-v", "error", "-i", str(p), *f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32).reshape(-1, 2).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], x.astype(np.float32).tobytes()).stderr.decode())[-1])
def db(x): return 10 ** (x / 20)
def kmax(x):
    y = lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x, axis=0), axis=0)
    w, h = int(.1 * SR), int(.025 * SR); y = np.pad(y, ((0, max(0, w - len(y))), (0, 0)))
    return -.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)
def q(k): return W[k]["i"]
def P(k): return k * B
EV = [(.10, "infographic_swoosh", 0), (.30, "garna_pop_02", -2), (.46, "garna_pop_05", -3), (1.14, "woosh_9", 0), (q(2), "garna_pop_08", 0), (q(6), "subbass_2_hybrid", 0), (q(7) - .12, "woosh_4", -1), (q(8), "infographic_swish", 0),
  (5.56, "swoosh_transition_3", 0), (q(12), "garna_pop_01", 0), (7.34, "woosh_5", 0), (q(18), "bant_clicks_1", 0), (q(20), "bant_clicks_2", 0), (q(22), "bant_clicks_3", 0), (q(24), "bant_clicks_5", 0), (11.2, "swoosh_transition_1", 0),
  (q(28) + .05, "infographic_slide", 0), (P(26), "u:mouse_click_1", 0), (P(28) - .03, "u:Riser_1", -1), (P(28), "wooshboom_3", 1), (q(30) + .04, "infographic_shine", -1), (P(32), "woosh_2", 0), (P(36) - .08, "woosh_7", 0), (P(36) + .3, "u:typewriter_3", -3), (P(41), "u:mouse_click_2", 1), (P(42), "swoosh_transition_4", 0),
  (q(37), "garna_pop_03", -1), (21.95, "woosh_3", 0), (q(42), "garna_pop_06", -1), (P(50), "swoosh_transition_5", 0), (P(52), "garna_pop_09", 0), (P(55) - .25, "quickwhoosh_1", -1), (P(55), "garna_pop_10", 0), (P(58) - .25, "infographic_woosh", -1), (P(58), "garna_pop_07", 0), (P(59), "bant_clicks_6", 0),
  (P(60), "flash_light_1", 0), (P(65), "infographic_access", -1), (P(66), "idea_pop_ding_1", -2), (P(68) - .03, "glitchy_riser_2", -2), (P(68), "wooshboom_5", 1), (P(69), "infographic_pop", -1), (P(69.5), "garna_pop_02", -2), (P(70.5), "garna_pop_05", -2), (P(71), "garna_pop_08", -2), (P(72), "garna_pop_01", -2), (P(72.5), "garna_pop_03", -2), (P(74) + .2, "woosh_1", -2),
  (q(64) - .02, "subbass_4_dark", 0), (P(78), "woosh_8", 0), (q(68), "infographic_bubbles", -4), (P(82), "wooshboom_8", 1), (q(69), "infographic_hitech", -3), (P(88) + .2, "idea_pop_ding_2", -2)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1); ty = "typewriter" in f
    pk = 0 if ty else int(np.argmax(env)); x = x[:min(len(x), pk + int((1.75 if ty else 1.1) * SR))]; ini = max(0, pk - int((1.7 if "iser" in f else .4) * SR)); x = x[ini:].copy(); pk -= ini
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int((.5 if "iser" in f else .08) * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
# voz: cuerpo, presencia suave y compresión ligera (igual que en el vídeo 1)
voz = load("01_transcripcion/voz.wav", ["-af", "highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.1:g=2,equalizer=f=9500:t=h:w=4000:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1"])[:n]
voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
m = load(A / "musica_mixkit_470_golden-storm.mp3"); L = 4 * B; x0 = .228; k = int(.012 * SR); i1 = int((x0 + L) * SR); i2 = int((x0 + 22 * L) * SR); j = int(15 * L * SR)
a1, a2 = m[i1:i1 + j + k].copy(), m[i2 - k:i2 - k + n].copy(); r = np.linspace(0, 1, 2 * k)[:, None]; mus = np.zeros((n + SR * 60, 2), np.float32); a1[-2 * k:] *= 1 - r; a2[:2 * k] *= r; mus[:len(a1)] += a1; mus[j - k:j - k + len(a2)] += a2; mus = mus[:n]
mus *= db(VOZ_LUFS - lufs(mus[int(13.3 * SR):int(28 * SR)])); tt = np.arange(n) / SR
# sube sola en los huecos largos sin voz y baja antes de que vuelva
pts = [(0, MUS_LIBRE)]
for h0, h1 in zip([0] + [w["f"] for w in W], [w["i"] for w in W] + [TOTAL]):
    if h1 - h0 > 1.0: pts += [(h0 + .05, MUS_BAJO), (h0 + .4, MUS_LIBRE), (h1 - .3, MUS_LIBRE), (h1 - .03, MUS_BAJO)] if h0 else [(h1 - .3, MUS_LIBRE), (h1 - .03, MUS_BAJO)]
if W[-1]["f"] + .4 < TOTAL: pts = pts[:-2] + [(TOTAL, MUS_LIBRE)]
g = np.interp(tt, *zip(*pts)); g += np.interp(tt, [0, 13.1, 13.2, TOTAL], [4, 4, 0, 0]); g += np.interp(tt, [28.3, 28.4, 32.05, 32.13], [0, 3, 3, 0])   # los tramos filtrados de la pista son más flojos
mus *= (db(g) * np.clip(tt / .05, 0, 1) * np.clip((TOTAL - tt) / 1.1, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); hab = np.abs(voz).max(1) > .01; hab = np.convolve(hab, np.ones(9600), "same") > 0
print("voz", lufs(voz), "| música bajo la voz", lufs(mus[hab]), "| música libre", lufs(mus[~hab]), "| efectos", lufs(sfx), "| mezcla", lufs(mix)); mix *= db(-14.0 - lufs(mix))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
f = load(OUT); print("final", lufs(f), "LUFS, pico", round(20 * np.log10(np.abs(f).max()), 2), "dBFS", [(round(a, 1), round(c, 1)) for a, c in pts][:40])
fs = [f for _, f, _ in EV]; print(len(EV), "efectos; repetidos:", sorted({f for f in fs if fs.count(f) > 1}) or "ninguno", "total", TOTAL)
