"""Pulso de la música del vídeo 2 (Mixkit «Games Worldbeat», ~117 BPM, tonalidad sol mixolidio).
- Calcula los golpes con librosa y guarda ritmo.json (beats en segundos del tema).
- Elige OFFSET (desde qué segundo del tema empieza la música) para que los cortes del montaje caigan sobre golpes.
- snap(t): lleva un evento (efecto o entrada de un titular) al medio golpe más cercano si está a ≤0,13 s; si no, lo deja.
Uso: python3 02_recursos/audio/ritmo.py (desde video-002_high-academy) para regenerar ritmo.json."""
import json, pathlib
import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
J = AQUI / "ritmo.json"
ESCALA = {7, 9, 11, 0, 2, 4, 5}   # sol mixolidio (cromagrama del tema: G, D, F, A, C fuertes)


def calcular():
    import librosa
    y, sr = librosa.load(str(AQUI / "mixkit/musica_games_worldbeat.mp3"), sr=22050)
    tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
    beats = [float(b) for b in beats]
    edl = json.load(open(AQUI.parent.parent / "edl.json"))
    cortes = [s["inicio"] for s in edl["segmentos"][1:]] + [edl["fin_voz"]]
    b = np.array(beats)
    def coste(off):
        g = b - off
        return sum(np.min(np.abs(g - c)) for c in cortes)
    offs = np.arange(0, 2.0, 0.005)
    off = float(offs[int(np.argmin([coste(o) for o in offs]))])
    json.dump({"tempo": float(np.atleast_1d(tempo)[0]), "offset": round(off, 3), "beats": beats, "cortes": cortes}, open(J, "w"), indent=1)
    return off


def datos():
    if not J.exists():
        calcular()
    return json.load(open(J))


def grid(media=True):
    d = datos(); b = np.array(d["beats"]) - d["offset"]
    if media:
        b = np.sort(np.concatenate([b, (b[:-1] + b[1:]) / 2]))
    return b[b >= 0]


def snap(t, tol=0.13):
    g = grid(); k = g[np.argmin(np.abs(g - t))]
    return round(float(k), 3) if abs(k - t) <= tol else round(float(t), 3)


if __name__ == "__main__":
    off = calcular(); d = datos(); g = grid(False)
    print("tempo", round(d["tempo"], 1), "offset", off)
    for c in d["cortes"]:
        print("corte", c, "golpe más cercano", round(float(g[np.argmin(np.abs(g - c))]), 3))
