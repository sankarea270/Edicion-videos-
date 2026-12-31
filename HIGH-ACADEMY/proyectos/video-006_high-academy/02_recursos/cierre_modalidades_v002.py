"""Imagen de cierre con las tres modalidades (la mandó el cliente el 31-12-2026: `MARCA/cierre/cierre-high-academy_modalidades_original.webp`, 941×1672, comprimida). Aquí se rehace a 2250×4000 con la misma distribución:
- logo, «CICLO VERANO 2027», grupos, inicio (04 de enero) y WhatsApp: los del cierre oficial, bajando los dos últimos a donde están en la imagen del cliente;
- «Reforzamiento (1ero, 2do y 3ero)», «Primera opción (4to y 5to)» y «Ordinario»: las letras de su imagen, ampliadas y con el borde afinado.
Uso (desde video-006_high-academy): python3 02_recursos/cierre_modalidades_v002.py → MARCA/cierre/cierre-high-academy_modalidades.png"""
import pathlib, numpy as np, cv2
M = pathlib.Path("../../MARCA/cierre"); O = cv2.imread(str(M / "cierre-high-academy.png")).astype(np.float32); U = cv2.imread(str(M / "cierre-high-academy_modalidades_original.webp")).astype(np.float32); H, W = O.shape[:2]; K = W / 1080
px = lambda v: int(round(v * K)); suave = lambda x: x * x * (3 - 2 * x)
# 1 · papel limpio donde estaban la fecha y el teléfono: tono de alrededor + grano del propio papel (tomado de más abajo)
y0, y1, x0, x1 = px(1140), px(1320), px(280), px(800); Z = O[y0:y1, x0:x1].copy(); m = (Z.min(2) < 236).astype(np.uint8); m = cv2.dilate(m, np.ones((27, 27), np.uint8))
q = cv2.inpaint(cv2.resize(Z, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA).round().astype(np.uint8), cv2.resize(m, None, fx=.25, fy=.25, interpolation=cv2.INTER_NEAREST) * 255, 9, cv2.INPAINT_TELEA)
q = cv2.GaussianBlur(cv2.resize(q, (Z.shape[1], Z.shape[0]), interpolation=cv2.INTER_CUBIC).astype(np.float32), (0, 0), 5); g = O[y0 + px(260):y1 + px(260), x0:x1]; g = g - cv2.GaussianBlur(g, (0, 0), 6); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.5)[..., None]; F = O.copy(); F[y0:y1, x0:x1] = Z * (1 - a) + (q + g) * a
# 2 · fecha y teléfono, a su sitio nuevo (tinta multiplicada sobre el papel)
def baja(a, b, dy):
    a, b, d = px(a), px(b), px(dy); z = O[a:b, x0:x1]; t = np.clip(z / np.maximum(cv2.GaussianBlur(F[a:b, x0:x1], (0, 0), 3), 1), 0, 1); t = np.where(z.min(2, keepdims=True) > 238, 1, t); F[a + d:b + d, x0:x1] *= t
baja(1158, 1204, 166.4); baja(1226, 1300, 169.4)
# 3 · las tres modalidades: letras de la imagen del cliente
k = W / U.shape[1]; dy = 2.6 * K; a, b = 940, 1100; G = U[a:b].min(2); fo = cv2.GaussianBlur(cv2.dilate(G, np.ones((25, 25))), (0, 0), 6); T = np.clip(1 - G / fo, 0, 1)
E = cv2.warpAffine(T, np.float32([[k * 2, 0, k - .5], [0, k * 2, k - .5]]), (W * 2, int((b - a) * k * 2)), flags=cv2.INTER_LANCZOS4); E = cv2.GaussianBlur(E, (0, 0), 1.6); E = suave(np.clip((E - .30) / .40, 0, 1)); E = cv2.resize(E, (W, E.shape[0] // 2), interpolation=cv2.INTER_AREA)[..., None]
y = int(round(a * k + dy)); F[y:y + len(E)] = F[y:y + len(E)] * (1 - E) + np.float32([26, 26, 26]) * E
cv2.imwrite(str(M / "cierre-high-academy_modalidades.png"), F.round().clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok", F.shape)
