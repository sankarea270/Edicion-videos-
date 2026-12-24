"""Imagen de cierre con la fecha corregida: «INICIO: 03 DE ENERO» (confirmado por el cliente el 24-12-2026; la original decía 04). La original no se toca.
Solo cambia una cifra: se borra el «4» rellenando con la textura del papel y se dibuja el «3» con la misma letra (Archivo, licencia OFL, ancho 112, grosor 900).
Uso (desde la carpeta del proyecto): python3 02_recursos/cierre_fecha.py   (necesita fonttools, brotli y opencv)"""
import io, pathlib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
M = pathlib.Path("../../MARCA/cierre"); im = np.asarray(Image.open(M / "cierre-high-academy.png").convert("RGB")).copy()
X0, X1, Y0, Y1 = 1025, 1085, 2430, 2491; MORADO = im[2475:2480, 1118:1124].reshape(-1, 3).mean(0)      # caja del «4» y color tomado de la «D»
f = instantiateVariableFont(TTFont("02_recursos/tipografias/archivo-latin-standard-normal.woff2"), {"wdth": 112, "wght": 900}); f.flavor = None; b = io.BytesIO(); f.save(b)
# borrar el 4: se rellena toda la zona oscura (también la del «0», para que no tiña) y solo se copia la parte del 4
XA, XB, XC, YA, YB = 950, 1021, 1096, Y0 - 24, Y1 + 24; z = im[YA:YB, XA:XC].copy(); m = cv2.dilate((z[..., 1] < 232).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2)
im[YA:YB, XB:XC] = cv2.inpaint(z, m * 255, 7, cv2.INPAINT_TELEA)[:, XB - XA:]
# el 3: misma altura que el «0» (61 px), dibujado a 8× y reducido
E = 8; b.seek(0); P = ImageFont.truetype(b, 1000); c0 = P.getbbox("0"); P = ImageFont.truetype(io.BytesIO(b.getvalue()), round(1000 * 61.4 * E / (c0[3] - c0[1]))); g = P.getbbox("3"); c0 = P.getbbox("0")
x = X0 + .5;      # el mismo hueco que había entre el «0» y el «4»
W, H = 90, 80; I = Image.new("L", (W * E, H * E)); xi = int(x) - 6
ImageDraw.Draw(I).text(((x - xi) * E - g[0], 9 * E - c0[1]), "3", fill=255, font=P); a = np.asarray(I.resize((W, H), Image.LANCZOS)) / 255.
r = im[Y0 - 9:Y0 - 9 + H, xi:xi + W].astype(float); im[Y0 - 9:Y0 - 9 + H, xi:xi + W] = (r * (1 - a[..., None]) + MORADO * a[..., None]).round().clip(0, 255).astype(np.uint8)
for q in (M / "cierre-high-academy_03-enero.png", pathlib.Path("03_escenas/reel/assets/img/cierre-high-academy_03-enero.png")): Image.fromarray(im).save(q, optimize=True)
print("morado", MORADO.round(), "3 en x", round(x, 1), "ancho", (g[2] - g[0]) / E)
