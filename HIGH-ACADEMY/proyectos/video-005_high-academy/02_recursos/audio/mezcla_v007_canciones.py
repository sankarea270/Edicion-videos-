"""Mezcla del vídeo 5 de High Academy, v007 (misma música y niveles que la v006), con las canciones que pidió el cliente (archivos suyos). Uso (desde la carpeta del proyecto): python3 02_recursos/audio/mezcla_v007_canciones.py <retrograde|tiki-tiki>
- retrograde: «RETROGRADE», AURA PHONK. 104 pulsos/min → 100 (disco 4 % más lento, 68 centésimas más grave). Do menor (+47 centésimas): los efectos propios bajan 3,19 semitonos.
- tiki-tiki: «TIKI TIKI (Slowed)», canal HyperTunes. 138 → 150 pulsos/min sin cambiar el tono (rubberband). Sol mayor/mi menor (−40): los efectos ya están en ese tono.
- En las dos, tocadas desde su principio, el golpe de la canción cae solo en «Y ojo» (9,6 s) y hay primer tiempo en «especialista» 19,2, calendario 24,0, «High Academy» 28,8 y logo 31,2.
- Final propio: retrograde salta a su nota grave larga (36,0 s) y tiki-tiki a la suya (35,2 s), que se apagan solas.
- Voz siempre por delante: música unos 12 dB por debajo, con un hueco en la zona de la palabra (300–5000 Hz) mientras habla."""
import subprocess, json, pathlib, sys
import numpy as np
from scipy.signal import lfilter, fftconvolve, butter, sosfilt, sosfiltfilt
from scipy.ndimage import minimum_filter1d
CAN = sys.argv[1]; VER = "v007_" + CAN; SR = 48000; A = pathlib.Path("02_recursos/audio"); MK = A / "mixkit"
OUT = pathlib.Path(f"03_escenas/reel/assets/audio/mezcla_{VER}.wav"); EDL = json.load(open("edl_v007.json")); MOM = json.load(open("03_escenas/reel/momentos_v007.json"))
FIN, TOTAL = EDL["fin_voz"], MOM["total"]
# archivo, filtro de velocidad, segundo del primer pulso (ya convertido), pulso en s, tramos (pulso del vídeo, pulso de la canción), ganancia por segundos del vídeo, semitonos de los efectos propios, principio y fin del apagado
C = {"retrograde": ("retrograde_aura-phonk.m4a", "asetrate=48000/1.04,aresample=48000:resampler=soxr", .392 * 1.04, .6, [(0, 0), (60, 112)], ([0, 9.4, 9.6], [1.5, 1.5, 0]), -3.19, (37.2, TOTAL)),
     "tiki-tiki": ("tiki-tiki-slowed_hypertunes.m4a", "rubberband=tempo=1.0869565:transients=crisp:detector=compound:phase=laminar:pitchq=quality:channels=together", .0471 / 1.0869565, .4, [(0, 0), (88, 96)], ([0, 2.8, 3.4, 6.2, 7.0, 9.3, 9.6, 22.4, 23.2, 25.3, 25.6], [9, 9, 12, 13, 11, 8, 0, 0, 5, 5, 0]), 0, (37.6, TOTAL))}
ARCH, FILTRO, PH, PULSO, TRAMOS, GAN, SEMI, FINAL = C[CAN]
MUS_BAJO_VOZ, MUS_HUECO, MUS_CIERRE, VOZ_DB, SFX_BUS, SFX_BAJO_VOZ, HUECO_VOZ = -10.5, 4.5, 4.5, 4.0, -5.5, -2.5, -4.5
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
r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(A / ARCH), "-af", "aresample=48000:resampler=soxr," + FILTRO, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
tema = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(float); iF, xf = int(FIN * SR), int(.012 * SR)
mus = np.zeros((n, 2)); on = int(.006 * SR)
for k, (pv, pt) in enumerate(TRAMOS):
    a = int(pv * PULSO * SR) - (on if k else 0); b = int(TRAMOS[k + 1][0] * PULSO * SR) - on + xf if k + 1 < len(TRAMOS) else n; i = int((PH + pt * PULSO) * SR) - (on if k else 0)
    x = tema[i:i + b - a]; x = np.pad(x, ((0, b - a - len(x)), (0, 0))).copy()
    if k: x[:xf] *= np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
    if k + 1 < len(TRAMOS): x[-xf:] *= np.cos(np.linspace(0, np.pi / 2, xf))[:, None]
    mus[a:b] += x
mus *= db(np.interp(t, *GAN))[:, None]; mus = sosfilt(butter(2, 32, "highpass", fs=SR, output="sos"), mus, axis=0); mus *= db(LV + MUS_BAJO_VOZ - kmed(mus[:iF].mean(1)))
W = [(p["start"], p["end"]) for p in json.load(open("01_transcripcion/palabras_montaje.json"))]
habla = np.zeros(n)
for s, e in W: habla[max(0, int((s - .25) * SR)):int((e + .3) * SR)] = 1
g = np.where(t >= FIN, MUS_CIERRE, np.where(habla > 0, 0, MUS_HUECO)); g = g - np.where((t > FIN + .05) & (t < FIN + 2.3), 3.5, 0)      # la música deja sitio al sonido del logo y a las notas de los textos
k = int(.22 * SR); g = fftconvolve(np.pad(g, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]
gs = fftconvolve(np.pad(habla * SFX_BAJO_VOZ, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]      # los efectos se apartan de la voz
# hueco para la palabra: solo mientras habla baja la zona 300–5000 Hz
hv = fftconvolve(np.pad(habla, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]; med = sosfiltfilt(butter(1, [300, 5000], "bandpass", fs=SR, output="sos"), mus, axis=0); mus += med * ((db(HUECO_VOZ) - 1) * hv)[:, None]
mus *= (db(g) * np.clip(t / .03, 0, 1) * np.where(t > FINAL[0], np.cos(np.clip((t - FINAL[0]) / (FINAL[1] - FINAL[0]), 0, 1) * np.pi / 2) ** 1.5, 1))[:, None]
# ---- efectos
sfx = np.zeros(n); cache = {}; log = []
TIMBAL = [(4.8, -9), (24.0, -8), (FIN + .20, -9)]
for e in sorted(MOM["efectos"] + [{"t": q, "efecto": "timbal", "ajuste_db": v} for q, v in TIMBAL], key=lambda e: e["t"]):
    f = e["efecto"]
    if f not in cache:
        p = MK / f"{MIX[f]}.mp3" if f in MIX else next(q for q in (A / "sfx_v006" / f"{f}.wav", A / "sfx_v004" / f"{f}.wav", A / "sfx_v003" / f"{f}.wav") if q.exists()); x = load(p); x = x if f in MIX or not SEMI else np.interp(np.arange(0, len(x) - 1, 2 ** (SEMI / 12)), np.arange(len(x)), x); on = np.argmax(np.abs(x) > .02 * np.abs(x).max()); x = x[max(0, on - 96):]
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
json.dump({"efectos": log, "musica": ARCH, "montaje_pulsos": TRAMOS}, open(A / f"efectos_{VER}.json", "w"), indent=1, ensure_ascii=False)
hh = habla[:iF] > 0
print("voz", round(LV, 1), "| música bajo voz", round(kmed(mus[:iF].mean(1)[hh]), 1), "| música sin voz", round(kmed(mus[:iF].mean(1)[~hh]), 1), "| cierre", round(kmed(mus[iF:].mean(1)), 1), "| efectos", round(kmed(sfx), 1), "| mezcla", lufs(mix), "| limitador máx", round(-20 * np.log10(gg.min()), 1), "dB")

e = [round(float(10 * np.log10(np.mean(mus[int(q * SR):int((q + 1.8) * SR)] ** 2) + 1e-9)), 1) for q in np.arange(0, TOTAL - 1.7, 1.8)]; print("música cada 1,8 s", e)
