"""Corta los segmentos del EDL (vídeo sin audio para la composición y audio de cada segmento para la voz).
Uso (desde video-005_prestaclick): python3 02_recursos/audio/cortar.py"""
import json, subprocess
for s in json.load(open("edl.json"))["segmentos"]:
    src, n = f"00_fuente/{s['toma']}_1080.mov", f"seg{s['seg']:02d}_{s['toma']}"
    real, cg = round(s["salida"] - s["entrada"], 4), s.get("congelado", 0)
    vf = ["-vf", f"tpad=stop_mode=clone:stop_duration={cg}"] if cg else []   # congela el último fotograma (cola sin grabación)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-t", str(real), "-i", src, *vf, "-t", str(s["duracion"]), "-an", "-c:v", "libx264",
                    "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", f"03_escenas/reel/assets/video/{n}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-t", str(real), "-i", src, "-vn", "-ac", "2", "-ar", "48000",
                    f"02_recursos/audio/{n}.wav"], check=True)
    print("ok", n)
