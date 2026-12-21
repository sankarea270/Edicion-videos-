"""High Academy vídeo 2 · montaje v010: memes elegidos de la recopilación de YouTube (phCOiNEjvQY) que entregó el usuario,
«acordes al caso». Base edl_v009.json: T1, T2 y T3 no cambian; solo los dos memes. Sin groserías, frases completas
(tiempos por palabra en 02_recursos/memes_recopilacion/escenas.json, transcripción whisper medium en español).
- Meme 1, tras «…la academia más exclusiva del Cusco»: Derbez, «¡Ah, caray! Eso sí me interesa.» (escena 79).
  Audio e imagen 210,85–212,99 s (labios en sincronía): empieza tras «…Potter» y el silencio, acaba tras la cola de «interesa»
  (medido por energía de la voz separada; la marca de whisper de «Lo» en 212,79 era aún «…sa»).
  Recorte 960×720 desde (200,0): sin la pegatina verde de la esquina.
- Meme 2, tras «…asegures tu ingreso a la UNSAAC»: Megamente, «¡Lo logró, señor! ¿Lo logré?» (escena 80).
  Audio e imagen 213,08–215,70 s (en el silencio antes de «Lo»; acaba antes de «No me tiras…», que queda fuera).
  Recorte 720×540 desde (480,90): sin las bandas negras.
Escribe edl_v010.json y los clips *_v010. Uso (desde video-002_high-academy): python3 montar_v010.py"""
import json, subprocess, pathlib, copy
SRC = pathlib.Path("02_recursos/memes_recopilacion/fuente/recopilacion_con_audio.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
NUEVOS = {1: ("m02_MEMEinteresa_v010", 210.85, 212.99, 210.85, "crop=960:720:200:0", (1080, 810)),
          3: ("m04_MEMElogro_v010", 213.08, 215.70, 213.08, "crop=720:540:480:90", (1080, 810))}
base = json.load(open("edl_v009.json")); nuevo = copy.deepcopy(base); acum = 0.0; desp = []
for i, s in enumerate(nuevo["segmentos"]):
    s["inicio"] = round(s["inicio"] + acum, 3)
    if i in NUEVOS:
        nom, a, b, vi, crop, (w, h) = NUEVOS[i]; d = round(b - a, 3)
        vf = f"{crop},scale={w}:{h}:flags=lanczos,fps=30"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(vi), "-t", str(d), "-i", str(SRC), "-vf", vf,
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{nom}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(SRC), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nom}.wav")], check=True)
        dd = round(d - s["duracion"], 3); desp.append({"segmento": i + 1, "segundos": dd})
        s.update({"toma": "MEME", "clip": nom, "fuente": str(SRC), "entrada": a, "salida": b, "imagen_desde": vi,
                  "duracion": d, "tamano": [w, h]}); acum += dd
nuevo["fin_voz"] = round(base["fin_voz"] + acum, 3); nuevo["desplazamientos_v010"] = desp
nuevo.pop("desplazamientos_v009", None); nuevo["base"] = "edl_v009.json"
json.dump(nuevo, open("edl_v010.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
print("fin_voz", nuevo["fin_voz"], desp)
