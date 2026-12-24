"""Fondos de «médicos e ingenieros» (v003): la ventana del consultorio y la subestación eléctrica de los mismos vídeos de archivo, desenfocadas
y teñidas con el verde y el azul de la academia. Uso (desde la carpeta del proyecto): python3 02_recursos/broll/fondos_v003.py"""
import subprocess, numpy as np
from PIL import Image, ImageFilter
def cuadro(f, t): return Image.frombytes("RGB", (1280, 720), subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"02_recursos/broll/{f}", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout)
# archivo, segundo, recorte (x0, y0, x1, y1), desenfoque, sombra, medio, luz
for sal, f, t, c, bl, a, b, l in [("fondo_medicos", "mixkit-23300_720.mp4", 15, (600, 0, 880, 150), 12, (0, 84, 46), (2, 140, 75), (28, 184, 108)),
                                  ("fondo_ingenieros", "mixkit-23107_720.mp4", 4, (430, 0, 640, 373), 7, (12, 44, 98), (29, 91, 166), (84, 146, 214))]:
    g = np.asarray(cuadro(f, t).crop(c).convert("L").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl)), np.float32); lo, hi = np.percentile(g, (2, 98)); g = np.clip((g - lo) / (hi - lo), 0, 1)[..., None]
    a, b, l = (np.array(q, np.float32) for q in (a, b, l)); im = np.where(g < .5, a + (b - a) * g * 2, b + (l - b) * (g - .5) * 2)
    y, x = np.mgrid[0:1920, 0:1080]; im *= (1 - .42 * np.clip(np.hypot((x - 540) / 760, (y - 760) / 1250), 0, 1) ** 2)[..., None]
    Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(f"03_escenas/reel/assets/img/{sal}.jpg", quality=90)
