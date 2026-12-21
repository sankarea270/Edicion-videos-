"""High Academy vídeo 3 · montaje v002 (profe Miguel Ugarte, «el zorro de física»).

Cortes por frases completas (palabras de 01_transcripcion/<toma>_alineado.json, alinear_palabras.py):
  1. T1V3 (4K → 1080×1920)  «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.»
  2. MEME Patacláun (Wendy) «¡La curiosidad me está matando!» — tras «tres ventajas…»: la intriga antes de decirlas.
  3. T2V3_1 (4K → 1080×1920) «Número 1. Profesores top con alto nivel académico.» (el clip que faltaba, enviado después
     por el usuario: «únelo y ordénalo»; sustituye al tramo de 720p de T2V3, que es la misma toma)
  4. T3V3 (4K → 1080×1920)  «Número 2, fichas y boletines actualizados.»
  5. T4V3 (720p → 1080×1920, llegó para la v002: «te falta el número 3») «Número 3, grupos reducidos, solo 35 alumnos por
     salón, y un ambiente motivador.»
  6. T4V3 (misma toma, cortada en la pausa de 0,4 s para cambiar de encuadre) «No lo olvides, te espero en la academia más
     exclusiva del Cusco: High Academy.»
  (+ cierre del cliente de 8 s, en la composición).
Un solo meme, como en el vídeo 2 aprobado (el cliente pidió quitar el segundo).
Meme: Pinterest (vídeo subido por un usuario, 02_recursos/memes/FUENTES.md). Frase completa con los labios en sincronía:
la segunda vez que Wendy lo dice, con la mano en el cuello (3,02–4,66 s; la primera, 0,08–2,80 s, se dice sentada).
Recorte: logo de TikTok borrado (delogo) y franja del texto sobreimpreso «cuando me dicen…» fuera (recorte 576×432 desde y=78).
Escribe edl.json, 01_transcripcion/palabras_montaje.json y los clips de 03_escenas/reel/assets/video/ y 02_recursos/audio/.
Uso (desde video-003_high-academy): python3 montar_edl.py"""
import json, subprocess, pathlib

T = pathlib.Path("01_transcripcion")
V = pathlib.Path("03_escenas/reel/assets/video"); V.mkdir(parents=True, exist_ok=True)
AUD = pathlib.Path("02_recursos/audio"); AUD.mkdir(parents=True, exist_ok=True)
MEMES = {"MEMEcuriosidad": (pathlib.Path("02_recursos/memes/pinterest_pataclaun_curiosidad.mp4"),
                            "delogo=x=1:y=1:w=88:h=98,crop=576:432:0:78", (1080, 810))}
AIRE = 0.10
pal = {t: json.load(open(T / f"{t}_alineado.json"))["palabras"] for t in ("T1V3", "T2V3_1", "T3V3", "T4V3")}
EDL = [
    ("T1V3", 0.45, 6.04 + AIRE),        # «Yo» arranca en 0,62; «Academy» acaba en 6,04
    ("MEMEcuriosidad", 3.02, 4.66),     # «¡La curiosidad me está matando!» (voz separada: 3,08–4,50 + cola)
    ("T2V3_1", 0.91, 4.32 + 0.18),      # «Número» arranca en 1,06; «académico» acaba en 4,32 (cola hasta 4,46)
    ("T3V3", 0.50, 3.62 + 0.12),        # «Número» arranca en 0,68; «actualizados» acaba en 3,62 (cola hasta 3,70)
    ("T4V3", 0.36, 6.64 + 0.20),        # «Número» arranca en 0,48; «motivador» acaba en 6,64 (pausa hasta 7,04)
    ("T4V3", 6.94, 11.62 + 0.14),       # «No» arranca en 7,04; «Academy» acaba en 11,62 (silencio después)
]
segs, t0, montaje = [], 0.0, []
for n, (toma, a, b) in enumerate(EDL, 1):
    a, b = round(a, 3), round(b, 3); d = round(b - a, 3)
    nombre = f"m{n:02d}_{toma}"
    if toma in MEMES:
        src, vf, (w, h) = MEMES[toma]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vf",
                        f"{vf},scale={w}:{h}:flags=lanczos,fps=30", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-an",
                        str(V / f"{nombre}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nombre}.wav")], check=True)
        segs.append({"seg": n, "toma": "MEME", "clip": nombre, "fuente": str(src), "entrada": a, "salida": b,
                     "inicio": round(t0, 3), "duracion": d, "tamano": [w, h], "frase": "¡La curiosidad me está matando!"})
    else:
        src = pathlib.Path(f"00_fuente/{toma}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-c:v", "libx264", "-crf", "12",
                        "-preset", "slow", "-pix_fmt", "yuv420p", "-an", str(V / f"{nombre}.mp4")], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", str(src), "-t", str(d), "-vn", "-ac", "1", "-ar", "48000",
                        str(AUD / f"{nombre}.wav")], check=True)
        for p in pal[toma]:
            if a - 0.01 <= p["start"] < b:
                montaje.append({"toma": toma, "text": p["text"], "start": round(t0 + p["start"] - a, 3), "end": round(t0 + min(p["end"], b) - a, 3)})
        segs.append({"seg": n, "toma": toma, "clip": nombre, "entrada": a, "salida": b, "inicio": round(t0, 3), "duracion": d})
    t0 += d
json.dump({"segmentos": segs, "fin_voz": round(t0, 3)}, open("edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(montaje, open(T / "palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
for s in segs: print(s)
print("total voz", round(t0, 3))
print(" ".join(f"{p['text']}[{p['start']:.2f}]" for p in montaje))
