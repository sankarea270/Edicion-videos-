"""Voz del vídeo 5 v001: voz limpia + un poco del detalle original, timbre abierto e igualado toma a toma y misma sonoridad.
Las tomas venían apagadas (casi sin 3–9 kHz: micro con peluche sobre la chaqueta). Cada una se acerca a un timbre de voz femenina hablada, con topes por banda para no forzarla.
Uso (desde video-005_material-v5): python3 02_recursos/audio/voz_v001.py → 03_escenas/reel/assets/audio/voz_v001.wav"""
import json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, welch, firwin2, fftconvolve
SR = 48000; A = "02_recursos/audio/"; J = json.load(open("edl.json")); OUT = "03_escenas/reel/assets/audio/voz_v001.wav"; HP = butter(4, 500, "high", fs=SR, output="sos"); DET = .05
C = np.array([105, 163, 245, 367, 560, 880, 1400, 2250, 3430, 5200, 7900, 11500, 16500]); BB = [(80, 130), (130, 200), (200, 300), (300, 450), (450, 700), (700, 1100), (1100, 1800), (1800, 2800), (2800, 4200), (4200, 6500), (6500, 9500), (9500, 14000), (14000, 20000)]
T = np.array([-40, -21, -9, -8.5, -4.6, -7, -10.5, -12.5, -15.5, -21, -23.5, -27, -40.]); MIN = np.array([-6, -4, -4, -4, -4, -4, -4, -3, 0, 0, 0, 0, 0.]); MAX = np.array([0, 3, 3, 3, 3, 3, 4, 5, 10, 13.5, 13.5, 11, 6.])
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode())[-1])
def bandas(x):
    n = 2048; e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)]); y = np.concatenate([x[i * n:(i + 1) * n] for i in np.where(e > e.max() * .12)[0]]); f, p = welch(y, SR, nperseg=4096)
    return np.array([10 * np.log10(p[(f >= a) & (f < b)].sum() + 1e-14) for a, b in BB]) - 10 * np.log10(p[(f >= 200) & (f < 4200)].sum())
out = np.zeros(int(J["cierre"] / 30 * SR), np.float32)
for s in J["segmentos"]:
    k = s["seg"]; y = sf.read(f"{A}limpia/{s['toma']}.wav", dtype="float32")[0]; x = sf.read(f"{A}{s['toma']}_48k.wav", dtype="float32")[0]; z = y + DET * sosfiltfilt(HP, x - y).astype(np.float32); a, b = s["voz"]; z = z[int(a * SR):int(b * SR)]
    for _ in range(2): g = np.clip((T - bandas(z)) * .9, MIN, MAX) if _ == 0 else np.clip(g + (T - bandas(w)) * .5, MIN, MAX); h = firwin2(2047, np.r_[0, 60, C, SR / 2] / (SR / 2), 10 ** (np.r_[-30, g[0] - 3, g, g[-1] - 4] / 20)); w = fftconvolve(z, h, "same").astype(np.float32)
    z = ff(w * 10 ** ((-20 - lufs(w)) / 20), "highpass=f=110,deesser=i=0.45:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.4:attack=8:release=140:knee=6"); z = ff(z * 10 ** ((-19 - lufs(z)) / 20), "alimiter=limit=0.55:attack=4:release=60:level=false")
    n = min(len(z), int((b - a) * SR)); z = z[:n]; f = int(.03 * SR); z[:f] *= np.linspace(0, 1, f); f = int(.05 * SR); z[-f:] *= np.linspace(1, 0, f); i = int(round((a + s["desfase"] / 30) * SR)); j = max(0, -i); out[max(i, 0):i + n] += z[j:len(out) - max(i, 0) + j][:max(0, i + n) - max(i, 0)]; print("seg", k, "EQ", *[f"{v:5.1f}" for v in g], "→", *[f"{v:5.1f}" for v in bandas(z)][7:12])
sf.write(OUT, np.stack([out, out], 1), SR, subtype="PCM_24"); print("ok", len(out) / SR)
