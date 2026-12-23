"""Mezcla de AtuqCode v002 (Navidad). Igual que v001 (voz −13,5 LUFS, «Deep Urban» debajo, efectos suaves) con tres capas nuevas hechas aquí:
- cascabeles en corcheas desde que entra el bajo
- caja de música con el estribillo de «Jingle Bells» (J. L. Pierpont, 1857, dominio público), en La mayor y afinada con la pista
- «¡Feliz Navidad!» con la misma voz sintética del resto, en el cierre
Uso (desde video-001_promo-servicios): python3 02_recursos/audio/mezcla_v002.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter, fftconvolve
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../../../proyectos/video-001_material-v1/02_recursos/audio")
J = json.load(open("01_transcripcion/palabras.json")); C = J["cortes"]; FIN = J["fin_voz"]; TOTAL = round(C["fin"] + 5.0, 4); OUT = "03_escenas/reel_v002/assets/audio/mezcla_v002.wav"; P = J["pulso"]; G0 = C["somos"]; NAV = C["fin"] + 1.12   # G0: rejilla de pulsos de la pista; NAV: entra «¡Feliz Navidad!»
MUS_INI = 15.54 - C["somos"]   # golpe de entrada del bajo (15,54 s de la pista) en el corte a «Somos Atuq Code»
VOZ_LUFS, MUS_BAJO, MUS_CIERRE, SFX_LUFS = -13.5, -15.0, -9.0, -22.0; CASC, CAJA, INTRO, CIERRE = -32.0, -29.0, -24.0, -20.0
def ff(args, inp=None): return subprocess.run(["ffmpeg", "-hide_banner", *args], input=inp, capture_output=True)
def load(p, f=[]): return np.frombuffer(ff(["-v", "error", "-i", str(p), *f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32).reshape(-1, 2).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], x.astype(np.float32).tobytes()).stderr.decode())[-1])
def db(x): return 10 ** (x / 20)
def kmax(x):
    y = lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x, axis=0), axis=0)
    w, h = int(.1 * SR), int(.025 * SR); y = np.pad(y, ((0, max(0, w - len(y))), (0, 0)))
    return -.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)
def T(p, n=0): return [w["i"] for w in J["palabras"] if w["t"].strip("¿?.,:").lower() == p][n]
M = C["tresd"] + 42 / 30
EV = [(.16, "infographic_swoosh", 0), (T("increíble"), "garna_pop_02", 0), (T("nadie") - .3, "woosh_9", 0), (T("nadie") + .5, "paula_air_swhish", 0), (C["inv"] + .02, "subbass_2_hybrid", 0),
  (C["somos"] + .06, "wooshboom_3", 1), (T("atuq") + .06, "infographic_shine", 0), (T("software"), "garna_pop_05", 0), (C["cusco"] + .1, "swoosh_transition_3", 0), (T("cusco"), "subbass_4_dark", 0), (C["web"], "woosh_5", 0),
  (T("web") + .04, "infographic_pop", 0), (T("claras"), "garna_pop_01", -1), (C["tienda"] + .12, "swoosh_transition_1", 0), (T("abiertas") + .02, "infographic_swish", 0), (T("abiertas") + .32, "idea_pop_ding_1", -2), (C["app"] + .2, "woosh_2", 0),
  (C["app"] + 1.4, "u:mouse_click_1", 0), (C["app"] + 1.92, "infographic_accept", -3), (C["tresd"] + .14, "woosh_7", 0), (T("3d"), "garna_pop_08", 0), (M + .28, "infographic_hitech", -2), (C["maq"] + .12, "swoosh_transition_4", 0),
  (T("automatizaciones") + .5, "bant_clicks_5", 0), (T("trabajan"), "bant_clicks_6", 0), (T("ti"), "garna_pop_09", 0), (C["poster"] - .02, "woosh_3", 0), (T("curiosos") + .06, "wooshboom_1", 0), (T("como") + .02, "tittle_3", -1),
  (T("precisos") + .04, "wooshboom_5", 0), (T("como", 1) + .02, "tittle_4", -1), (C["idea"] + .16, "swoosh_transition_5", 0), (T("idea"), "garna_pop_06", 0), (T("cuéntanosla") + .1, "infographic_bubbles", -4), (T("forma") + .4, "idea_pop_ding_2", -2),
  (C["esc"], "woosh_8", 0), (T("escríbenos") + .42, "garna_pop_03", 0), (T("atuq", 1), "u:typewriter_3", -4), (C["fin"] + .1, "wooshboom_8", 1), (NAV - .05, "idea_pop_ding_3", -3), (C["fin"] + 1.9, "garna_pop_10", -1)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, f, g in EV:
    x = load(D / "usuario" / f"{f[2:]}.wav" if f.startswith("u:") else D / "drive_sfx" / f"{f}.wav"); env = np.abs(x).max(axis=1); ty = "typewriter" in f
    pk = 0 if ty else int(np.argmax(env)); x = x[:min(len(x), pk + int((1.2 if ty else 1.1) * SR))]; ini = max(0, pk - int(.4 * SR)); x = x[ini:].copy(); pk -= ini
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
# voz: cuerpo, presencia suave y compresión ligera
voz = load("01_transcripcion/voz.wav", ["-af", "highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.1:g=2,equalizer=f=9500:t=h:w=4000:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1"])[:n]
voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
mus = load(A / "musica_mixkit_623_deep-urban.mp3")[int(MUS_INI * SR):][:n]; mus = mus * db(VOZ_LUFS - lufs(mus)); tt = np.arange(n) / SR
g = np.interp(tt, [0, C["somos"] - .1, C["somos"], FIN - .1, C["fin"], TOTAL], [MUS_BAJO + 4, MUS_BAJO + 4, MUS_BAJO, MUS_BAJO, MUS_CIERRE, MUS_CIERRE])   # la introducción de la pista es más floja: +4 dB
# --- capa navideña ---
FN = load("01_transcripcion/feliz_navidad.wav", ["-af", "highpass=f=70,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1"]); i = int(NAV * SR); FN = FN[:n - i] * db(VOZ_LUFS + .5 - kmax(FN) + 3); voz[i:i + len(FN)] += FN
rg = np.random.default_rng(4); AF = 440 * 2 ** (.06 / 12)   # la pista está 6 centésimas por encima
def nota(midi, dur=2.2):
    f = AF * 2 ** ((midi - 69) / 12); x = np.arange(int(dur * SR)) / SR; y = sum(a * np.sin(2 * np.pi * f * k * x) * np.exp(-x * d) for k, a, d in ((1, 1, 2.6), (2, .28, 4.5), (3.0, .16, 7), (5.4, .07, 13), (8.93, .03, 22))); return y * np.clip(x / .002, 0, 1) * np.clip((dur - x) / .2, 0, 1)
RES = [(1500, .35), (2700, .7), (4100, 1.), (5300, .95), (6700, .85), (8200, .6), (9900, .4)]
def cascabel(fu):   # un golpe de cascabeles: muchas campanitas que suenan casi a la vez
    x = np.arange(int(.26 * SR)) / SR; y = np.zeros(len(x))
    for _ in range(26):
        f, a = RES[rg.integers(len(RES))]; f *= rg.uniform(.93, 1.07); s = int(rg.exponential(.012) * SR); z = a * rg.uniform(.4, 1) * np.sin(2 * np.pi * f * x[:len(x) - s] + rg.uniform(0, 6)) * np.exp(-x[:len(x) - s] * rg.uniform(22, 45)); y[s:] += z
    return y * fu * np.clip((x[-1] - x) / .04, 0, 1)
def pon(cap, t, y, pan=0.):
    s = int(t * SR); y = y[:max(0, n - s)]; cap[s:s + len(y), 0] += y * (1 - pan) ** .5; cap[s:s + len(y), 1] += y * (1 + pan) ** .5
casc = np.zeros((n, 2)); k = 0
while G0 + k * P / 2 < C["fin"] + 7.9 * P:
    pon(casc, G0 + k * P / 2 + rg.uniform(-.004, .004), cascabel((1, .5, .72, .5)[k % 4] * rg.uniform(.9, 1.1)), .25 * (-1) ** k); k += 1
LA, SI, DO, RE, MI = 81, 83, 85, 86, 88
FRASE = [(0, DO), (1, DO), (2, DO), (4, DO), (5, DO), (6, DO), (8, DO), (9, MI), (10, LA), (11.5, SI), (12, DO)]
FINAL = [(16, RE), (17, RE), (18, RE), (19.5, RE), (20, RE), (21, DO), (22, DO), (23, DO), (23.5, DO), (24, DO), (25, SI), (26, SI), (27, DO), (28, SI), (30, MI)]
caja_ = np.zeros((n, 2)); cierre = np.zeros((n, 2)); intro = np.zeros((n, 2))
for b, m in FRASE: pon(intro, G0 - 10 * P + b * P / 2, nota(m, 2.0 if b < 12 else .75), .15); pon(cierre, C["fin"] + b * P / 2, nota(m, 2.6), .1)   # a doble velocidad en la entrada y el cierre
for b, m in ((0, LA - 24), (4, MI - 24), (8, LA - 24), (12, LA - 24), (12, MI - 24), (12, DO - 12)): pon(cierre, C["fin"] + b * P / 2, .55 * nota(m, 3.2), -.2)
for q, m in enumerate((LA - 12, DO - 12, MI - 12, LA, DO, MI, LA + 12)): pon(cierre, C["fin"] + 14 * P / 2 + q * .055, .5 * nota(m, 2.6), -.3 + .1 * q)
for b, m in FRASE + FINAL: pon(caja_, C["web"] + b * P, nota(m), .3)
def sala(x, m=.22): ir = rg.normal(size=(int(1.1 * SR), 2)) * np.exp(-np.arange(int(1.1 * SR)) / SR * 5.5)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); return x + m * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
def nivel(x, l): x = x.astype(np.float32); return x * db(l - lufs(x[np.abs(x).max(1) > 1e-5]))
casc = nivel(casc, CASC); caja_ = nivel(sala(caja_), CAJA); intro = nivel(sala(intro), INTRO); cierre = nivel(sala(cierre), CIERRE); intro *= np.clip((C["inv"] - tt) / .03, 0, 1)[:, None]
casc *= db(np.interp(tt, [C["esc"], C["fin"], C["fin"] + .3, TOTAL], [0, 0, 4, 4]))[:, None]; cierre *= db(np.interp(tt, [NAV - .1, NAV, NAV + len(FN) / SR, NAV + len(FN) / SR + .25], [0, -5, -5, 0]))[:, None]
ev = np.abs(voz).max(1); ev = np.maximum.reduceat(ev, np.arange(0, n, 480)); ev = np.array([ev[max(0, k - 12):k + 9].max() for k in range(len(ev))]) > db(-30); ev = np.convolve(ev, np.ones(9) / 9, "same"); baja = db(np.interp(np.arange(n), np.arange(len(ev)) * 480, -5.5 * ev))[:, None]   # bajan solas mientras se habla
casc *= baja ** .5; caja_ *= baja; intro *= baja
nav = casc + caja_ + intro + cierre; nav *= np.clip((TOTAL - tt) / .8, 0, 1)[:, None]
mus *= (db(g) * np.clip(tt / .1, 0, 1) * np.clip((TOTAL - tt) / 1.4, 0, 1))[:, None]
mix = (voz + mus + sfx + nav).astype(np.float32); i = int(FIN * SR); i5 = int(C["somos"] * SR)
print("voz", lufs(voz[:i]), "música intro", lufs(mus[:i5]), "música", lufs(mus[i5:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]), "navidad", lufs(nav[i5:i]), "cierre", lufs(mix[int(C["fin"] * SR):]))
for nm, x in (("voz", voz), ("navidad", nav), ("musica", mus)): ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f"/tmp/claude-0/s/582414060298/scratchpad/atuq/nav/{nm}.wav"], x.astype(np.float32).tobytes())
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
fs = [f for _, f, _ in EV]; print(len(EV), "efectos; repetidos:", sorted({f for f in fs if fs.count(f) > 1}) or "ninguno", "total", TOTAL)
