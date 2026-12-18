"""High Academy vídeo 2 · montaje v004: el cliente pidió cambiar el meme «¡No te lo puedo creer!».
Nuevo meme 1: «¿Te lo juras? ¡Te lo juro, jajaja!» (recopilacion_te-lo-juras.mp4 del usuario, 7,15–9,561 s; tramo distinto
al que usa el vídeo 1, que es 3,30–6,05). Recorte central sin textos ni marca de TikTok (igual que el vídeo 1: crop 730×576+150).
Dura 2,411 s = el meme anterior (1,9 s) + un pulso de la música (0,511 s), así todo lo que sigue sigue cayendo en el pulso.
No toca edl.json ni los clips de v001–v003: escribe edl_v004.json y m02_MEMEjuras.*
Uso (desde video-002_high-academy): python3 montar_v004.py"""
import json, subprocess, pathlib, copy
SRC = pathlib.Path("02_recursos/memes/recopilacion_te-lo-juras.mp4")
A, B = 7.15, 9.561
D = round(B - A, 3)
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
NOM = "m02_MEMEjuras"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A), "-i", str(SRC), "-t", str(D), "-vf",
                "crop=730:576:150:0,scale=1080:-2:flags=lanczos,fps=30", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an",
                str(V / f"{NOM}.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A), "-i", str(SRC), "-t", str(D), "-vn", "-ac", "1", "-ar", "48000",
                str(AUD / f"{NOM}.wav")], check=True)
edl = json.load(open("edl.json")); nuevo = copy.deepcopy(edl)
s2 = nuevo["segmentos"][1]; delta = round(D - s2["duracion"], 3)
s2.update({"toma": "MEME", "clip": NOM, "entrada": A, "salida": B, "duracion": D})
for s in nuevo["segmentos"][2:]:
    s["inicio"] = round(s["inicio"] + delta, 3)
nuevo["fin_voz"] = round(edl["fin_voz"] + delta, 3); nuevo["desplazamiento_v004"] = {"desde": 8.28, "segundos": delta}
json.dump(nuevo, open("edl_v004.json", "w"), ensure_ascii=False, indent=1)
print("delta", delta, "fin_voz", nuevo["fin_voz"])
