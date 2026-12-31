"""Mezcla del vídeo 6 v001 (High Academy).
- Voz limpia e igualada (limpiar_v001.py + voz_v001.py) al frente: −13,5 LUFS.
- Música: «Happy Times», Alejandro Magaña (Mixkit, Stock Music Free License, id 158), instrumental a 120 ppm: un pulso = 15 fotogramas, y todos los cortes caen en pulso. Su cambio de sección suena con «EXCLUSIVA» (4,0 s) y vuelve
  al tema principal justo en el cierre (36,0 s), donde se empalma con el final de la canción: su último golpe cae en 44,0 s. 15 LU por debajo de la voz mientras habla.
- Efectos: golpes sobre grava, aerosol, madera de las carpetas y barridos, alineados por su pico con cada animación (biblioteca de High Academy + Mixkit).
Uso (desde video-006_high-academy): python3 02_recursos/audio/mezcla_v001.py"""
import subprocess, pathlib, json, re
from scipy.signal import lfilter
import numpy as np
SR = 48000; A = pathlib.Path("02_recursos/audio"); V5 = pathlib.Path("../video-005_high-academy/02_recursos/audio"); DIRS = [A / "sfx_v001", A / "mixkit", V5 / "sfx_v004", V5 / "sfx_v006", V5 / "sfx_v003", V5 / "sfx_v001", V5 / "mixkit", pathlib.Path("../video-004_high-academy/02_recursos/audio/mixkit")]
J = json.load(open("edl.json")); FIN = 35.95; TOTAL = J["total"] / 30; OUT = "03_escenas/reel/assets/audio/mezcla_v001.wav"
DES1, DES2, EMP = 27.992, 51.992, 36.0      # segundo de la canción = segundo del vídeo + DES; empalme en compás
VOZ_LUFS, MUS_BAJO, MUS_CIERRE, SFX_LUFS = -13.5, -15.0, -7.0, -21.5
def ff(args, inp=None): return subprocess.run(["ffmpeg", "-hide_banner", *args], input=inp, capture_output=True)
def load(p): return np.frombuffer(ff(["-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]).stdout, np.float32).reshape(-1, 2).copy()
def busca(n): return next(q for d in DIRS for e in (".wav", ".mp3") for q in [d / (n + e)] if q.exists())
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", ff(["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], x.astype(np.float32).tobytes()).stderr.decode())[-1])
def db(x): return 10 ** (x / 20)
def kmax(x):
    y = lfilter([1., -2., 1.], [1., -1.99004745483398, .99007225036621], lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585], x, axis=0), axis=0)
    w, h = int(.1 * SR), int(.025 * SR); y = np.pad(y, ((0, max(0, w - len(y))), (0, 0)))
    return -.691 + 10 * np.log10(max((y[k:k + w] ** 2).mean(axis=0).sum() for k in range(0, len(y) - w + 1, h)) + 1e-12)
# (fotograma del pico, archivo, ajuste en dB); con '>' el fotograma es el del comienzo
EV = [(4, "1490", -1), (40, "impacto_corto", -1), (40, "2182", -4), (57, "impacto_corto", 0), (57, "2182", -3), (93, "1491", -4), (">98", "trazo", -1), (134, "vuelo", 0), (143, "hito_3", -3), (177, "1492", 2),
  (201, "aire", -3), (231, "marimba_1", -4), (239, "marimba_2", -4), (265, "1489", 0), (">272", "spray_1", 2), (309, "1491", -3), (320, "tecla_1", -4), (341, "golpe", -3), (349, "1485", 1), (">353", "spray_1", 1), (">364", "spray_2", 3), (393, "1489", -1),
  (401, "756", 2), (401, "impacto_corto", 1), (414, "757", 2), (414, "impacto_corto", 0), (449, "1485", 1), (">455", "spray_1", 1), (">474", "spray_2", 3), (509, "1489", -1), (518, "756", 2), (518, "impacto_corto", 0), (533, "757", 2), (533, "impacto_corto", 0), (551, "756", 3), (551, "impacto_corto", 1),
  (584, "1493", 2), (632, "vuelo", 1), (638, "punch", -3), (675, "1492", 2), (683, "timbal", -1), (">683", "3136", 1), (735, "aire", 0), (747, "tecla_2", -4), (772, "tecla_3", -4), (797, "1490", 1), (">813", "3141", 0), (820, "1493", -5), (835, "cristal", -4), (853, "aire", -1),
  (869, "tecla_4", -4), (890, "golpe", -4), (913, "1492", 2), (947, "sello", -1), (985, "logo", -1), (992, "2350", -5), (1016, "toque", -3), (">1024", "trazo", -3), (1053, "impacto", 0), (1062, "destello", -5), (1088, "1493", 1), (1095, "caida", 0), (1097, "arpegio", -2), (1172, "destello", -9)]
n = int(TOTAL * SR); sfx = np.zeros((n, 2), np.float32)
for t, nom, g in EV:
    ini_ = isinstance(t, str); t = float(str(t).strip(">")) / 30; x = load(busca(nom)); env = np.abs(x).max(axis=1); pk = 0 if ini_ else int(np.argmax(env))
    if ini_: x = x[int(np.argmax(env > env.max() * .05)):]
    x = x[:min(len(x), pk + int((2.2 if nom in ("arpegio", "logo", "caida") else 1.1) * SR))]; ini = max(0, pk - int(.45 * SR)); x = x[ini:].copy(); pk -= ini
    q = min(int(.25 * SR), max(1, len(x) - pk)); x[-q:] *= np.linspace(1, 0, q)[:, None]; q = min(int(.08 * SR) if ini else 240, max(pk, 1)); x[:q] *= np.linspace(0, 1, q)[:, None]
    x *= db(SFX_LUFS + g - kmax(x)); s = int(t * SR) - pk; a, b = max(0, s), min(n, s + len(x)); sfx[a:b] += x[a - s:b - s]
voz = load("03_escenas/reel/assets/audio/voz_v001.wav")[:n]; voz *= db(VOZ_LUFS - lufs(voz)); voz = np.pad(voz, ((0, n - len(voz)), (0, 0)))
M = load(A / "musica/mixkit_happy-times_158.mp3"); k = int(EMP * SR); f = int(.012 * SR); r = np.linspace(0, 1, 2 * f)[:, None]; mus = np.zeros((n, 2), np.float32); i1, i2 = int(DES1 * SR), int(DES2 * SR)
mus[:k + f] = M[i1:i1 + k + f]; w = M[i2 + k - f:i2 + n]; w = np.pad(w, ((0, n - k + f - len(w)), (0, 0))); w[:2 * f] = w[:2 * f] * np.sqrt(r) + mus[k - f:k + f] * np.sqrt(1 - r); mus[k - f:] = w; mus = mus * db(VOZ_LUFS - lufs(mus[:int(FIN * SR)]))
B, tt = MUS_BAJO, np.arange(n) / SR; g = np.interp(tt, [0, .3, .5, 5.2, 5.5, 6.05, 6.3, 19.2, 19.4, 19.6, 19.8, FIN - .35, FIN + .2, TOTAL], [B + 5, B + 4, B, B, B + 5, B + 5, B, B, B + 3, B + 3, B, B, MUS_CIERRE, MUS_CIERRE])
mus *= (db(g) * np.clip(tt / .06, 0, 1) * np.clip((TOTAL - tt) / .25, 0, 1))[:, None]
mix = (voz + mus + sfx).astype(np.float32); i = int(FIN * SR)
print("voz", lufs(voz[:i]), "música", lufs(mus[:i]), "efectos", lufs(sfx[:i]), "mezcla", lufs(mix[:i]), "cierre", lufs(mix[i:]))
ff(["-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "aresample=192000,alimiter=limit=0.82:attack=1:release=50:level=false,aresample=48000", "-ar", str(SR), "-c:a", "pcm_s16le", OUT], mix.tobytes())
CO = [s["corte"] / 30 for s in J["segmentos"]] + [FIN]
for a, b in zip(CO, CO[1:]): q = slice(int(a * SR), int(b * SR)); print("%.1f–%.1f" % (a, b), "voz", lufs(voz[q]), "música", lufs(mus[q]), "efectos", lufs(sfx[q]))
