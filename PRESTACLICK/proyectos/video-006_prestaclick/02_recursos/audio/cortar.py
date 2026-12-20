"""Corta los segmentos del EDL (vídeo 6: tomas de cámara a 1440×2560 desde 00_fuente/<toma>_1440.mov) (vídeo sin audio para la composición y audio de cada segmento para la voz).
Uso (desde video-006_prestaclick): python3 02_recursos/audio/cortar.py"""
import json, subprocess, pathlib
for s in json.load(open("edl.json"))["segmentos"]:
    src, n = f"00_fuente/{s['toma']}_1080.mov", f"seg{s['seg']:02d}_{s['toma']}"
    # tomas de cámara: la imagen sale de la copia a 1440×2560 (reencuadres y acercamientos sin perder nitidez); el audio, de la de 1080
    srcv = f"00_fuente/{s['toma']}_1440.mov" if pathlib.Path(f"00_fuente/{s['toma']}_1440.mov").exists() else src
    real, cg = round(s["salida"] - s["entrada"], 4), s.get("congelado", 0)
    vf = ["-vf", f"tpad=stop_mode=clone:stop_duration={cg}"] if cg else []   # congela el último fotograma (cola sin grabación)
    if "off" not in s["toma"]:  # de las voces en off solo se usa el audio (la imagen es una escena gráfica)
      subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-t", str(real), "-i", srcv, *vf, "-t", str(s["duracion"]), "-an", "-c:v", "libx264",
                    "-crf", "17", "-pix_fmt", "yuv420p", "-r", "30", f"03_escenas/reel/assets/video/{n}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s["entrada"]), "-t", str(real), "-i", src, "-vn", "-ac", "2", "-ar", "48000",
                    f"02_recursos/audio/{n}.wav"], check=True)
    print("ok", n)
