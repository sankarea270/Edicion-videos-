"""Silueta del presentador (canal alfa) para pasar texto y tarjetas por detrás de él. rembg u2net_human_seg.
Uso (v006): python3 02_recursos/siluetas/silueta_v006.py TOMA f_ini n_fotogramas CARPETA_TEMPORAL
Salida: 03_escenas/reel_v006/assets/video/TOMA_sil.webm (VP9 alfa, 1080×1920), que empieza en el fotograma f_ini del clip."""
import subprocess, sys, pathlib, numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove
toma, f0, n, tmp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), pathlib.Path(sys.argv[4]) / sys.argv[1]
(tmp / "f").mkdir(parents=True, exist_ok=True); (tmp / "m").mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"03_escenas/reel_v006/assets/video/{toma}.mp4", "-vf",
                f"trim=start_frame={f0}:end_frame={f0 + n},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos", str(tmp / "f/%04d.png")], check=True)
ses = new_session("u2net_human_seg"); ant = None
for p in sorted((tmp / "f").glob("*.png")):
    im = Image.open(p); q = tmp / "g" / p.name   # torso y manos se recortan de cerca (la mano se perdía a cuerpo entero); las piernas, a cuerpo entero
    if not q.exists(): q.parent.mkdir(exist_ok=True); remove(im.resize((540, 960)), session=ses, only_mask=True).convert("L").resize((1080, 1920), Image.LANCZOS).save(q)
    m = Image.open(q); c = {"T1": (120, 150, 1080, 1110), "T7": (120, 330, 1000, 1210)}[toma]
    m.paste(remove(im.crop(c), session=ses, only_mask=True).convert("L"), c[:2])
    m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6))
    a = np.asarray(m, np.float32); ant = a if ant is None else .7 * a + .3 * ant   # estabiliza el borde entre fotogramas
    Image.fromarray(ant.astype(np.uint8)).save(tmp / "m" / p.name)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", str(tmp / "f/%04d.png"), "-framerate", "30", "-i", str(tmp / "m/%04d.png"),
                "-filter_complex", "[1]format=gray[a];[0][a]alphamerge,format=yuva420p", "-c:v", "libvpx-vp9", "-crf", "16", "-b:v", "0", "-cpu-used", "4", "-row-mt", "1",
                "-auto-alt-ref", "0", f"03_escenas/reel_v006/assets/video/{toma}_sil.webm"], check=True)
print("ok", toma, n)
