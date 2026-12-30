"""Borra de las fotos de la casa el teléfono ajeno del cartel «Casa en venta» y el número de la calle: en un anuncio de Habita solo salen los números de Habita.
Deja el cartel «CASA EN VENTA» tal como está. Se aplicó una vez sobre las copias de 02_recursos/imagenes (los originales siguen en habita.pe).
Uso (desde video-006_material-v6): python3 02_recursos/borrar_numeros_v001.py <carpeta con los originales>"""
import cv2, sys, numpy as np
A, O = sys.argv[1].rstrip("/") + "/", "02_recursos/imagenes/"
def franja(i, q, s):      # la franja roja se repinta lisa, con su propio tono de arriba abajo
    q = np.float32(q); m = np.zeros(i.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(q * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), .45 * s).astype(np.float32)[..., None] / 255
    z = i[m[..., 0] > .8].astype(np.float32); r = np.median(z[(z[:, 2] - z[:, 1]) > np.percentile(z[:, 2] - z[:, 1], 70)], 0); g = np.random.default_rng(1).normal(0, 2.2, i.shape[:2])[..., None]; return np.clip(i * (1 - m) + (r + cv2.GaussianBlur(g.astype(np.float32), (0, 0), .8)[..., None]) * m, 0, 255).astype(np.uint8)
def placa(i, x, y, w, h, s):   # el muro se rellena columna a columna, del tono de arriba al de abajo de la placa
    n = 4 * s; a = cv2.GaussianBlur(i[y - n:y, x:x + w].astype(np.float32).mean(0)[None], (0, 0), 1.2 * s); b = cv2.GaussianBlur(i[y + h:y + h + n, x:x + w].astype(np.float32).mean(0)[None], (0, 0), 1.2 * s)
    t = np.linspace(0, 1, h)[:, None, None]; r = a * (1 - t) + b * t + cv2.GaussianBlur(np.random.default_rng(2).normal(0, 2, (h, w)).astype(np.float32), (0, 0), .8 * s)[..., None]
    m = np.zeros((h, w), np.float32); m[2 * s:-2 * s, 2 * s:-2 * s] = 1; m = cv2.GaussianBlur(m, (0, 0), 1 * s)[..., None]; o = i.copy(); o[y:y + h, x:x + w] = np.clip(o[y:y + h, x:x + w] * (1 - m) + r * m, 0, 255); return o
Q = [(723, 99), (751, 122.5), (777.5, 144), (777.5, 159.5), (751, 134), (723, 109.5)]
d = cv2.imread(A + "1574358954.jpg"); d = placa(franja(d, Q, 1), 604, 405, 28, 42, 1); cv2.imwrite(O + "1574358954.jpg", d, [1, 96])
n = cv2.imread(A + "noche_al.png"); n = placa(franja(n, [(x + .8, y + 1.6) for x, y in Q[:3]] + [(778, 164), (751.5, 138), (723.5, 111.5)], 1), 603, 408, 28, 52, 1); cv2.imwrite(O + "noche_al.png", n)
m = cv2.imread(A + "movil_habita-pe.jpg"); k = 1.875; m = placa(franja(m, [((x - 288) * k, 2964 + y * k) for x, y in Q], 1.9), int((604 - 288) * k), int(2964 + 405 * k), 52, 80, 2); cv2.imwrite(O + "web/movil_habita-pe.jpg", m, [1, 95])
e = cv2.imread(A + "escritorio_habita-pe.jpg"); e = placa(e, 1336, 1324, 56, 48, 2); cv2.imwrite(O + "web/escritorio_habita-pe.jpg", e, [1, 95]); print("ok")
