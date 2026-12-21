"""High Academy vídeo 3 · montaje v005: meme de Luisito Comunica «¡Ahora sí viene lo chido!» tras «y un ambiente motivador».

Pedido del cliente sobre la v004: «después de que dice "y un ambiente motivador" en el seg 0:20, agregar el meme de Luisito:
ahora sí viene lo chido» (archivo enviado por el usuario: 02_recursos/memes/usuario_luisito_ahora-si-viene-lo-chido.mp4,
1024×576, 5,6 s; vídeo de TikTok).
- Frase completa (whisper medium, es): «¡Ahora sí viene lo chido!» 0,03–1,56 s. Se usa 0,00–1,55 s.
- La imagen de Luisito llega hasta 1,517 s; de 1,534 en adelante hay otra toma (ventana del tren) y luego la cortinilla de
  TikTok. Los últimos fotogramas repiten el último cuadro de Luisito (tpad) para que no se cuele la otra toma.
- Recorte 768×576 desde x=200 (4:3, como el meme del vídeo: 1080×810): deja fuera la marca de TikTok de la esquina
  superior izquierda (x 0–185) y centra a Luisito.
- Se inserta como segmento 8 (las escenas s1…s6 y el cierre s7 conservan su número) en 20,64 s; «No lo olvides…» (seg 6)
  y el cierre se desplazan 1,55 s. La voz se desplaza igual (se inserta silencio en voz_v002.wav → voz_v005.wav).
Escribe edl_v005.json, 01_transcripcion/palabras_montaje_v005.json, assets/video/m08_MEMEchido.mp4,
02_recursos/audio/m08_MEMEchido.wav y 03_escenas/reel/assets/audio/voz_v005.wav.
Uso (desde video-003_high-academy): python3 montar_v005.py"""
import json, subprocess, pathlib
import numpy as np, soundfile as sf
SRC = pathlib.Path("02_recursos/memes/usuario_luisito_ahora-si-viene-lo-chido.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
A, B, IMG_FIN = 0.0, 1.55, 1.517
D = round(B - A, 3); NOM = "m08_MEMEchido"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-filter_complex",
                f"[0:v]trim=0:{IMG_FIN},setpts=PTS-STARTPTS,crop=768:576:200:0,scale=1080:810:flags=lanczos,fps=30,"
                f"tpad=stop_mode=clone:stop_duration=0.2[v]", "-map", "[v]", "-t", str(D),
                "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-an", str(V / f"{NOM}.mp4")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(A), "-i", str(SRC), "-t", str(D), "-vn", "-ac", "1", "-ar", "48000",
                "-af", f"afade=t=out:st={D - 0.03}:d=0.03", str(AUD / f"{NOM}.wav")], check=True)
e = json.load(open("edl.json"))
s5 = next(s for s in e["segmentos"] if s["seg"] == 5); T = round(s5["inicio"] + s5["duracion"], 3)
for s in e["segmentos"]:
    if s["inicio"] >= T - 0.001: s["inicio"] = round(s["inicio"] + D, 3)
e["segmentos"].append({"seg": 8, "toma": "MEME", "clip": NOM, "fuente": str(SRC), "entrada": A, "salida": B, "inicio": T, "duracion": D,
                       "tamano": [1080, 810], "frase": "¡Ahora sí viene lo chido!"})
e["segmentos"].sort(key=lambda s: s["inicio"]); e["fin_voz"] = round(e["fin_voz"] + D, 3); e["base"] = "edl.json (v004)"
json.dump(e, open("edl_v005.json", "w"), ensure_ascii=False, indent=1)
P = json.load(open("01_transcripcion/palabras_montaje.json"))
for p in P:
    if p["start"] >= T - 0.01: p["start"] = round(p["start"] + D, 3); p["end"] = round(p["end"] + D, 3)
json.dump(P, open("01_transcripcion/palabras_montaje_v005.json", "w"), ensure_ascii=False, indent=1)
v, sr = sf.read("03_escenas/reel/assets/audio/voz_v002.wav"); i = int(round(T * sr))
v = np.concatenate([v[:i], np.zeros((int(round(D * sr)),) + v.shape[1:]), v[i:]])
sf.write("03_escenas/reel/assets/audio/voz_v005.wav", v, sr, subtype="PCM_16")
for s in e["segmentos"]: print(s["seg"], s["clip"], s["inicio"], s["duracion"])
print("fin_voz", e["fin_voz"])
