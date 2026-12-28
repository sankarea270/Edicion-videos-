"""Fotos «malas» del usuario (28-12-2026) al formato 4:5 de la tarjeta: se recortan los márgenes blancos y, en la fachada, quedan fuera el coche con matrícula y los rótulos ajenos.
Sin filtros de color. Uso (desde la carpeta del proyecto): python3 02_recursos/imagenes/fotos_v004.py"""
import cv2
A, S = "02_recursos/imagenes/usuario_v004/foto-mal-", "03_escenas/reel/assets/img/mal"
for k, (x, y, w) in {1: (430, 0, 752), 2: (340, 0, 752), 3: (519, 88, 634)}.items():
    f = cv2.imread(f"{A}{k}.png")[y:y + int(w * 1.25), x:x + w]; f = cv2.resize(f, (1120, 1400), interpolation=cv2.INTER_LANCZOS4)
    f = cv2.addWeighted(f, 1.35, cv2.GaussianBlur(f, (0, 0), 1.8), -.35, 0); cv2.imwrite(f"{S}{k}.jpg", f, [1, 93])
