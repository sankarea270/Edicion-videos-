"""Fotos reales para las tarjetas del vídeo 4 (v005). Recorta a la proporción de la tarjeta (760×496), sin placas ni letreros, y nivela solo la luz de cada foto.
Uso (desde proyectos/video-004_material-v4): python3 02_recursos/imagenes/tarjetas_v005/preparar_v005.py"""
import cv2, numpy as np, pathlib
A = pathlib.Path(__file__).parent; O = A / "originales"; U = A / "../../../../video-005_video01-tomas-color/02_recursos/imagenes/usuario_v004"; D = A / "../../../03_escenas/reel/assets/img/fotos"
F = {  # nombre: (archivo, x0, x1, y0) en fracción del original; el alto sale de la proporción
    "sansebastian": (O / "habita_san-sebastian_fachada.jpg", 0, 1, .0), "ollanta_casa": (O / "habita_ollantaytambo_casa.jpg", .32, 1, .392), "ollanta_lote": (O / "habita_ollantaytambo_lote.jpg", 0, 1, .15),
    "chinchero": (O / "habita_chinchero_terreno.jpg", .06, .9, .1), "dormitorio": (O / "habita_san-sebastian_dormitorio.webp", 0, 1, .0), "terraza": (O / "habita_san-sebastian_terraza.webp", .04, .97, .03),
    "calle_cusco": (U / "foto-mal-2.png", .197, .76, .16), "casa_blanca": (U / "foto-mal-3.png", .312, .688, .13),
    "edificio": (O / "pexels_37590558.jpg", 0, 1, .09), "casa_teja": (O / "pexels_33832110.jpg", 0, 1, .2), "casa_larga": (O / "pexels_16357631.jpg", .12, 1, .23), "condominio": (O / "pexels_17238410.jpg", .3, 1, .37),
    "valle": (O / "pexels_29142946.jpg", 0, 1, .56), "edificio2": (O / "pexels_17639684.jpg", 0, 1, .24), "balcon": (O / "pexels_13371170.jpg", 0, 1, .25)}
R = 760 / 496
for n, (f, a, b, y) in F.items():
    i = cv2.imread(str(f)); h, w = i.shape[:2]; x0, x1 = int(a * w), int(b * w); hh = int((x1 - x0) / R); y0 = min(int(y * h), h - hh); c = i[y0:y0 + hh, x0:x1]
    c = cv2.resize(c, (760, 496), interpolation=cv2.INTER_AREA if c.shape[1] > 760 else cv2.INTER_LANCZOS4).astype(np.float32)
    lo, hi = np.percentile(c, 1), np.percentile(c, 99); n1 = np.clip((c - lo) / (hi - lo), 0, 1); m = n1.mean(); n1 = n1 ** (np.log(.5) / np.log(m) if m < .5 else 1); c = c / 255 * .45 + n1 * .55
    g = c.mean(2, keepdims=True); c = np.clip(g + (c - g) * 1.1, 0, 1); cv2.imwrite(str(D / f"{n}.jpg"), (c * 255).astype(np.uint8), [1, 93])
