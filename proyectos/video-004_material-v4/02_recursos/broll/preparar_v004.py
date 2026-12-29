"""Tomas de apoyo de la v004 (Mixkit, licencia gratuita) → 03_escenas/reel/assets/video/ap_*.mp4 a 1080×1920 y 30 f/s.
Cada fotograma se usa una vez (24 → 30 f/s: 1,25× de velocidad), sin fotogramas repetidos ni cambio de color.
La 8733 (4K, 57 MB) no se guarda en git: https://assets.mixkit.co/videos/8733/8733-2160.mp4
Uso: python3 preparar_v004.py [ruta de 8733-2160.mp4]"""
import subprocess, sys, pathlib
A = pathlib.Path(__file__).resolve().parent; O = A.parents[1] / "03_escenas/reel/assets/video"; K = sys.argv[1] if len(sys.argv) > 1 else A / "mixkit_8733.mp4"
for n, f, ini, N, vf in (("tableta", A / "mixkit_41185.mp4", 46, 46, "null"), ("cansado", A / "mixkit_39854.mp4", 62, 38, "null"), ("casa", K, 89, 64, "crop=1216:2160:'clip((.572-.0046*n)*3840-608,0,2624)':0,scale=1080:1920:flags=lanczos")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-an", "-vf", f"select='gte(n,{ini})',setpts=N/30/TB,{vf},setsar=1,format=yuv420p", "-r", "30", "-frames:v", str(N), "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-g", "15", "-bf", "2",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", str(O / f"ap_{n}.mp4")], check=True); print(n, N)
