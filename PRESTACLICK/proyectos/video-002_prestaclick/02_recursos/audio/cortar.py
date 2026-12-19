"""Corta los segmentos del EDL (vídeo sin audio para la composición y audio de cada segmento para la voz).
Uso (desde video-002_prestaclick): python3 02_recursos/audio/cortar.py"""
import json, subprocess
for s in json.load(open("edl.json"))["segmentos"]:
    src, n = f"00_fuente/{s['toma']}_1080.mp4", f"seg{s['seg']:02d}_{s['toma']}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-i", src, "-t", str(s["duracion"]), "-an", "-c:v", "libx264", "-crf", "17",
                    "-pix_fmt", "yuv420p", "-r", "30", f"03_escenas/reel/assets/video/{n}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-i", src, "-t", str(s["duracion"]), "-vn", "-ac", "2", "-ar", "48000",
                    f"02_recursos/audio/{n}.wav"], check=True)
    print("ok", n)
