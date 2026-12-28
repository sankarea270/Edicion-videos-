"""v003 · Voz del vídeo 4: voz limpia (limpiar_v003.py) + un poco del detalle original + timbre igualado toma a toma + misma sonoridad.
La voz venía apagada (micro bajo la chaqueta: casi sin 2,8–9 kHz). Cada segmento se acerca al timbre de la voz ya aprobada del vídeo 1 de Habita, con un tope de ±9 dB por banda.
Uso (desde video-004_material-v4): python3 02_recursos/audio/voz_v003.py → 03_escenas/reel/assets/audio/voz_v003.wav"""
import json, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, welch, firwin2, fftconvolve
SR = 48000; A = "02_recursos/audio/"; E = json.load(open("edl.json"))["segmentos"]; REF = "../video-005_video01-tomas-color/03_escenas/reel/assets/audio/voz.wav"; OUT = "03_escenas/reel/assets/audio/voz_v003.wav"
HP = butter(4, 450, "high", fs=SR, output="sos"); DET = .07
C = np.array([105, 163, 245, 367, 560, 880, 1400, 2250, 3430, 5200, 7900, 11500, 16500]); BB = [(80, 130), (130, 200), (200, 300), (300, 450), (450, 700), (700, 1100), (1100, 1800), (1800, 2800), (2800, 4200), (4200, 6500), (6500, 9500), (9500, 14000), (14000, 20000)]
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode())[-1])
def bandas(x):
    n = 2048; e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)]); y = np.concatenate([x[i * n:(i + 1) * n] for i in np.where(e > e.max() * .12)[0]]); f, p = welch(y, SR, nperseg=4096)
    return np.array([10 * np.log10(p[(f >= a) & (f < b)].sum()) for a, b in BB]) - 10 * np.log10(p[(f >= 200) & (f < 4200)].sum())
r, sr = sf.read(REF, dtype="float32"); r = r.mean(1) if r.ndim > 1 else r; T = bandas(r); print("ref ", *[f"{v:5.1f}" for v in T])
out = np.zeros(int(round(sum(s["duracion"] for s in E) * SR)), np.float32)
for s in E:
    k = s["seg"]; y = sf.read(f"{A}limpia/seg{k:02d}.wav", dtype="float32")[0]; x = sf.read(f"{A}v3_seg{k:02d}.wav", dtype="float32")[0]; z = y + DET * sosfiltfilt(HP, x - y).astype(np.float32)
    g = np.clip((T - bandas(z)) * .85, -5, 9); g[0] = min(g[0], 0); g[-1] = min(g[-1], g[-2]); h = firwin2(2047, np.r_[0, 60, C, SR / 2] / (SR / 2), 10 ** (np.r_[-30, g[0] - 3, g, g[-1]] / 20)); z = fftconvolve(z, h, "same").astype(np.float32)
    z = ff(z * 10 ** ((-20 - lufs(z)) / 20), "highpass=f=85,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-24dB:ratio=2.3:attack=8:release=140:knee=6"); z = ff(z * 10 ** ((-19 - lufs(z)) / 20), "alimiter=limit=0.55:attack=4:release=60:level=false")
    n = min(len(z), int(s["duracion"] * SR)); z = z[:n]; f = int(.015 * SR); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f); a = int(round(s["inicio"] * SR)); out[a:a + n] += z[:len(out) - a]; print("seg", k, "EQ", *[f"{v:4.1f}" for v in g], "→", *[f"{v:5.1f}" for v in bandas(z)][7:11])
sf.write(OUT, np.stack([out, out], 1), SR, subtype="PCM_24"); print("ok", len(out) / SR)
