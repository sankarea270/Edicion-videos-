"""v004 · Parte de la v002 aprobada por el usuario y corrige SOLO el audio de la voz en off (0:08–0:14): voz limpia (limpiar_v004.py), timbre y nivel igualados al resto de la voz de la v002.
Música, efectos y tiempos de la v002; en ese tramo los efectos bajan 3 dB para despejar la voz. Fuera del tramo, la mezcla es la de la v002 muestra a muestra.
Uso (desde video-005_prestaclick): python3 02_recursos/audio/mezcla_v004.py"""
import pathlib, re, subprocess, numpy as np, soundfile as sf
from scipy.signal import welch, firwin2, fftconvolve, butter, sosfiltfilt
src = pathlib.Path("02_recursos/audio/mezcla_v002.py").read_text().split("mix = voz + mus + sfx")[0]; exec(src)      # deja voz, mus, sfx, n, SR, S, db, kint de la v002
OUT = "03_escenas/reel/assets/audio/mezcla_v004.wav"; DET, NIVEL, EFECTOS = .10, -14.9, -3.0; I, F = S[4], S[5]; a0, b0 = int(round(I * SR)), int(round(F * SR))
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", af, "-ar", "48000", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def lufs(x): return kint(np.stack([x, x], 1))
B = np.array([110, 200, 315, 500, 800, 1250, 2000, 3150, 4500, 6300, 9000, 14000])
def timbre(x):      # espectro medio de los tramos con voz, por bandas, referido a 400–2000 Hz
    w = int(.03 * SR); m = len(x) // w; q = x[:m * w].reshape(m, w); r = (q ** 2).mean(1); f, p = welch(q[r > np.percentile(r, 45)].reshape(-1), SR, nperseg=4096); k = (f > 400) & (f < 2000)
    return np.array([10 * np.log10(p[(f >= u / 1.26) & (f < u * 1.26)].mean() + 1e-14) for u in B]) - 10 * np.log10(p[k].mean())
m0 = voz.mean(1); ref = np.mean([timbre(m0[int(u * SR):int(v * SR)]) for u, v in ((S[1], S[2]), (S[3], S[4]), (S[5], S[6]))], 0)
r = sf.read("02_recursos/audio/limpia/seg04_v004.wav", dtype="float32")[0]; d = sf.read("02_recursos/audio/limpia/seg04_v004_detalle.wav", dtype="float32")[0]
z = r + DET * sosfiltfilt(butter(4, 600, "high", fs=SR, output="sos"), d - r).astype(np.float32); z = z[:b0 - a0]
g = np.clip(ref - timbre(z), -5, 6); g[0] = min(g[0], -2); g[1] = min(g[1], 1); g = np.convolve(np.pad(g, 1, "edge"), [.2, .6, .2], "valid"); print("timbre, dB por banda", dict(zip(B.tolist(), g.round(1).tolist())))
fx = np.r_[0, 60, B, 18000, 24000]; gx = np.r_[-30, -18, g, g[-1] - 6, -30]; h = firwin2(4097, fx / 24000, 10 ** (gx / 20)); z = fftconvolve(z, h, "same").astype(np.float32)
z = ff(z * db(-20 - lufs(z)), "deesser=i=0.3:m=0.45:f=0.5,acompressor=threshold=-24dB:ratio=2.2:attack=10:release=160:knee=6"); z *= db(NIVEL - lufs(z)); z = ff(z, "alimiter=limit=0.75:attack=4:release=60:level=false"); z *= db(NIVEL - lufs(z))
k = int(.015 * SR); z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); vz = voz.copy(); vz[a0:b0] = 0; vz[a0:a0 + len(z)] = z[:, None]
e = np.ones(n, np.float32); e[a0:b0] = db(EFECTOS); w = int(.06 * SR); e = np.convolve(np.pad(e, w, "edge"), np.hanning(w) / np.hanning(w).sum(), "same")[w:-w].astype(np.float32); fx2 = sfx * e[:, None]
mix = vz + mus + fx2; mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
o = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000", "-f", "f32le", "-"], input=mix.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
o = np.frombuffer(o, np.float32).reshape(-1, 2); v2 = sf.read("03_escenas/reel/assets/audio/mezcla_v002.wav", dtype="float32")[0]; L = min(len(o), len(v2)); o, v2 = o[:L], v2[:L]
p = np.zeros(L, np.float32); c = int(.04 * SR); u, v = a0 - int(.1 * SR), b0 + int(.02 * SR); p[u:v] = 1; p[u:u + c] = np.linspace(0, 1, c); p[v - c:v] = np.linspace(1, 0, c); f = v2 * (1 - p[:, None]) + o * p[:, None]
sf.write(OUT, f, SR, subtype="PCM_16"); sf.write("02_recursos/audio/limpia/voz_off_v004.wav", z, SR, subtype="FLOAT")
print("ok", OUT, round(L / SR, 3), "s; voz en off %.1f LUFS, pico %.2f; mezcla del tramo pico %.2f" % (lufs(z), np.abs(z).max(), np.abs(f[a0:b0]).max()))
