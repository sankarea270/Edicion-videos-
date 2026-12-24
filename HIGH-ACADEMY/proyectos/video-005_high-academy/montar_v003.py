"""Montaje del vídeo 5, v003: el de la v001/v002 con dos cambios pedidos por el cliente.
- «por mis aulas» (franja central): la toma C0645 se repetía en «mi método no es moda». Ahora va T1V5 desde 2,60 s, que es él diciendo
  justo esa frase (boca y voz en sincronía) y no salía en ningún otro sitio.
- La toma en que señala a cámara (escena 17) dura un pulso más (1,2 → 1,8 s) para que se lea el gesto y su efecto. FIN = 31,8 s.
La voz no cambia (voz_v001.wav). Uso (desde la carpeta del proyecto): python3 montar_v003.py"""
import json, subprocess, pathlib
B = "../../brutos/video-005/"; V = pathlib.Path("03_escenas/reel/assets/video"); e = json.load(open("edl.json")); s = e["segmentos"][-1]
assert s["seg"] == 17
s.update(clip="p17b_C0644", duracion=1.8, desde=.30, velocidad=.60); e["fin_voz"] = round(s["inicio"] + 1.8, 3)
json.dump(e, open("edl_v003.json", "w"), indent=1, ensure_ascii=False)
for clip, f, a, d, v in [("p02b_T1", "tomas/T1V5.MP4", 2.60, 1.2, 1), ("p17b_C0644", "apoyo/C0644.MP4", .30, 1.8, .60)]:
    vf = (f"setpts=(PTS-STARTPTS)/{v}," if v != 1 else "") + "scale=1296:-2:flags=lanczos,fps=30"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.4f}", "-i", B + f, "-an", "-vf", vf, "-frames:v", str(round(d * 30)), "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", "15",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(V / f"{clip}.mp4")], check=True)
    print(clip, subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(V / f"{clip}.mp4")], capture_output=True, text=True).stdout.strip())
print("FIN", e["fin_voz"])
