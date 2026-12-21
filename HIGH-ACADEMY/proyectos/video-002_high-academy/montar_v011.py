"""High Academy vídeo 2 · montaje v011. Pedido del cliente sobre v010: «cambia el meme de "lo logró, señor" por uno más acorde».
Base edl_v010.json: T1, meme 1 (Derbez «¡Ah, caray! Eso sí me interesa.»), T2 y T3 no cambian.
- Meme 2, tras «…para que asegures tu ingreso a la UNSAAC»: «El futuro es hoy, ¿oíste, viejo?» (escena 148 de la recopilación
  de YouTube; frase completa, sin groserías). Audio e imagen 456,40–459,34 s: entre el silencio del cambio de escena (456,35–456,45)
  y el silencio antes de la frase siguiente («No…», 459,35). Recorte 960×720 desde (120,0), con la cara centrada.
- Meme 1 (Derbez): en v010 sus últimos 0,37 s mostraban otra toma de la película (corte en el fotograma 53 = 212,617 s, dentro
  de la escena 79 por la fusión de escenas de menos de 1 s). v011: misma imagen hasta 212.50 y el último cuadro de Derbez
  congelado hasta el final del audio (la voz «…interesa» no cambia). Clip m02_MEMEinteresa_v011 (audio = el de v010).
Escribe edl_v011.json y el clip m04_MEMEfuturo_v011. Uso (desde video-002_high-academy): python3 montar_v011.py"""
import json, subprocess, pathlib, copy
SRC = pathlib.Path("02_recursos/memes_recopilacion/fuente/recopilacion_con_audio.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
NUEVOS = {3: ("m04_MEMEfuturo_v011", 456.40, 459.34, 456.40, "crop=960:720:120:0", (1080, 810))}
base = json.load(open("edl_v010.json")); nuevo = copy.deepcopy(base); acum = 0.0; desp = []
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
# meme 1: imagen congelada en el último cuadro de Derbez (sin la toma que se colaba)
import shutil
m1 = nuevo["segmentos"][1]; v1 = "m02_MEMEinteresa_v011"; dv = round(212.50 - m1["imagen_desde"], 3)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(m1["imagen_desde"]), "-t", str(dv), "-i", str(SRC),
                "-vf", f"crop=960:720:200:0,scale=1080:810:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration={round(m1['duracion'] - dv + 0.1, 3)}",
                "-t", str(m1["duracion"]), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{v1}.mp4")], check=True)
for suf in ("", "_voz"):
    shutil.copyfile(AUD / f"{m1['clip']}{suf}.wav", AUD / f"{v1}{suf}.wav")
m1.update({"clip": v1, "imagen_hasta": 212.50, "imagen_congelada": True})
nuevo["fin_voz"] = round(base["fin_voz"] + acum, 3); nuevo["desplazamientos_v011"] = desp
nuevo.pop("desplazamientos_v010", None); nuevo["base"] = "edl_v010.json"
json.dump(nuevo, open("edl_v011.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
print("fin_voz", nuevo["fin_voz"], desp)
