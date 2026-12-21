"""v016: meme 1 (Derbez «¡Ah, caray! Eso sí me interesa.») sin imagen congelada.

Pedido del cliente sobre v015: «se da el audio completo pero el video no». En v011 la imagen se congelaba en 212,50 s
porque a 212,617 s entra otra toma de la película. Ahora la imagen avanza a velocidad normal de 210,85 a 211,60 y el
tramo 211,60–212,61 (último cuadro de Derbez antes del corte) se ralentiza al 72,7 % para cubrir hasta 212,99, el final
del audio. El audio no cambia (el de v011). Resto igual que edl_v015.json.
Uso (desde video-002_high-academy): python3 montar_v016.py"""
import json, shutil, subprocess, pathlib
SRC = "02_recursos/memes_recopilacion/fuente/recopilacion_con_audio.mp4"
V = pathlib.Path("03_escenas/reel/assets/video"); AUD = pathlib.Path("02_recursos/audio")
e = json.load(open("edl_v015.json")); m = [s for s in e["segmentos"] if s["seg"] == 2][0]
A, B, C, FIN = 210.85, 211.60, 212.61, round(m["entrada"] + m["duracion"], 3)   # FIN = 212.99
f = (FIN - B) / (C - B)
vf = (f"[0:v]trim={A}:{B},setpts=PTS-STARTPTS[a];[0:v]trim={B}:{C},setpts=(PTS-STARTPTS)*{f:.4f}[b];"
      f"[a][b]concat=n=2:v=1,crop=960:720:200:0,scale=1080:810:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=0.1[v]")
nom = "m02_MEMEinteresa_v016"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "209.5", "-i", SRC, "-filter_complex",
                vf.replace(f"trim={A}", f"trim={A-209.5:.3f}").replace(f":{B}", f":{B-209.5:.3f}").replace(f"trim={B}", f"trim={B-209.5:.3f}").replace(f":{C}", f":{C-209.5:.3f}"),
                "-map", "[v]", "-t", str(m["duracion"]), "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-an", str(V / f"{nom}.mp4")], check=True)
for suf in ("", "_voz"):
    shutil.copyfile(AUD / f"{m['clip']}{suf}.wav", AUD / f"{nom}{suf}.wav")
m.update({"clip": nom, "imagen_hasta": C, "imagen_congelada": False, "imagen_ralentizada": {"desde": B, "hasta": C, "factor": round(1 / f, 3)}})
e["base"] = "edl_v015.json"; e.pop("desplazamientos_v015", None)
json.dump(e, open("edl_v016.json", "w"), ensure_ascii=False, indent=1)
print(nom, round(f, 4), [(s["seg"], s["clip"], s["inicio"], s["duracion"]) for s in e["segmentos"]])
