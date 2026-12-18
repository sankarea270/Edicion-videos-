"""High Academy vídeo 2 · montaje v005: memes que NO salen en el vídeo 1 (pedido del cliente: «usa tomas diferentes al vídeo anterior»).
El vídeo 1 usa recopilacion_te-lo-juras (chico de lentes) y recopilacion_piensa-pe-chato (chico de chompa azul); aquí solo
recopilacion_tiktok_1.mp4 (del usuario, no usada en el vídeo 1), sin el tramo «¡No te lo puedo creer!» que el cliente pidió quitar
y sin los tramos con groserías:
- Meme 1 (tras «…la academia más exclusiva del Cusco»): niño gritando «…¡causa! ¡Gaaa!», 2,05–3,95 s (1,9 s, igual que v003).
- Meme 2 (tras «…tu ingreso a la UNSAAC»): señor con nariz de payaso «¡Papi, papi!», 10,76–12,416 s (1,656 s = 3,7 s − 4 pulsos).
Recortes cuadrados sin la marca de TikTok. No toca edl.json ni los clips anteriores: escribe edl_v005.json y m02/m04_*v005.
Uso (desde video-002_high-academy): python3 montar_v005.py"""
import json, subprocess, pathlib, copy
SRC = pathlib.Path("02_recursos/memes/recopilacion_tiktok_1.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
NUEVOS = {1: ("m02_MEMEnino_v005", 2.05, 3.95, "crop=470:470:106:106"), 3: ("m04_MEMEpapi_v005", 10.76, 12.416, "crop=470:470:40:0")}
edl = json.load(open("edl.json")); nuevo = copy.deepcopy(edl); desp = []
acum = 0.0
for i, s in enumerate(nuevo["segmentos"]):
    s["inicio"] = round(s["inicio"] + acum, 3)
    if i in NUEVOS:
        nom, a, b, crop = NUEVOS[i]; d = round(b - a, 3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(SRC), "-t", str(d), "-vf",
                        crop + ",scale=1080:1080:flags=lanczos,fps=30", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an",
                        str(V / f"{nom}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(SRC), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nom}.wav")], check=True)
        dd = round(d - s["duracion"], 3)
        desp.append({"desde_v003": round(edl["segmentos"][i]["inicio"] + 0.5, 3), "segundos": dd})
        s.update({"toma": "MEME", "clip": nom, "entrada": a, "salida": b, "duracion": d}); acum += dd
nuevo["fin_voz"] = round(edl["fin_voz"] + acum, 3); nuevo["desplazamientos_v005"] = desp
json.dump(nuevo, open("edl_v005.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
print("fin_voz", nuevo["fin_voz"], desp)
