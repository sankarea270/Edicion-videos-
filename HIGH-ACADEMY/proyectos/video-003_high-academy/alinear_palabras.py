"""High Academy vídeo 3 · alineado de palabras de las tomas (antes de montar).

Texto: Whisper medium en español, palabra por palabra (01_transcripcion/whisper/<toma>_whisper.json, whisper-cli -l es -ml 1),
igual al de hyperframes transcribe (<toma>_palabras.json) en las tres tomas. Única corrección: «3» → «tres» (así lo dice).
Tiempos: Whisper pega el silencio previo a la primera palabra de cada frase («Número» empieza en 7,00 s según Whisper y en
7,60 s en la voz). Por eso los tiempos de abajo se midieron sobre la energía de la voz (banda 200–3500 Hz, tramos de 20 ms):
cada inicio tras un silencio va al arranque real de la voz y dentro de la frase se respeta el orden y el reparto de Whisper
(sílabas separadas por los valles de energía). Precisión ≈ ±0,04 s.
Escribe 01_transcripcion/<toma>_alineado.json y comprueba que el texto coincide con Whisper.
Uso (desde video-003_high-academy): python3 alinear_palabras.py"""
import json, pathlib, re

T = pathlib.Path("01_transcripcion")
PALABRAS = {
    # «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.» (voz 0,62–6,04 s)
    "T1V3": [("Yo,", 0.62, 0.72), ("Miguel", 0.72, 0.98), ("Ugarte,", 0.98, 1.64), ("el", 1.66, 1.80), ("zorro", 1.84, 2.04),
             ("de", 2.10, 2.22), ("física,", 2.22, 2.98), ("te", 3.02, 3.14), ("doy", 3.14, 3.30), ("tres", 3.46, 3.64),
             ("ventajas", 3.66, 4.18), ("para", 4.20, 4.42), ("matricularte", 4.42, 5.02), ("en", 5.02, 5.34), ("High", 5.36, 5.56),
             ("Academy.", 5.62, 6.04)],
    # T2V3 repite la toma de T1V3 hasta 6,04 s; luego «Número 1. Profesores top con alto nivel académico.» (7,60–10,90 s)
    "T2V3": [("Número", 7.60, 8.00), ("1.", 8.00, 8.36), ("Profesores", 8.50, 9.02), ("top", 9.18, 9.32), ("con", 9.50, 9.62),
             ("alto", 9.62, 9.84), ("nivel", 9.92, 10.30), ("académico.", 10.42, 10.86)],
    # T2V3_1 (llegó después, 21-12-2026): la misma toma de «Número 1…» en 4K; es T2V3 adelantada 6,54 s (mismos valles de
    # energía). «Número 1.» 1,06–1,80; «Profesores» 1,96–2,44; «top» 2,64–2,78; «con alto» 2,96–3,30; «nivel» 3,38–3,76;
    # «académico» 3,88–4,32 (Whisper los da 0,2–0,3 s tarde: «académico» acaba en 4,76 con la voz ya en silencio).
    "T2V3_1": [("Número", 1.06, 1.44), ("1.", 1.44, 1.82), ("Profesores", 1.96, 2.46), ("top", 2.64, 2.80), ("con", 2.96, 3.08),
               ("alto", 3.08, 3.30), ("nivel", 3.38, 3.76), ("académico.", 3.88, 4.32)],
    # «Número 2, fichas y boletines actualizados.» (0,68–3,62 s)
    "T3V3": [("Número", 0.68, 1.30), ("2,", 1.68, 2.08), ("fichas", 2.14, 2.48), ("y", 2.48, 2.54), ("boletines", 2.54, 3.10),
             ("actualizados.", 3.12, 3.62)],
    # T4V3 (llegó para la v002, 21-12-2026; 720p vertical): «Número 3, grupos reducidos, solo 35 alumnos por salón, y un
    # ambiente motivador. No lo olvides, te espero en la academia más exclusiva del Cusco: High Academy.» (0,48–11,62 s)
    # Frases ubicadas transcribiendo con Whisper medium cada tramo entre pausas (0,30–2,33 «Número 3 grupos reducidos»;
    # 2,33–3,25 «solo 35»; 4,14–4,92 «por salón»; 4,90–5,82 «y un ambiente»; 5,60–6,80 «motivador»; 7,00–7,80 «No lo olvides»;
    # 7,85–8,40 «te espero»; 9,62–10,62 «…clusiva del Cusco»; 10,30–11,70 «Cusco High Academy») y las sílabas por los valles
    # de energía. Única corrección: «sólo» → «solo» (sin tilde, norma de la RAE desde 2010).
    "T4V3": [("Número", 0.48, 0.88), ("3,", 0.92, 1.12), ("grupos", 1.30, 1.62), ("reducidos,", 1.62, 2.16), ("solo", 2.44, 2.72),
             ("35", 2.80, 3.24), ("alumnos", 3.28, 3.96), ("por", 4.26, 4.44), ("salón,", 4.50, 4.80), ("y", 4.94, 5.02),
             ("un", 5.02, 5.12), ("ambiente", 5.14, 5.60), ("motivador.", 5.64, 6.64), ("No", 7.04, 7.16), ("lo", 7.16, 7.26),
             ("olvides,", 7.26, 7.70), ("te", 7.92, 8.02), ("espero", 8.16, 8.44), ("en", 8.50, 8.62), ("la", 8.62, 8.74),
             ("academia", 8.80, 9.40), ("más", 9.46, 9.56), ("exclusiva", 9.64, 10.28), ("del", 10.36, 10.48),
             ("Cusco:", 10.60, 10.76), ("High", 10.84, 11.06), ("Academy.", 11.20, 11.62)],
}
norm = lambda s: re.sub(r"[^\wáéíóúñ]", "", s.lower()).replace("3", "tres").replace("sólo", "solo")


def palabras_whisper(toma):
    """Palabras de Whisper (-ml 1): un trozo sin espacio delante continúa la palabra anterior («redu»+«cidos»)."""
    out = []
    for s in json.load(open(T / "whisper" / f"{toma}_whisper.json"))["transcription"]:
        t = s["text"]
        if not t.strip():
            continue
        if t.startswith(" ") or not out:
            out.append(t.strip())
        else:
            out[-1] += t.strip()
    return out

if __name__ == "__main__":
    for toma, pal in PALABRAS.items():
        w = palabras_whisper(toma)
        cola = [norm(x) for x in w][-len(pal):]
        assert cola == [norm(p[0]) for p in pal], (toma, cola)
        res = {"voz": [pal[0][1], pal[-1][2]], "palabras": [{"text": p, "start": a, "end": b} for p, a, b in pal]}
        json.dump(res, open(T / f"{toma}_alineado.json", "w"), ensure_ascii=False, indent=1)
        print(toma, " ".join(f"{p}[{a:.2f}]" for p, a, b in pal))
