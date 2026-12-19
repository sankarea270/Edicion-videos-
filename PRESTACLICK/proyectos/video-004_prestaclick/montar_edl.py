"""EDL del vídeo 4 de Prestaclick: cada toma recortada por la voz (entrada ≈ 0,08 s antes del arranque de energía de la primera
palabra, salida tras la última, fin medido por energía 200–3500 Hz). T4 es voz en off (mano, árboles y plaza grabados con el
móvil): solo se usa su audio, con una escena gráfica encima (igual que la toma off del vídeo 3).
T2 se corta en 2,68 s: lo que suena a 3,4 s (tono grave, otra voz o ruido) queda fuera.
T4 y T6 se cortan tras la consonante final (banda 3–12 kHz): la «s» de «innecesarias» llega a 6,74 s y la «k» de «click» a 3,48 s.
T6 sigue 0,34 s más en silencio (hasta 3,82 s, antes del desenfoque del final de la toma) para que «click» se vea antes del cierre;
T5 sigue 0,30 s (hasta 5,98 s: sonríe en silencio) para que «de pago» y el aviso «Próximo pago» se lean.
Correcciones evidentes de la transcripción (Whisper y Parakeet coinciden en el error): «cota» → cuota, «présemos» → préstamos,
«PrestaClick» → Prestaclick.
Uso (desde video-004_prestaclick): python3 montar_edl.py"""
import json
CORTES = [("T1V4_2", 0.47, 3.66), ("T2V4_2", 0.42, 2.68), ("T3V4_2", 0.47, 3.55), ("T4V4off", 0.33, 6.76), ("T5V4_2", 0.32, 5.98), ("T6V4_2", 0.52, 3.82)]
CORR = {"cota": "cuota", "présemos": "préstamos", "PrestaClick.": "Prestaclick.", "PrestaClick": "Prestaclick"}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b) in enumerate(CORTES, 1):
    d = round(b - a, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4)})
    for w in json.load(open(f"01_transcripcion/{toma}_palabras.json")):
        if a - 0.05 <= w["start"] < b:
            palabras.append({"text": CORR.get(w["text"], w["text"]), "start": round(t + max(w["start"], a) - a, 3),
                             "end": round(min(t + w["end"] - a, t + d), 3), "seg": k, "local": round(max(w["start"], a) - a, 3)})
    t += d
json.dump({"segmentos": segs, "fin_voz": round(t, 4)}, open("edl.json", "w"), indent=1)
json.dump(palabras, open("01_transcripcion/palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
print(round(t, 3)); [print(s["seg"], s["toma"], s["inicio"], s["duracion"], " ".join(f"{p['text']}[{p['local']}]" for p in palabras if p["seg"] == s["seg"])) for s in segs]
