"""v004 · Limpia solo la voz en off (segmento 4, 0:08–0:14), grabada con el móvil y con viento en el micrófono.
1) reconstruye las 4 crestas que llegaron al tope; 2) quita el grave del viento (< 110 Hz, por debajo de la voz); 3) red DPDFNet-8 48 kHz (Ceva, Apache 2.0): solo atenúa lo que no es voz.
Requiere: pip install dpdfnet. Uso (desde video-005_prestaclick): python3 02_recursos/audio/limpiar_v004.py  → limpia/seg04_v004.wav y limpia/seg04_v004_detalle.wav"""
import numpy as np, soundfile as sf, dpdfnet
from scipy.interpolate import CubicSpline
from scipy.signal import butter, sosfiltfilt
A = "02_recursos/audio/"; x, sr = sf.read(A + "seg04_T4V5off.wav", dtype="float32"); x = x.mean(1)
y = x.astype(np.float64).copy(); i = np.where(np.abs(x) > .95)[0]; G = np.split(i, np.where(np.diff(i) > 60)[0] + 1); mal = np.zeros(len(x), bool)
for g in G: mal[g[0] - 1:g[-1] + 2] = True
for g in G:
    a, b = g[0] - 1, g[-1] + 1; v = np.r_[a - 10:a - 1, b + 2:b + 11]; v = v[~mal[v]]; c = CubicSpline(v, y[v])(np.arange(a, b + 1)); s = np.sign(y[g[0]]); y[a:b + 1] = s * np.clip(np.maximum(s * c, s * y[a:b + 1]), 0, 1.5)
z = sosfiltfilt(butter(4, 110, "high", fs=sr, output="sos"), y).astype(np.float32)
p = np.concatenate([z[:sr][::-1], z, z[-sr // 2:][::-1]]); r = np.asarray(dpdfnet.enhance(p, sr, model="dpdfnet8_48khz_hr")).reshape(-1)[sr:sr + len(z)]
sf.write(A + "limpia/seg04_v004.wav", r, sr, subtype="FLOAT"); sf.write(A + "limpia/seg04_v004_detalle.wav", z, sr, subtype="FLOAT"); print("ok", len(G), "crestas")
