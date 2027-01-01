"""Recorrido de la demo de Ladera para el móvil 3D: cuatro momentos (grano, cafetal, tueste, taza) con tiempo para verse, a partir de la grabación (barra.py → lad_s).
Interpola con flujo óptico y funde entre momentos. Uso: python3 ladera_montaje.py <lad_s> <salida> — 69 fotogramas"""
import cv2, numpy as np, sys, os
E, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); C = {}
def L(i):
    if i not in C: C[i] = cv2.imread(f"{E}/{i:04d}.jpg")
    return C[i]
def en(x):   # fotograma en la posición decimal x
    i = int(x); t = x - i
    if t < .02: return L(i).astype(np.float32)
    a, b = L(i), L(i + 1); ga, gb = [cv2.resize(cv2.cvtColor(v, cv2.COLOR_BGR2GRAY), None, fx=.5, fy=.5) for v in (a, b)]
    f, g = [cv2.resize(D.calc(p, q, None), (a.shape[1], a.shape[0])) * 2 for p, q in ((ga, gb), (gb, ga))]; y, z = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); z, y = z, y
    w = lambda m, v, k: cv2.remap(m, z + k * v[..., 0], y + k * v[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    o = w(a, g, t) * (1 - t) + w(b, f, 1 - t) * t; r = np.arange(a.shape[0], dtype=np.float32); s = lambda c: np.clip((r - c) / 60 + .5, 0, 1)
    m = (s(620) if x > 60 else s(230) * (1 - s(1160)))[:, None, None]; o = o * m + (a.astype(np.float32) * (1 - t) + b * t) * (1 - m); return o   # cabecera y textos: fundido sin deformar
T = [(0, 20, 6, 18), (17, 38, 34, 40), (35, 52, 45.9, 49.6), (49, 69, 75, 83)]   # (desde, hasta, posición inicial, final) en la grabación; se solapan 3 fotogramas
for k in range(69):
    p = [(a, z, en(u + (v - u) * (k - a) / (z - 1 - a))) for a, z, u, v in T if a <= k < z]; o = p[0][2]
    if len(p) > 1: t = (k - p[1][0] + 1) / 4; o = o * (1 - t) + p[1][2] * t
    cv2.imwrite(f"{O}/{k:04d}.jpg", np.clip(o, 0, 255).astype(np.uint8), [1, 96])
print(len(os.listdir(O)))
