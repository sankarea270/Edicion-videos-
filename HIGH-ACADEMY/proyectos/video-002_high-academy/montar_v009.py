"""High Academy vídeo 2 · montaje v009: memes peruanos nuevos, sin groserías (pedido del cliente: «cambia las tomas de memes,
busca memes peruanos sin groserías pero divertidos»). Base edl_v008.json: T1, T2 y T3 no cambian; solo los dos memes.
Fuentes (Pinterest, búsqueda «memes peruanos»; detalle en 02_recursos/memes/FUENTES.md), transcritas antes de usarlas:
- Meme 1, tras «…la academia más exclusiva del Cusco»: policía a una fila de payasos, «¿Usted cree que esto es una payasada?»
  (pinterest_policia-payasada.mp4). Audio 0,16–2,06 s: la frase entera (0,22–1,74) y su silencio, antes de la siguiente
  («¿Usted cree que se pueden burlar…?»). Imagen 5,85–7,75 s: la fila de payasos y el payaso que entra a cuadro (el policía,
  que habla al principio, sale sin cabeza en el encuadre). Dura 1,9 s: un pulso de la música (0,511 s) menos que v008.
- Meme 2, tras «…asegures tu ingreso a la UNSAAC»: «Al fondo hay sitio», «¡Señor Peter, a bailar!» y el mayordomo bailando
  (pinterest_afhs_senor-peter.mp4). Audio 2,92–4,92 s: la frase entera (entre la pausa anterior y el final de «bailar»).
  Imagen 5,45–8,123 s: el baile. Dura 2,678 s: dos pulsos más que v008, así lo que sigue cae en el pulso.
- Recortes sin marcas de TikTok ni del canal ni el texto sobreimpreso: payaso 480×576 desde (0,24); baile 440×370 desde (30,90),
  con la cruz de «visor» que puso el TikTok borrada (delogo) en el centro y arriba.
Escribe edl_v009.json y los clips *_v009 (no toca los anteriores). Uso (desde video-002_high-academy): python3 montar_v009.py"""
import json, subprocess, pathlib, copy
MEMES = pathlib.Path("02_recursos/memes")
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
#  índice: (nombre, fuente, audio desde, audio hasta, imagen desde, recorte, ancho×alto final)
NUEVOS = {1: ("m02_MEMEpayasada_v009", "pinterest_policia-payasada.mp4", 0.16, 2.06, 5.85, "crop=480:576:0:24", (1080, 1296)),
          3: ("m04_MEMEpeter_v009", "pinterest_afhs_senor-peter.mp4", 2.92, 5.598, 5.45, "crop=440:370:30:90,delogo=x=194:y=178:w=40:h=40,delogo=x=208:y=1:w=14:h=14", (1080, 908))}
base = json.load(open("edl_v008.json")); nuevo = copy.deepcopy(base); acum = 0.0; desp = []
for i, s in enumerate(nuevo["segmentos"]):
    s["inicio"] = round(s["inicio"] + acum, 3)
    if i in NUEVOS:
        nom, src, a, b, vi, crop, (w, h) = NUEVOS[i]; d = round(b - a, 3); src = MEMES / src
        vf = f"{crop},scale={w}:{h}:flags=lanczos,fps=30"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(vi), "-t", str(d), "-i", str(src), "-vf", vf,
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-an", str(V / f"{nom}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nom}.wav")], check=True)
        dd = round(d - s["duracion"], 3); desp.append({"segmento": i + 1, "segundos": dd})
        s.update({"toma": "MEME", "clip": nom, "fuente": str(src), "entrada": a, "salida": b, "imagen_desde": vi,
                  "duracion": d, "tamano": [w, h]}); acum += dd
nuevo["fin_voz"] = round(base["fin_voz"] + acum, 3); nuevo["desplazamientos_v009"] = desp
nuevo.pop("desplazamientos_v008", None); nuevo["base"] = "edl_v008.json"
json.dump(nuevo, open("edl_v009.json", "w"), ensure_ascii=False, indent=1)
for s in nuevo["segmentos"]: print(s["clip"], s["inicio"], s["duracion"])
print("fin_voz", nuevo["fin_voz"], desp)
