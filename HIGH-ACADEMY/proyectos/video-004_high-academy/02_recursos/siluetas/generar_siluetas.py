"""Recorte de las dos chicas (rembg, u2net_human_seg) para poner títulos y logo DETRÁS de sus cabezas.
Igual que en los vídeos 1 y 3, pero conserva las dos personas (no solo la mancha más grande) y solo la franja alta del cuadro.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/generar_siluetas.py <clip> <y_hasta>"""
import subprocess, pathlib, sys, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter
from rembg import remove, new_session
V = pathlib.Path("03_escenas/reel/assets/video"); clip, YH = sys.argv[1], int(sys.argv[2])
s = new_session("u2net_human_seg")
with tempfile.TemporaryDirectory() as td:
    td = pathlib.Path(td)
    subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{clip}.mp4"), str(td / "f%04d.png")], check=True)
    fr = sorted(td.glob("f*.png")); M = []
    for f in fr:
        m = remove(Image.open(f), session=s, only_mask=True).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.4))
        a = np.asarray(m, np.float32).copy(); lab, n = ndimage.label(a > 96)
        if n > 1:
            z = ndimage.sum(np.ones_like(a), lab, range(1, n + 1)); ok = [i + 1 for i in range(n) if z[i] > 0.12 * z.max()]
            a *= ndimage.binary_dilation(np.isin(lab, ok), iterations=4)
        a *= np.clip((YH - np.arange(a.shape[0])[:, None]) / 60.0, 0, 1); M.append(a)
    for k, f in enumerate(fr):
        im = Image.open(f).convert("RGB"); im.putalpha(Image.fromarray(np.mean(M[max(0, k - 1):k + 2], axis=0).astype(np.uint8))); im.save(td / f"o{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "20",
                    "-row-mt", "1", "-auto-alt-ref", "0", "-g", "15", str(V / f"{clip}_silueta.webm")], check=True)
    print(clip, len(fr), "fotogramas")
