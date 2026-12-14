"""Recorta al presentador (rembg: u2net_human_seg; isnet-general-use en T2) en los tramos donde un titular va detrás de él.
Máscara: encogida 3 px, suavizada 1,5 px y promediada en 3 fotogramas para que no tiemble ni deje halo.
Salida: WebM VP9 con canal alfa en 03_escenas/reel/assets/video/.
Uso: python3 generar_siluetas.py (desde la carpeta del proyecto video-004_material-v4)."""
import subprocess, pathlib, tempfile
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from rembg import remove, new_session

V = pathlib.Path("03_escenas/reel/assets/video")
# (segmento, inicio local s, fin local s) — sincronizado con palabras_montaje.json
import sys
TODOS = [("seg01_T1", 0.0, 5.7667), ("seg02_T2", 0.0, 5.2), ("seg03_T3", 3.5, 6.7333), ("seg06_T6", 4.9, 8.5)]
TRAMOS = [t for t in TODOS if len(sys.argv) < 2 or t[0] in sys.argv[1:]]  # opcional: solo los segmentos indicados
# T2 tiene transeúntes detrás: ahí se usa isnet-general-use, que solo recorta al presentador
MODELO = {"seg02_T2": "isnet-general-use"}
SES = {}
LIMPIAR = {"seg02_T2"}
DISCO = (lambda r: (np.mgrid[-r:r + 1, -r:r + 1] ** 2).sum(0) <= r * r)(22)


def mayor(m):
    lab, n = ndimage.label(m)
    if n <= 1:
        return m
    return lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))


def limpiar(m, rgb):
    """Quita restos de transeúntes y del cartel turquesa: máscara binaria, sin tonos turquesa,
    apertura morfológica (elimina salientes finos) y solo el cuerpo principal."""
    r, g, b = [rgb[..., i].astype(int) for i in range(3)]
    k = (np.asarray(m) > 128) & ~((g > r + 30) & (b > r + 20))
    k = mayor(k)
    nucleo = mayor(ndimage.binary_opening(k, structure=DISCO))
    k = k & ndimage.binary_dilation(nucleo, iterations=12)
    return Image.fromarray((k * 255).astype(np.uint8))
for seg, a, b in TRAMOS:
    nombre = MODELO.get(seg, "u2net_human_seg")
    s = SES.setdefault(nombre, new_session(nombre))
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", str(V / f"{seg}.mp4"), "-t", str(b - a), str(td / "f%04d.png")], check=True)
        frames = sorted(td.glob("f*.png"))
        masks = []
        for f in frames:
            m = remove(Image.open(f), session=s, only_mask=True)
            # solo la mancha más grande (el presentador): quita transeúntes del fondo
            arr = np.asarray(m) > 96
            lab, n = ndimage.label(arr)
            if n > 1:
                sizes = ndimage.sum(arr, lab, range(1, n + 1))
                keep = ndimage.binary_dilation(lab == (1 + int(np.argmax(sizes))), iterations=4)
                m = Image.fromarray((np.asarray(m) * keep).astype(np.uint8))
            if seg in LIMPIAR:
                m = limpiar(m, np.asarray(Image.open(f).convert("RGB")))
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
