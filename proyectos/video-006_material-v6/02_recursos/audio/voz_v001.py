"""Voz del vídeo 6 v001: las 8 tomas (T4 y T7 en off) suenan como una sola grabación.
- Voz limpia (limpiar_v001.py) + un poco del detalle original, timbre igualado toma a toma hacia el mismo objetivo, misma compresión.
- Todas las tomas, las de cámara y las de off, a la misma sonoridad momentánea (la medida es siempre la misma), y un ambiente de plaza continuo y muy bajo por debajo: así no hay huecos de silencio en las uniones.
Uso (desde video-006_material-v6): python3 02_recursos/audio/voz_v001.py → 03_escenas/reel/assets/audio/voz_v001.wav"""
import json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, welch, firwin2, fftconvolve, lfilter
SR = 48000; A = "02_recursos/audio/"; J = json.load(open("edl.json")); OUT = "03_escenas/reel/assets/audio/voz_v001.wav"; HP = butter(4, 500, "high", fs=SR, output="sos"); DET, NIVEL, AMB = .07, -13.0, -43.0
C = np.array([105, 163, 245, 367, 560, 880, 1400, 2250, 3430, 5200, 7900, 11500, 16500]); BB = [(80, 130), (130, 200), (200, 300), (300, 450), (450, 700), (700, 1100), (1100, 1800), (1800, 2800), (2800, 4200), (4200, 6500), (6500, 9500), (9500, 14000), (14000, 20000)]
T = np.array([-40, -21, -9, -8.5, -4.6, -7, -10.5, -12, -14.5, -18.5, -19.5, -24, -38.]); MIN = np.array([-6, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4, -4.]); MAX = np.array([0, 3, 3, 3, 3, 3, 4, 5, 9, 12, 12, 10, 5.])
K1, K2 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1., -1.69065929318241, .73248077421585]), ([1., -2., 1.], [1., -1.99004745483398, .99007225036621])
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def mom(x, w=.4):      # media de la mediana y el percentil 90 de la sonoridad momentánea (mono)
    y = lfilter(*K2, lfilter(*K1, x)); w, h = int(w * SR), int(.05 * SR); m = np.array([-.691 + 10 * np.log10((y[i:i + w] ** 2).mean() + 1e-12) for i in range(0, max(1, len(y) - w), h)]); return (np.median(m) + np.percentile(m, 90)) / 2
def bandas(x):
    n = 2048; e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, n)]); y = np.concatenate([x[i * n:(i + 1) * n] for i in np.where(e > e.max() * .12)[0]]); f, p = welch(y, SR, nperseg=4096)
    return np.array([10 * np.log10(p[(f >= a) & (f < b)].sum() + 1e-14) for a, b in BB]) - 10 * np.log10(p[(f >= 200) & (f < 4200)].sum())
db = lambda x: 10 ** (x / 20); n = int(J["cierre"] / 30 * SR); out = np.zeros(n, np.float32); ruido = []
for s in J["segmentos"]:
    k = s["seg"]; y = sf.read(f"{A}limpia/{s['toma']}.wav", dtype="float32")[0]; x = sf.read(f"{A}{s['toma']}_48k.wav", dtype="float32")[0]; a, b = s["voz"]; r = (x - y)[int(a * SR):int(b * SR)]; ruido.append(welch(r, SR, nperseg=2048)[1]); z = y + DET * sosfiltfilt(HP, x - y).astype(np.float32); z = z[int(a * SR):int(b * SR)]
    for _ in range(3): g = np.clip((T - bandas(z)) * .9, MIN, MAX) if _ == 0 else np.clip(g + (T - bandas(w)) * .5, MIN, MAX); h = firwin2(2047, np.r_[0, 60, C, SR / 2] / (SR / 2), 10 ** (np.r_[-30, g[0] - 3, g, g[-1] - 4] / 20)); w = fftconvolve(z, h, "same").astype(np.float32)
    z = ff(w * db(-20 - mom(w)), "highpass=f=95,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=-25dB:ratio=2.8:attack=8:release=140:knee=6")
    for _ in range(2): z *= db(NIVEL - mom(z)); z = ff(z, "alimiter=limit=0.9:attack=4:release=60:level=false:latency=1")
    m = min(len(z), int((b - a) * SR)); z = z[:m]; f = int(.03 * SR); z[:f] *= np.linspace(0, 1, f); f = int(.06 * SR); z[-f:] *= np.linspace(1, 0, f); i = int(round((a + s["desfase"] / 30) * SR)); out[i:i + m] += z[:max(0, n - i)][:m]
    print("seg", k, "off" if s["off"] else "   ", "EQ", *[f"{v:5.1f}" for v in g], "| momentánea %.1f pico %.2f" % (mom(z), np.abs(z).max()))
# ambiente continuo: ruido con el espectro medio de la plaza que se quitó en la limpieza, sin retumbe
p = np.exp(np.mean([np.log(v + 1e-14) for v in ruido], 0)); R = np.random.default_rng(6); h = firwin2(2049, np.linspace(0, 1, len(p)), np.sqrt(p / p.max())); am = sosfiltfilt(butter(3, 160, "high", fs=SR, output="sos"), fftconvolve(R.standard_normal(n), h, "same")); am = am / am.std() * db(AMB)
v = np.interp(np.arange(n) / SR, np.arange(0, n / SR + 1, .7), 1.2 * R.standard_normal(int(n / SR / .7) + 2)); q = int(.3 * SR); am *= db(np.clip(v, -2.5, 2.5)); am[:q] *= np.linspace(0, 1, q); am[-q:] *= np.linspace(1, 0, q); out += am.astype(np.float32)
sf.write(OUT, np.stack([out, out], 1), SR, subtype="FLOAT"); print("ok", len(out) / SR)
