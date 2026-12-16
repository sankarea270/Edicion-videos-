"""Ajusta el inicio de cada palabra al arranque de energía más cercano (±0,3 s) en su segmento de voz (vídeo 1, material V1).
Parakeet da a veces los primeros tiempos de una toma adelantados 0,2–0,6 s; los cambios del montaje se sincronizan
con los arranques reales de la voz. Entrada: segmentos/segNN_palabras.json + 02_recursos/audio/segNN_TN.wav.
Salida: palabras_montaje.json (tiempos locales de cada toma y absolutos del montaje)."""
import json, subprocess, numpy as np
E = json.load(open("edl.json"))["segmentos"]
FIX = {"Habita.p": "Habita.pe", "propia": "propiedad", "Ytercero,": "Y tercero,", "Tu": "¿Tu", "compra,": "compra?", "quizá": "Quizá"}
SR = 48000; H = 0.01
out = []
for s in E:
    n = s["seg"]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"02_recursos/audio/seg{n:02d}_T{n}.wav", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    w = int(0.02 * SR); h = int(H * SR)
    db = np.array([20 * np.log10(np.sqrt((x[k:k + w] ** 2).mean()) + 1e-9) for k in range(0, len(x) - w, h)])
    # arranques: el nivel sube ≥ 8 dB respecto al mínimo de los 120 ms anteriores y supera el umbral de voz
    thr = np.percentile(db, 60) - 14
    ons = [k * H for k in range(12, len(db)) if db[k] > thr and db[k] - db[k - 12:k].min() >= 8 and db[k - 1] <= db[k]]
    # quedarse con el primer fotograma de cada subida
    on2 = []
    for o in ons:
        if not on2 or o - on2[-1] > 0.08: on2.append(o)
    words = json.load(open(f"01_transcripcion/segmentos/seg{n:02d}_palabras.json"))
    prev = -1
    for wd in words:
        t = wd["start"]
        cands = [o for o in on2 if abs(o - t) <= 0.3 and o > prev + 0.05]
        t2 = min(cands, key=lambda o: abs(o - t)) if cands else max(t, prev + 0.05)
        prev = t2
        txt = FIX.get(wd["text"], wd["text"]); txt = txt[0].upper() + txt[1:] if not out or out[-1]["seg"] != n else txt
        out.append({"seg": n, "text": txt, "asr": round(wd["start"], 3), "local": round(t2, 3),
                    "t": round(t2 + s["inicio"], 3)})
json.dump(out, open("01_transcripcion/palabras_montaje.json", "w"), indent=1, ensure_ascii=False)
for n in range(1, 7):
    print(n, " ".join(f"{w['text']}[{w['local']:.2f}{'*' if abs(w['local']-w['asr'])>0.06 else ''}]" for w in out if w["seg"] == n))
