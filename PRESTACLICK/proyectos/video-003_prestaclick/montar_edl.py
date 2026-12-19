"""EDL del vídeo 3 de Prestaclick: cada toma recortada por la voz (entrada ≈ 0,1 s antes de la primera palabra, salida tras la última,
fin medido por energía). T5 es voz en off (mano y plaza): solo se usa su audio, con una escena gráfica encima.
Correcciones evidentes de la transcripción: «PrestaClip/PrestaClick» → Prestaclick, «2.000» → dos mil, «Ylo» → Y lo, «Ysi» → Y si,
«Suscríbenos» → Escríbenos (contexto: «escríbenos y descubre cuánto podemos prestarte»).
Uso (desde video-003_prestaclick): python3 montar_edl.py"""
import json
CORTES = [("T1V1", 0.65, 6.20), ("T2V1", 0.58, 7.90), ("T3V1", 0.58, 3.15), ("T4V1", 0.65, 3.15), ("T5V1off", 0.40, 6.70), ("T6V1", 1.18, 5.35)]
CORR = {"PrestaClip": "Prestaclick", "PrestaClick.": "Prestaclick.", "2.000": "dos mil", "Ylo": "Y lo", "Ysi": "Y si", "Suscríbenos": "Escríbenos"}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b) in enumerate(CORTES, 1):
    d = round(b - a, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4)})
    for w in json.load(open(f"01_transcripcion/{toma}_palabras.json")):
        if a - 0.05 <= w["start"] < b:
            palabras.append({"text": CORR.get(w["text"], w["text"]), "start": round(t + w["start"] - a, 3),
                             "end": round(min(t + w["end"] - a, t + d), 3), "seg": k, "local": round(w["start"] - a, 3)})
    t += d
json.dump({"segmentos": segs, "fin_voz": round(t, 4)}, open("edl.json", "w"), indent=1)
json.dump(palabras, open("01_transcripcion/palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
print(round(t, 3)); [print(s["seg"], s["toma"], s["inicio"], s["duracion"], " ".join(f"{p['text']}[{p['local']}]" for p in palabras if p["seg"] == s["seg"])) for s in segs]
