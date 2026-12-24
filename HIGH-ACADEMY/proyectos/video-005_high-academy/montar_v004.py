"""Montaje del vídeo 5, v004: el de la v003 con labios y voz en sincronía y tomas de enlace para fundir un plano con el siguiente.
- 10,2–12,0 «mi método no es moda» y 18,0–19,2 «ven con el verdadero»: eran tomas de apoyo en que mira a cámara sin hablar. Ahora es la toma en que
  dice esas frases (T3V5 y T4V5), así que la boca coincide con la voz.
- 15,0–16,2 «física de verdad»: otro trozo de la misma toma de la pizarra, en que mira y señala los apuntes (no se le ve hablar otra cosa).
- 1,8–3,0: la franja de arriba usa otro trozo, para no repetir el de «física».
- pre_NN: los fotogramas anteriores a cada plano; se funden sobre el final del plano de antes para que el cambio sea continuo.
La voz no cambia (voz_v001.wav). Uso (desde la carpeta del proyecto): python3 montar_v004.py [clip…]"""
import json, subprocess, pathlib, sys
B = "../../brutos/video-005/"; V = pathlib.Path("03_escenas/reel/assets/video"); e = json.load(open("edl_v003.json")); S = {s["seg"]: s for s in e["segmentos"]}
S[3]["clip"], S[8]["clip"] = "p03b_T1", "p08b_T3"
S[7].update(clip="p07b_T3", archivo="T3V5.MP4", desde=1.1, velocidad=1); S[12].update(clip="p12b_T4", archivo="T4V5.MP4", desde=4.8, velocidad=1); S[10].update(clip="p10b_C0642", desde=2.95, velocidad=.6)
PRE = {4: (13, .6), 6: (12, 1), 9: (18, 1), 14: (15, 1), 16: (14, 1), 17: (12, .6)}      # fotogramas de enlace antes de cada plano y su velocidad
e["enlaces"] = {str(k): v[0] for k, v in PRE.items()}; json.dump(e, open("edl_v004.json", "w"), indent=1, ensure_ascii=False)
ruta = lambda f: B + ("tomas/" if f.startswith("T") else "apoyo/") + f
L = [(S[n]["clip"], ruta(S[n]["archivo"]), S[n]["desde"], round(S[n]["duracion"] * 30), S[n]["velocidad"]) for n in (7, 10, 12)] + [("p02d_C0642", ruta("C0642.MP4"), 1.98, 36, .8)]
L += [(f"pre_{n:02d}", ruta(S[n]["archivo"]), S[n]["desde"] - k / 30 * v, k, v) for n, (k, v) in PRE.items()]
if len(sys.argv) > 1: L = [x for x in L if x[0] in sys.argv[1:]]
def orden(clip, f, a, n, v):
    vf = (f"setpts=(PTS-STARTPTS)/{v}," if v != 1 else "") + "scale=1296:-2:flags=lanczos,fps=30"
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a):.4f}", "-i", f, "-an", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-g", "15",
                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(V / f"{clip}.mp4")])
for i in range(0, len(L), 3): assert not any(p.wait() for p in [orden(*x) for x in L[i:i + 3]])
for x in L: print(x[0], x[3], subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(V / f"{x[0]}.mp4")], capture_output=True, text=True).stdout.strip())
