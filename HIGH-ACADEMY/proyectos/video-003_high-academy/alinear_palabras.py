"""High Academy vídeo 3 · alineado de palabras de las tres tomas (antes de montar).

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
}
norm = lambda s: re.sub(r"[^\wáéíóúñ]", "", s.lower()).replace("3", "tres")

if __name__ == "__main__":
    for toma, pal in PALABRAS.items():
        w = [s["text"].strip() for s in json.load(open(T / "whisper" / f"{toma}_whisper.json"))["transcription"] if s["text"].strip()]
        cola = [norm(x) for x in w][-len(pal):]
        assert cola == [norm(p[0]) for p in pal], (toma, cola)
        res = {"voz": [pal[0][1], pal[-1][2]], "palabras": [{"text": p, "start": a, "end": b} for p, a, b in pal]}
        json.dump(res, open(T / f"{toma}_alineado.json", "w"), ensure_ascii=False, indent=1)
        print(toma, " ".join(f"{p}[{a:.2f}]" for p, a, b in pal))
