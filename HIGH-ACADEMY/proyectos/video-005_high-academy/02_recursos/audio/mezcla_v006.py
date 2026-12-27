"""Mezcla del vídeo 5 de High Academy, v006: la música de la v005 mientras llegan las dos canciones pedidas, con efectos más serios.
- Voz: voz_v001.wav (tomas igualadas a −16 LUFS), por delante de todo y en el centro.
- Música: «PlaceIt World 02» de Lily J (Mixkit 725, licencia gratuita): cine en sol mayor que crece poco a poco. Va a 102 pulsos/min y se lleva a
  100 (2 % más lenta, sin estirar: 34 centésimas más grave) para que cada corte siga cayendo en un pulso. Montaje, siempre a principio de compás y
  con la misma vuelta de acordes: 0–9,6 s la introducción (recuerdo en blanco y negro, sus alumnos); en «Y ojo» (9,6 s) entra la percusión;
  «especialista» 19,2 · calendario 24,0 · «High Academy» 28,8 caen en primer tiempo; el final propio del tema suena bajo la imagen de cierre.
  13 dB por debajo de la voz; sube donde nadie habla. El archivo no trae brillo por encima de 5 kHz: se le añade un poco (armónicos suaves).
- Timbal propio muy bajo reforzando los primeros tiempos importantes.
- Efectos: Mixkit + propios afinados a la música (sfx_v003, sfx_v004 y sfx_v006: golpe grave y soplo del aura); 3 dB más bajos mientras habla.
Uso (desde la carpeta del proyecto): python3 02_recursos/audio/mezcla_v006.py"""
import subprocess, json, pathlib, sys
import numpy as np
from scipy.signal import lfilter, fftconvolve, resample_poly, butter, sosfilt
from scipy.ndimage import minimum_filter1d
VER = "v006"; SR = 48000; A = pathlib.Path("02_recursos/audio"); MK = A / "mixkit"
OUT = pathlib.Path(f"03_escenas/reel/assets/audio/mezcla_{VER}.wav"); EDL = json.load(open("edl_v006.json")); MOM = json.load(open(f"03_escenas/reel/momentos_{VER}.json"))
FIN, TOTAL = EDL["fin_voz"], MOM["total"]; PULSO = .6; PH = .638 * 1.02   # primer pulso del tema ya a 100
BRILLO, INTRO = -21.0, 4.5   # dB del brillo respecto al tema; subida de la introducción, que viene muy baja
MUS_BAJO_VOZ, MUS_HUECO, MUS_CIERRE, VOZ_DB, SFX_BUS, SFX_BAJO_VOZ = -13.0, 5.0, 6.0, 4.0, -6.5, -3.0
MIX = {"whoosh": 1490, "cine": 1492, "flecha": 1491, "pop": 2358, "popduro": 2364, "popmsg": 2354, "ui": 2568, "magia": 2350, "poplig": 3005}
PICO = {"whoosh", "cine", "barrido_a", "barrido_b", "paso", "paneo", "sube", "aura_sube"}       # su punto más fuerte cae en el instante pedido
MAXD = {"magia": 1.8, "cine": 1.2, "whoosh": 1.3}
def load(p, ss=0):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True); return np.frombuffer(r.stdout, np.float32).astype(float)
db = lambda x: 10 ** (x / 20)
def kw(x): return lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x))
def kmax(x):
    y = kw(np.pad(x, (0, SR // 5))); w, h = int(.1 * SR), int(.025 * SR); return -.691 + 10 * np.log10(max(max(np.mean(y[i:i + w] ** 2) for i in range(0, len(y) - w, h)), 1e-12))
def kmed(x):
    y = kw(x); w = int(.4 * SR); p = np.array([np.mean(y[i:i + w] ** 2) for i in range(0, len(y) - w, w // 2)]); p = p[p > p.max() * 1e-3]; return -.691 + 10 * np.log10(p.mean())
n = int(round(TOTAL * SR)); t = np.arange(n) / SR
voz = np.zeros(n); v = load(f"03_escenas/reel/assets/audio/voz_v001.wav"); voz[:len(v)] = v[:n]; voz *= db(VOZ_DB); LV = kmed(voz[:int(FIN * SR)])
# ---- música
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / "mixkit-725_placeit-world-02.mp3"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
tema = resample_poly(np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float), 51, 50, axis=0); iF, xf = int(FIN * SR), int(.025 * SR)
# brillo: armónicos de la banda 1,4–4,5 kHz, solo lo que queda por encima de 4,8 kHz
q = sosfilt(butter(4, [1400, 4500], "bandpass", fs=SR, output="sos"), tema, axis=0); q /= np.sqrt(np.mean(q ** 2)); q = sosfilt(butter(4, 4800, "highpass", fs=SR, output="sos"), np.tanh(1.4 * q) + .3 * np.tanh(q) ** 2, axis=0)
tema += q / np.sqrt(np.mean(q ** 2)) * np.sqrt(np.mean(tema ** 2)) * db(BRILLO)
# montaje: (pulso del vídeo, pulso del tema); los saltos son de 40 pulsos = cinco vueltas de acordes
TRAMOS = [(0, 8), (16, 64), (48, 136)]; mus = np.zeros((n, 2)); on = int(.012 * SR)
for k, (pv, pt) in enumerate(TRAMOS):
    a = int(pv * PULSO * SR) - (on if k else 0); b = int(TRAMOS[k + 1][0] * PULSO * SR) - on + xf if k + 1 < len(TRAMOS) else n; i = int((PH + pt * PULSO) * SR) - (on if k else 0)
    x = tema[i:i + b - a]; x = np.pad(x, ((0, b - a - len(x)), (0, 0))).copy()
    if k: x[:xf] *= np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
    if k + 1 < len(TRAMOS): x[-xf:] *= np.cos(np.linspace(0, np.pi / 2, xf))[:, None]
    if k == 0: x *= db(np.interp(np.arange(len(x)) / SR, [0, 4.6, 4.9, 9.6], [INTRO, INTRO, INTRO * .45, INTRO * .45]))[:, None]
    mus[a:b] += x
mus *= db(LV + MUS_BAJO_VOZ - kmed(mus[:iF].mean(1)))
W = [(p["start"], p["end"]) for p in json.load(open("01_transcripcion/palabras_montaje.json"))]
habla = np.zeros(n)
for s, e in W: habla[max(0, int((s - .25) * SR)):int((e + .3) * SR)] = 1
g = np.where(t >= FIN, MUS_CIERRE, np.where(habla > 0, 0, MUS_HUECO)); g = g - np.where((t > FIN + .05) & (t < FIN + 2.3), 3.5, 0)      # la música deja sitio al sonido del logo y a las notas de los textos
k = int(.22 * SR); g = fftconvolve(np.pad(g, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]
gs = fftconvolve(np.pad(habla * SFX_BAJO_VOZ, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]      # los efectos se apartan de la voz
mus *= (db(g) * np.clip(t / .03, 0, 1) * np.clip((TOTAL - t) / .8, 0, 1))[:, None]
# ---- efectos
sfx = np.zeros(n); cache = {}; log = []
TIMBAL = [(4.8, -9), (24.0, -8), (FIN + .20, -9)]
for e in sorted(MOM["efectos"] + [{"t": q, "efecto": "timbal", "ajuste_db": v} for q, v in TIMBAL], key=lambda e: e["t"]):
    f = e["efecto"]
    if f not in cache:
        p = MK / f"{MIX[f]}.mp3" if f in MIX else next(q for q in (A / "sfx_v006" / f"{f}.wav", A / "sfx_v004" / f"{f}.wav", A / "sfx_v003" / f"{f}.wav") if q.exists()); x = load(p); on = np.argmax(np.abs(x) > .02 * np.abs(x).max()); x = x[max(0, on - 96):]
        if f in MAXD: x = x[:int(MAXD[f] * SR)]; q = int(.25 * SR); x[-q:] *= np.linspace(1, 0, q) ** 1.5
        env = fftconvolve(np.abs(x), np.ones(1200) / 1200, "same"); cache[f] = (x * db(-16 - kmax(x)), int(np.argmax(env)) if f in PICO else 0, p.name)
    x, pk, nom = cache[f]; i = int(e["t"] * SR) - pk; x = x * db(e["ajuste_db"])
    if i < 0: x = x[-i:]; i = 0
    x = x[:n - i]; sfx[i:i + len(x)] += x; log.append({"t": e["t"], "efecto": f, "archivo": nom, "ajuste_db": e["ajuste_db"]})
sfx *= db(SFX_BUS + gs)
mix = (voz + sfx)[:, None] + mus
def lufs(x):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    return float([l for l in p.stderr.decode().splitlines() if l.strip().startswith("I:")][-1].split()[1])
mix *= db(-13.7 - lufs(mix))
lim = db(-1.8)
gg = np.minimum(1, lim / np.maximum(np.abs(mix).max(1), 1e-9)); k = int(.005 * SR); gg = minimum_filter1d(gg, 2 * k); gg = fftconvolve(np.pad(gg, (k, k), mode="edge"), np.ones(k) / k, "same")[k:-k]; mix = np.clip(mix * np.minimum(gg, 1)[:, None], -lim, lim)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
json.dump({"efectos": log, "musica": "Mixkit 725 PlaceIt World 02 (Lily J), de 102 a 100 pulsos/min", "montaje_pulsos": TRAMOS}, open(A / f"efectos_{VER}.json", "w"), indent=1, ensure_ascii=False)
hh = habla[:iF] > 0
print("voz", round(LV, 1), "| música bajo voz", round(kmed(mus[:iF].mean(1)[hh]), 1), "| música sin voz", round(kmed(mus[:iF].mean(1)[~hh]), 1), "| cierre", round(kmed(mus[iF:].mean(1)), 1), "| efectos", round(kmed(sfx), 1), "| mezcla", lufs(mix), "| limitador máx", round(-20 * np.log10(gg.min()), 1), "dB")

e = [round(float(10 * np.log10(np.mean(mus[int(q * SR):int((q + 1.8) * SR)] ** 2) + 1e-9)), 1) for q in np.arange(0, TOTAL - 1.7, 1.8)]; print("música cada 1,8 s", e)
