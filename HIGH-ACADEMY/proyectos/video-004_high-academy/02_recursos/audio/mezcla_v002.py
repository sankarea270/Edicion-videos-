"""Mezcla del vídeo 4 de High Academy, v002: música y efectos algo más bajos mientras hablan y salida estéreo real (la v001 perdía 3 dB al pasar a estéreo).
- Voz: voz_v001.wav (tomas igualadas a −16 LUFS), por delante de todo.
- Música: «Just Keep Walking» (Mixkit 963, licencia gratuita), desde el segundo 10,02 del tema (donde entra el ritmo): su pulso cae en los cortes.
  12 dB por debajo de la voz mientras hablan (el nivel que el cliente pidió en el vídeo 3), sube cuando nadie habla (caminata, edificio) y en el cierre.
  En el cierre salta 116 pulsos (29 compases) para que el final real del tema suene bajo la imagen de cierre.
- Efectos: Mixkit + sintetizados afinados (sfx_v001). Los barridos se alinean por su pico con el corte.
- Ambiente de calle muy bajo solo en las tomas de dron (no traen sonido).
Uso (desde la carpeta del proyecto): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, json, pathlib, sys
import numpy as np
from scipy.signal import lfilter
from scipy.ndimage import minimum_filter1d
VER = "v002"; SR = 48000; A = pathlib.Path("02_recursos/audio"); MK = A / "mixkit"
OUT = pathlib.Path(f"03_escenas/reel/assets/audio/mezcla_{VER}.wav"); EDL = json.load(open("edl.json")); MOM = json.load(open(f"03_escenas/reel/momentos_{VER}.json"))
FIN, TOTAL = EDL["fin_voz"], MOM["total"]; PULSO = 60 / 95.98; M0 = .596 + 16 * PULSO - .574
MUS_BAJO_VOZ, MUS_HUECO, MUS_CIERRE, VOZ_DB, SFX_BUS, SFX_BAJO_VOZ = -13.5, 5.5, 6.5, 4.0, -6.5, -3.0
MIX = {"whoosh": 1490, "cine": 1492, "flecha": 1491, "cohete": 1714, "pop": 2358, "popduro": 2364, "popmsg": 2354, "ui": 2568, "clic": 2997, "pasos": 542, "magia": 2350, "poplig": 3005}
PICO = {"whoosh", "cine", "cohete", "barrido_a", "barrido_b"}       # su punto más fuerte cae en el instante pedido
MAXD = {"cohete": 1.5, "pasos": 2.2, "magia": 1.8, "cine": 1.2, "whoosh": 1.3}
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
tema = load(A / "mixkit-963_just-keep-walking.mp3"); iF, xf = int(FIN * SR), int(.03 * SR); a = tema[int(M0 * SR):]; b = a[iF + int(116 * PULSO * SR):]
mus = np.zeros(n); mus[:iF + xf] = a[:iF + xf]; r = np.linspace(1, 0, xf); b = np.pad(b, (0, max(0, n - iF - len(b))))[:n - iF]; mus[iF:iF + xf] = mus[iF:iF + xf] * r + b[:xf] * (1 - r); mus[iF + xf:] = b[xf:]
mus *= db(LV + MUS_BAJO_VOZ - kmed(mus[:iF]))
W = [(p["start"], p["end"]) for p in json.load(open("01_transcripcion/palabras_montaje.json"))]
habla = np.zeros(n)
for s, e in W: habla[max(0, int((s - .25) * SR)):int((e + .3) * SR)] = 1
g = np.where(t >= FIN, MUS_CIERRE, np.where(habla > 0, 0, MUS_HUECO)); k = int(.22 * SR); g = np.convolve(np.pad(g, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]
gs = np.convolve(np.pad(habla * SFX_BAJO_VOZ, (k, k), mode="edge"), np.hanning(k) / np.hanning(k).sum(), "same")[k:-k]      # los efectos se apartan de la voz
mus *= db(g) * np.clip(t / .03, 0, 1) * np.clip((TOTAL - t) / .5, 0, 1)
# ---- efectos
sfx = np.zeros(n); cache = {}; log = []
for e in MOM["efectos"]:
    f = e["efecto"]
    if f not in cache:
        p = MK / f"{MIX[f]}.mp3" if f in MIX else A / "sfx_v001" / f"{f}.wav"; x = load(p); on = np.argmax(np.abs(x) > .02 * np.abs(x).max()); x = x[max(0, on - 96):]
        if f in MAXD: x = x[:int(MAXD[f] * SR)]; q = int(.25 * SR); x[-q:] *= np.linspace(1, 0, q) ** 1.5
        env = np.convolve(np.abs(x), np.ones(1200) / 1200, "same"); cache[f] = (x * db(-16 - kmax(x)), int(np.argmax(env)) if f in PICO else 0, p.name)
    x, pk, nom = cache[f]; i = int(e["t"] * SR) - pk; x = x * db(e["ajuste_db"])
    if i < 0: x = x[-i:]; i = 0
    x = x[:n - i]; sfx[i:i + len(x)] += x; log.append({"t": e["t"], "efecto": f, "archivo": nom, "ajuste_db": e["ajuste_db"]})
sfx *= db(SFX_BUS + gs)
# ---- ambiente de calle bajo los drones
amb = load(MK / "346.mp3", 4); ga = np.zeros(n)
for s in EDL["segmentos"]:
    if "DRON" in s["clip"]: ga[int(s["inicio"] * SR):int((s["inicio"] + s["duracion"]) * SR)] = 1
k = int(.3 * SR); ga = np.convolve(ga, np.hanning(k) / np.hanning(k).sum(), "same"); amb = amb[:n] * db(LV - 21 - kmed(amb[:n])) * ga
mix = (voz + mus + sfx + amb)
def lufs(x):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    return float([l for l in p.stderr.decode().splitlines() if l.strip().startswith("I:")][-1].split()[1])
mix *= db(-16.8 - lufs(mix))   # se mide en mono; en estéreo (dos canales iguales) son 3 dB más: ≈ −13,6 LUFS
lim = db(-1.8)
gg = np.minimum(1, lim / np.maximum(np.abs(mix), 1e-9)); k = int(.005 * SR); gg = minimum_filter1d(gg, 2 * k); gg = np.convolve(np.pad(gg, (k, k), mode="edge"), np.ones(k) / k, "same")[k:-k]; mix = np.clip(mix * np.minimum(gg, 1), -lim, lim)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", str(OUT)], input=np.repeat(mix.astype(np.float32), 2).tobytes(), check=True)
json.dump({"efectos": log, "musica": "Mixkit 963 Just Keep Walking", "musica_desde_s": round(M0, 3), "salto_cierre_pulsos": 116}, open(A / f"efectos_{VER}.json", "w"), indent=1, ensure_ascii=False)
hh = habla[:iF] > 0
print("voz", round(LV, 1), "| música bajo voz", round(kmed((mus[:iF])[hh]), 1), "| música sin voz", round(kmed((mus[:iF])[~hh]), 1), "| cierre", round(kmed(mus[iF:]), 1), "| efectos", round(kmed(sfx), 1), "| mezcla", lufs(mix), "| limitador máx", round(-20 * np.log10(gg.min()), 1), "dB")
