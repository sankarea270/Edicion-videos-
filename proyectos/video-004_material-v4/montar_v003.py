"""Tomas del vídeo 4 v003, sacadas de nuevo de los originales (brutos, solo lectura) según edl.json: mismos cortes que la v002, menos compresión.
T1, T3, T5 y T6 (720p) → 1080×1920 con enfoque muy leve; T2 (4K) → 1620×2880 para poder acercarse sin perder nitidez. Sin tocar el color.
Uso (desde video-004_material-v4): python3 montar_v003.py [segmentos]"""
import json, subprocess, sys
E = json.load(open("edl.json"))["segmentos"]; Q = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 5, 6]
for e in E:
    k = e["seg"]
    if k not in Q: continue
    w, h, x = (1620, 2880, "") if k == 2 else (1080, 1920, ",unsharp=5:5:0.35:5:5:0")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"../../brutos/video-004_material-v4/T{k}V4_1.mp4", "-an", "-vf", f"fps=30,trim=start_frame={round(e['entrada'] * 30)}:end_frame={round(e['salida'] * 30)},setpts=PTS-STARTPTS,scale={w}:{h}:flags=lanczos{x},format=yuv420p",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "13", "-g", "15", "-bf", "2", "-r", "30", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", f"03_escenas/reel/assets/video/T{k}.mp4"], check=True); print("ok", k, flush=True)
