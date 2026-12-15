"""Recorta a la presentadora (rembg, modelo u2net_human_seg) en los tramos donde un titular va detrás de ella.
Máscara: encogida 3 px, suavizada 1,5 px y promediada en 3 fotogramas para que no tiemble ni deje halo.
Salida: WebM VP9 con canal alfa en 03_escenas/reel/assets/video/.
Uso: python3 generar_siluetas.py (desde la carpeta del proyecto video-003_material-v3)."""
import subprocess, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session

V = pathlib.Path("03_escenas/reel/assets/video")
# (segmento, inicio local s, fin local s) — sincronizado con palabras_montaje.json
import sys
TODOS = [("seg01_T1", 0.55, 2.45), ("seg02_T2", 4.75, 6.2729), ("seg03_T3", 1.95, 3.3033), ("seg05_T5", 3.15, 4.8382)]
# v002: tomas con el color del usuario (subidas por la app); se recortan los mismos tramos
TODOS += [("seg02_T2_color", 4.75, 6.2729), ("seg03_T3_color", 1.95, 3.3033), ("seg05_T5_color", 3.15, 4.8382)]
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
            masks.append(np.asarray(m, dtype=np.float32))
        for k, f in enumerate(frames):
            avg = np.mean(masks[max(0, k - 1):k + 2], axis=0).astype(np.uint8)
            im = Image.open(f).convert("RGB")
            rgba = im.copy(); rgba.putalpha(Image.fromarray(avg))
            rgba.save(td / f"o{k:04d}.png")
        out = V / f"{seg}_silueta.webm"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(td / "o%04d.png"), "-c:v", "libvpx-vp9",
                        "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "22", "-row-mt", "1", "-auto-alt-ref", "0", str(out)], check=True)
        print(out, len(frames), "fotogramas, desde", a)
