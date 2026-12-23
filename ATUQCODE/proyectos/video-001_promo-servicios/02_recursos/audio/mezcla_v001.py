"""Mezcla de AtuqCode v001. Voz −13,5 LUFS; música Mixkit 623 «Deep Urban» 14,5 LU por debajo mientras habla y más presente en el cierre;
el bajo de la música entra justo en «Somos Atuq Code». Efectos suaves del banco del usuario, alineados por su pico con cada animación.
Uso (desde video-001_promo-servicios): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); D = pathlib.Path("../../../proyectos/video-001_material-v1/02_recursos/audio")
J = json.load(open("01_transcripcion/palabras.json")); C = J["cortes"]; FIN = J["fin_voz"]; TOTAL = round(C["fin"] + 4.0, 4); OUT = "03_escenas/reel_v001/assets/audio/mezcla_v001.wav"
MUS_INI = 15.54 - C["somos"]   # golpe de entrada del bajo (15,54 s de la pista) en el corte a «Somos Atuq Code»
VOZ_LUFS, MUS_BAJO, MUS_CIERRE, SFX_LUFS = -13.5, -14.5, -7.0, -22.0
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
  (C["esc"], "woosh_8", 0), (T("escríbenos") + .42, "garna_pop_03", 0), (T("atuq", 1), "u:typewriter_3", -4), (C["fin"] + .1, "wooshboom_8", 1), (C["fin"] + .98, "garna_pop_10", -1)]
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
mus *= (db(g) * np.clip(tt / .1, 0, 1) * np.clip((TOTAL - tt) / 1.4, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR); i5 = int(C["somos"] * SR)
print("voz", lufs(voz[:i]), "música intro", lufs(mus[:i5]), "música", lufs(mus[i5:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
fs = [f for _, f, _ in EV]; print(len(EV), "efectos; repetidos:", sorted({f for f in fs if fs.count(f) > 1}) or "ninguno", "total", TOTAL)
