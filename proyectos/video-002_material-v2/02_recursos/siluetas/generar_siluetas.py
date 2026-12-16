"""Recorta a la persona (rembg, modelo u2net_human_seg) en los tramos donde un titular va detrás de ella.
Máscara: encogida 3 px, suavizada 1,5 px y promediada en 3 fotogramas para que no tiemble ni deje halo.
Salida: WebM VP9 con canal alfa en 03_escenas/reel/assets/video/.
Uso: python3 generar_siluetas.py (desde la carpeta del proyecto video-002_material-v2)."""
import subprocess, pathlib, tempfile
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter
from rembg import remove, new_session

V = pathlib.Path("03_escenas/reel/assets/video")
# (segmento, inicio local s, fin local s) — sincronizado con palabras_montaje.json
import sys
TODOS = [("seg01_T1", 0.30, 1.60), ("seg02_T2", 0.0, 6.1666), ("seg03_T3", 4.30, 5.7666), ("seg05_T5", 2.90, 4.60), ("seg07_T7", 0.85, 2.30)]
TRAMOS = [t for t in TODOS if len(sys.argv) < 2 or t[0] in sys.argv[1:]]  # opcional: solo los segmentos indicados
s = new_session("u2net_human_seg")
for seg, a, b in TRAMOS:
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", str(V / f"{seg}.mp4"), "-t", str(b - a), str(td / "f%04d.png")], check=True)
        frames = sorted(td.glob("f*.png"))
        masks = []
        for f in frames:
            m = remove(Image.open(f), session=s, only_mask=True)
            m = m.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
            a = np.asarray(m, dtype=np.float32)
            # solo la mancha más grande (la persona): quita restos del fondo como barandas o bancos
            lab, nlab = ndimage.label(a > 96)
            if nlab > 1:
                sizes = ndimage.sum(np.ones_like(a), lab, range(1, nlab + 1))
                keep = ndimage.binary_dilation(lab == (1 + int(np.argmax(sizes))), iterations=4)
                a = a * keep
            # baranda naranja del parque (seg02): se quita por color, solo bajo el pecho (no toca cara ni manos)
            px = np.asarray(Image.open(f).convert("RGB")).astype(np.int16)
            R, G, B = px[..., 0], px[..., 1], px[..., 2]
            rail = (R > 130) & (R - G > 75) & (R - B > 90)
            rail[:1100] = False
            if rail.any():
                a = a * ~ndimage.binary_dilation(rail, iterations=5)
            masks.append(a)
        for k, f in enumerate(frames):
            avg = np.mean(masks[max(0, k - 1):k + 2], axis=0).astype(np.uint8)
            im = Image.open(f).convert("RGB")
            rgba = im.copy(); rgba.putalpha(Image.fromarray(avg))
            rgba.save(td / f"o{k:04d}.png")
        out = V / f"{seg}_silueta.webm"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9",
                        "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "22", "-row-mt", "1", "-auto-alt-ref", "0", str(out)], check=True)
        print(out, len(frames), "fotogramas")
