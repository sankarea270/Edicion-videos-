"""v004 · La composición de la v002 (la imagen no cambia) con el audio corregido de la v004.
Uso (desde 03_escenas/reel): python3 construir_v004.py  → index.html y compositions/ de la v002 con mezcla_v004.wav"""
import pathlib, runpy
runpy.run_path("construir_v002.py", run_name="__main__")
p = pathlib.Path("index.html"); s = p.read_text(); assert "mezcla_v002.wav" in s; p.write_text(s.replace("mezcla_v002.wav", "mezcla_v004.wav")); print("ok index.html · v004")
