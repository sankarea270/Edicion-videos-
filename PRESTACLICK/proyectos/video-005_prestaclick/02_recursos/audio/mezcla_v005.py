"""v005 · La voz en off (0:08–0:14, solo audio) suena como una toma más: parte de la v002/v004.
- Volumen: igualado al de las tomas de cámara con sonoridad momentánea (la v004 quedó 3 dB por debajo) y +0,7 dB; misma densidad (compresión algo mayor).
- Unión: ambiente de plaza continuo por debajo (ruido con el espectro medido en las pausas de las propias tomas, sin el grave del viento) y fundidos en las uniones, para que no haya huecos de silencio.
- Ritmo: «y sin complicaciones innecesarias» entra 0,10 s después (corte en un silencio): la pausa con la toma siguiente pasa de 0,47 a 0,33 s, como en las demás.
- Sincronía: la voz de las tomas de cámara se adelanta 24,94 ms (retraso del filtro de voz.py); efectos en los tiempos nuevos de construir_v005.py.
Música, efectos y resto: los de la v002. Uso (desde video-005_prestaclick): python3 02_recursos/audio/mezcla_v005.py"""
import pathlib, re, subprocess, json, numpy as np, soundfile as sf
from scipy.signal import welch, firwin2, fftconvolve, butter, sosfiltfilt
src = pathlib.Path("02_recursos/audio/mezcla_v002.py").read_text().split("mix = voz + mus + sfx")[0]
for a, b in [('(4, 1.24, "on", 1056, 0.44), (4, 1.70, "pk", 2857, 0.15), (4, 1.72, "on", 221, 0.45)', '(4, 1.08, "on", 1056, 0.28), (4, 1.35, "pk", 2857, 0.15), (4, 1.37, "on", 221, 0.45)'),
             ('(4, 2.90, "on", 931, 1.0), (4, 3.66, "pk", 2600, 0.3, 0.25), (4, 4.10, "on", 1124, 0.15), (4, 4.90, "on", 2388, 0.45)', '(4, 2.68, "on", 931, 1.0), (4, 3.37, "pk", 2600, 0.3, 0.25), (4, 3.93, "on", 1124, 0.15), (4, 5.00, "on", 2388, 0.45)'),
             ('(4, 5.80, "pk", 2653, 0.4, 0.35), (4, 5.92, "on", 952, 0.7)', '(4, 5.88, "pk", 2653, 0.4, 0.35), (4, 5.96, "on", 952, 0.7)'), ('(6, 3.04, "on", 2544, 0.5)', '(6, 2.88, "on", 2544, 0.5)')]: assert src.count(a) == 1, a; src = src.replace(a, b)
exec(src)      # deja voz, mus, sfx, n, SR, S, db, kint, KB1… de la v002, con los efectos en su sitio nuevo
OUT, DET, MAS, EFECTOS, AMB = "03_escenas/reel/assets/audio/mezcla_v005.wav", .10, .7, -1.5, -40.5; a0, b0 = int(round(S[4] * SR)), int(round(S[5] * SR)); LAT = 1197
def ff(x, af, ch=1): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", str(ch), "-i", "-", "-af", af, "-ar", "48000", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def momentanea(x):      # media entre la mediana y el percentil 90 de la sonoridad en ventanas de 0,4 s
    y = lfilter(KB2, KA2, lfilter(KB1, KA1, x)); w, h = int(.4 * SR), int(.05 * SR); m = np.array([-.691 + 3.01 + 10 * np.log10((y[i:i + w] ** 2).mean() + 1e-12) for i in range(0, len(y) - w, h)]); return (np.median(m) + np.percentile(m, 90)) / 2
B = np.array([110, 200, 315, 500, 800, 1250, 2000, 3150, 4500, 6300, 9000, 14000])
def timbre(x):
    w = int(.03 * SR); m = len(x) // w; q = x[:m * w].reshape(m, w); r = (q ** 2).mean(1); f, p = welch(q[r > np.percentile(r, 45)].reshape(-1), SR, nperseg=4096); k = (f > 400) & (f < 2000)
    return np.array([10 * np.log10(p[(f >= u / 1.26) & (f < u * 1.26)].mean() + 1e-14) for u in B]) - 10 * np.log10(p[k].mean())
cam = voz.mean(1); cam = np.r_[cam[LAT:], np.zeros(LAT, np.float32)].astype(np.float32); tramos = [(S[1], S[2]), (S[2], S[3]), (S[3], S[4]), (S[5], S[6]), (S[6], S[6] + 3.7)]; T = [cam[int(u * SR):int(v * SR)] for u, v in tramos]
# golpe de viento del arranque de la toma 5, antes de «Y lo»: fuera el grave y vuelta gradual al sonido completo
i, m = b0, int(.20 * SR); hp = sosfiltfilt(butter(3, 230, "high", fs=SR, output="sos"), cam[i - 2400:i + m + 4800])[2400:2400 + m]; q = np.clip((np.arange(m) / SR - .09) / .10, 0, 1); cam[i:i + m] = (hp * (1 - q) + cam[i:i + m] * q).astype(np.float32)
# voz en off
r = sf.read("02_recursos/audio/limpia/seg04_v004.wav", dtype="float32")[0]; d = sf.read("02_recursos/audio/limpia/seg04_v004_detalle.wav", dtype="float32")[0]
z = r + DET * sosfiltfilt(butter(4, 600, "high", fs=SR, output="sos"), d - r).astype(np.float32); z = z[:b0 - a0]
g = np.clip(np.mean([timbre(T[k]) for k in (0, 2, 3)], 0) - timbre(z), -5, 6); g[0] = min(g[0], -2); g[1] = min(g[1], 1); g = np.convolve(np.pad(g, 1, "edge"), [.2, .6, .2], "valid")
z = fftconvolve(z, firwin2(4097, np.r_[0, 60, B, 18000, 24000] / 24000, 10 ** (np.r_[-30, -18, g, g[-1] - 6, -30] / 20)), "same").astype(np.float32)
z = ff(z * db(-20 - kint(np.stack([z, z], 1))), "deesser=i=0.3:m=0.45:f=0.5,acompressor=threshold=-27dB:ratio=3:attack=8:release=140:knee=6")
c, dt, k = int(4.6315 * SR), int(.10 * SR), int(.008 * SR); q = np.zeros(len(z), np.float32); u = z[:c].copy(); u[-k:] *= np.linspace(1, 0, k); q[:c] += u; v = z[c:len(z) - dt].copy(); v[:k] *= np.linspace(0, 1, k); q[c + dt:] += v; z = q      # la última frase entra 0,10 s después
ref = np.mean([momentanea(x) for x in T])
for _ in range(3): z *= db(ref + MAS - momentanea(z)); z = ff(z, "alimiter=limit=0.86:attack=4:release=60:level=false")
z = np.r_[z[573:], np.zeros(573, np.float32)]      # 11,94 ms de retraso del limitador
k = int(.02 * SR); z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); vz = cam.copy(); vz[a0:b0] = 0
# ambiente de plaza: espectro de las pausas de las tomas de cámara
P = [cam[int(u * SR):int(v * SR)] for u, v in ((2.62, 2.77), (5.76, 5.90), (7.85, 7.90), (20.52, 20.66), (23.15, 23.32))]; pp = np.exp(np.mean([np.log(welch(x, SR, nperseg=1024)[1] + 1e-14) for x in P], 0)); fr = np.linspace(0, 24000, len(pp)); pp = np.convolve(np.pad(pp, 2, "edge"), np.ones(5) / 5, "valid")
R = np.random.default_rng(5); h = firwin2(2049, fr / 24000, np.sqrt(pp / pp.max())); amb = fftconvolve(R.standard_normal(n), h, "same"); amb = sosfiltfilt(butter(3, 140, "high", fs=SR, output="sos"), amb); amb = .55 * amb + .45 * sosfiltfilt(butter(2, 1500, "low", fs=SR, output="sos"), amb); on = fftconvolve(R.standard_normal(n // 4800 + 40), np.hanning(12) / 6, "same")[:n // 4800 + 2]; on = np.interp(np.arange(n) / 4800, np.arange(len(on)), on / on.std()); amb = amb / amb.std() * db(AMB) * db(1.2 * np.clip(on, -2, 2))
e = np.zeros(n); e[a0 - int(.12 * SR):b0 + int(.10 * SR)] = 1
for s in (S[2], S[3], S[6]): i = int(s * SR); e[i - int(.07 * SR):i + int(.04 * SR)] = 1      # tapa el hueco mínimo de las otras uniones
w = int(.10 * SR); e = np.convolve(e, np.hanning(w) / np.hanning(w).sum(), "same"); vz = vz + (amb * e).astype(np.float32); vz[a0:a0 + len(z)] += z; vz = np.stack([vz, vz], 1)
e = np.ones(n, np.float32); e[a0:b0] = db(EFECTOS); w = int(.06 * SR); e = np.convolve(np.pad(e, w, "edge"), np.hanning(w) / np.hanning(w).sum(), "same")[w:-w].astype(np.float32)
mix = vz + mus + sfx * e[:, None]; mix[:int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))[:, None]
o = ff(mix, "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000", 2).reshape(-1, 2)[:n]
sf.write(OUT, o, SR, subtype="PCM_16"); sf.write("02_recursos/audio/limpia/bus_voz_v005.wav", vz, SR, subtype="FLOAT"); json.dump([{"t": t, "tipo": kk, "archivo": f"mixkit_{i}"} for t, kk, i, _, _ in EV], open(A / "efectos_v005.json", "w"), indent=1, ensure_ascii=False)
print("sonoridad momentánea:", "cámara", [round(momentanea(x), 1) for x in T], "off %.1f" % momentanea(vz[a0:b0, 0]), "| pico voz off %.2f" % np.abs(z).max(), "| mezcla pico %.2f" % np.abs(o).max(), "| limitador, dB máx en el tramo %.1f" % (20 * np.log10(np.abs(mix[a0:b0]).max() / np.abs(o[a0:b0]).max())))
