"""High Academy vídeo 2 · montaje v012. Pedido del cliente sobre v011: «preséntalo en pantalla reel, no un cuadro pequeño dentro».
Mismos memes y tiempos que edl_v011.json; solo cambia la imagen: los memes pasan a pantalla completa vertical (1080×1920).
Recorte 9:16 de la fuente 1280×720 (405×720, toda la altura), centrado en la cara (medido en fotogramas con rejilla):
- Meme 1 (Derbez, «¡Ah, caray! Eso sí me interesa.»): el recorte sigue su cara con un paneo suave, x de 470 a 650 en
  el primer segundo (la cara va de ≈680 a ≈820; la boca queda dentro). Imagen hasta 212,50 y luego el último
  cuadro congelado (como v011: así no entra la toma ajena que sigue).
- Meme 2 («El futuro es hoy, ¿oíste, viejo?»): x 308 (cara en ≈510).
Escalado lanczos ×2,67 con un enfoque suave (unsharp). El audio de cada meme es el mismo (se copia con el nuevo nombre).
Escribe edl_v012.json y los clips *_v012. Uso (desde video-002_high-academy): python3 montar_v012.py"""
import json, subprocess, pathlib, copy, shutil
SRC = pathlib.Path("02_recursos/memes_recopilacion/fuente/recopilacion_con_audio.mp4")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
#  índice: (nombre, imagen desde, imagen hasta (luego congelada) o None, x del recorte)
NUEVOS = {1: ("m02_MEMEinteresa_v012", 210.85, 212.50, "470+180*(1-cos(PI*min(t\\,1)))/2"), 3: ("m04_MEMEfuturo_v012", 456.40, None, 308)}
base = json.load(open("edl_v011.json")); nuevo = copy.deepcopy(base)
for i, (nom, vi, hasta, x) in NUEVOS.items():
    s = nuevo["segmentos"][i]; d = s["duracion"]; dv = round((hasta or vi + d) - vi, 3)
    vf = f"crop=405:720:{x}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fps=30"
    if hasta: vf += f",tpad=stop_mode=clone:stop_duration={round(d - dv + 0.1, 3)}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(vi), "-t", str(dv), "-i", str(SRC), "-vf", vf, "-t", str(d),
                    "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{nom}.mp4")], check=True)
    for suf in ("", "_voz"):
        shutil.copyfile(AUD / f"{s['clip']}{suf}.wav", AUD / f"{nom}{suf}.wav")
    s.update({"clip": nom, "tamano": [1080, 1920], "recorte": f"405x720, x={x}", "pantalla_completa": True})
nuevo["base"] = "edl_v011.json"; nuevo.pop("desplazamientos_v011", None); nuevo["desplazamientos_v012"] = []
json.dump(nuevo, open("edl_v012.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
