"""High Academy vídeo 2 · montaje v008: frases completas en los memes (pedido del cliente: «recorta las frases completas»).
Base edl_v005.json (memes de recopilacion_tiktok_1.mp4, que no salen en el vídeo 1). Tiempos sacados de la voz separada
(separar_voz.py) + transcripción, y de los cuadros (la recopilación pone un barrido entre clip y clip):
- Meme 1, niño «¿Qué pasa, causa? ¡Gaaa!»: audio 1,57–3,981 s (2,411 s = 1,9 + un pulso de 0,511 s, así lo que sigue cae en el pulso).
  La imagen limpia del niño empieza en 1,833 s (antes hay un barrido con restos del clip anterior): se sostiene ese primer cuadro
  0,263 s y sigue el clip, sincronizado con el audio.
- Meme 2, «¡Papi! ¿Qué haces aquí?»: 10,814–12,47 s (1,656 s, igual que v005): la frase (11,15–12,45) entra completa y termina
  antes del barrido (12,50).
Escribe edl_v008.json y los clips *_v008 (no toca los anteriores). Uso (desde video-002_high-academy): python3 montar_v008.py"""
import json, subprocess, pathlib, copy
SRC = pathlib.Path("02_recursos/memes/recopilacion_tiktok_1.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
#        índice: (nombre, audio desde, audio hasta, imagen limpia desde, recorte)
NUEVOS = {1: ("m02_MEMEnino_v008", 1.57, 3.981, 1.833, "crop=470:470:106:106"),
          3: ("m04_MEMEpapi_v008", 10.814, 12.47, 10.814, "crop=470:470:40:0")}
base = json.load(open("edl_v005.json")); nuevo = copy.deepcopy(base); acum = 0.0; desp = []
for i, s in enumerate(nuevo["segmentos"]):
    s["inicio"] = round(s["inicio"] + acum, 3)
    if i in NUEVOS:
        nom, a, b, vi, crop = NUEVOS[i]; d = round(b - a, 3); hold = round(vi - a, 3)
        vf = crop + ",scale=1080:1080:flags=lanczos,fps=30" + (f",tpad=start_duration={hold}:start_mode=clone" if hold > 0 else "")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(vi), "-t", str(round(b - vi, 3)), "-i", str(SRC), "-vf", vf,
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{nom}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(SRC), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nom}.wav")], check=True)
        dd = round(d - s["duracion"], 3); desp.append({"segmento": i + 1, "segundos": dd})
        s.update({"clip": nom, "entrada": a, "salida": b, "duracion": d}); acum += dd
nuevo["fin_voz"] = round(base["fin_voz"] + acum, 3); nuevo["desplazamientos_v008"] = desp
nuevo.pop("desplazamientos_v005", None); nuevo["base"] = "edl_v005.json"
json.dump(nuevo, open("edl_v008.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
print("fin_voz", nuevo["fin_voz"], desp)
