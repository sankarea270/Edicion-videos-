"""v007: silueta del presentador en la toma limpia T4 (0:31,5–0:34,5) (03_escenas/reel/assets/video/t4_limpia.mp4) para el tramo «usamos IA»:
fondo en blanco y negro con el presentador en color y un contorno verde suave. Segmentación rembg (modelo u2net_human_seg), cierre morfológico para rellenar huecos,
borde suavizado 2 px. Salida: 03_escenas/reel/assets/video/t4_silueta.webm (VP9 con canal alfa).
Uso (desde video-001_montaje-final): python3 02_recursos/imagenes/silueta_t3.py <carpeta_temporal>"""
import subprocess, sys, pathlib, numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove
tmp = pathlib.Path(sys.argv[1]); (tmp / "f").mkdir(parents=True, exist_ok=True); (tmp / "m").mkdir(exist_ok=True)
SRC = "03_escenas/reel/assets/video/t4_limpia.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, str(tmp / "f/%04d.png")], check=True)
ses = new_session("u2net_human_seg")
for p in sorted((tmp / "f").glob("*.png")):
    m = remove(Image.open(p), session=ses, only_mask=True).convert("L")
    m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))   # cierre: rellena huecos (micrófono, manos)
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2))  # borde un poco hacia dentro y suave
    m.save(tmp / "m" / p.name)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(tmp / "f/%04d.png"), "-framerate", "30", "-i", str(tmp / "m/%04d.png"),
                "-filter_complex", "[1]format=gray[a];[0][a]alphamerge,format=yuva420p", "-c:v", "libvpx-vp9", "-b:v", "6M", "-auto-alt-ref", "0",
                "03_escenas/reel/assets/video/t4_silueta.webm"], check=True)
print("ok t4_silueta.webm")
