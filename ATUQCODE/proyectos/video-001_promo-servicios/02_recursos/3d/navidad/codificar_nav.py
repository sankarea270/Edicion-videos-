"""Pasa los fotogramas de Blender/OpenCV a vídeo para la composición: WebM VP9 con alfa (objetos) o MP4 (planos completos).
Suaviza el borde de la sombra del suelo para que no se note el rectángulo. Uso: python3 codificar.py CARPETA_FOTOGRAMAS SALIDA nombre…"""
import sys, subprocess, pathlib, cv2, numpy as np
E, S = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
# nombre: carpeta, primer fotograma, ancho, alto, difuminado (arriba, abajo, lados), salida
D = {"tienda": ("bl/n_tienda", 0, 1080, 1300, (0, 160, 60), "webm"), "muro": ("bl/n_muro", 0, 1080, 1500, (0, 0, 0), "webm"), "laptop": ("bl/n_laptop", 0, 1340, 1489, (0, 160, 40), "webm"),
     "linea": ("bl/n_linea", 0, 1080, 1400, (0, 170, 60), "webm"), "gato_mal": ("bl/n_gato_mal", 0, 1188, 1430, (0, 0, 0), "webm"), "gato_sol": ("bl/n_gato_sol", 42, 1188, 1430, (0, 170, 60), "webm"),
     "maquina": ("bl/n_maquina", 0, 1400, 1556, (0, 200, 0), "webm"), "idea": ("bl/n_idea", 0, 1200, 1333, (0, 170, 60), "webm"), "movil": ("tel/f", 0, 1080, 1500, (0, 0, 0), "webm"),
     "poster": ("bl/n_poster", 0, 1080, 1920, (0, 0, 0), "mp4"), "hoyo_a": ("hoyo/f/a_", 0, 1080, 1920, (0, 0, 0), "mp4"), "hoyo_b": ("hoyo/f/b_", 0, 1080, 1920, (0, 0, 0), "mp4")}
for n in sys.argv[3:]:
    d, f0, w, h, (ar, ab, la), ext = D[n]; fs = sorted((E / d).parent.glob("a_*.png" if n == "hoyo_a" else "b_*.png")) if "hoyo" in n else [p for p in sorted((E / d).glob("*.png")) if int(p.stem) >= f0]
    nums = [int(p.stem.split("_")[-1]) for p in fs]; assert nums == list(range(nums[0], nums[0] + len(nums))) and nums[0] == f0, (n, "faltan fotogramas", nums[:3], len(nums))
    r = np.ones((h, w), np.float32)
    if ab: r *= np.clip((h - 1 - np.arange(h)) / ab, 0, 1)[:, None] ** 1.2
    if la: x = np.minimum(np.arange(w), w - 1 - np.arange(w)) / la; r *= np.clip(x, 0, 1)[None]
    corte = np.clip((np.arange(h) - 90) / 140, 0, 1).astype(np.float32)[:, None] if n == "idea" else 1.0   # el hilo del adorno se desvanece antes de llegar al texto
    sal = S / f"{n}.{ext}"
    if ext == "webm": args = ["-pix_fmt", "bgra"], ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-crf", "12", "-b:v", "0", "-cpu-used", "4", "-row-mt", "1", "-auto-alt-ref", "0", "-g", "30"]
    else: args = ["-pix_fmt", "bgr24"], ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "10", "-preset", "fast", "-g", "15", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-s", f"{w}x{h}", "-r", "30", *args[0], "-i", "-", *args[1], str(sal)], stdin=subprocess.PIPE)
    for f in fs:
        m = cv2.imread(str(f), cv2.IMREAD_UNCHANGED).astype(np.float32); al = m[..., 3:] / 255 if m.shape[2] == 4 else np.ones_like(m[..., :1])
        o = cv2.resize(np.dstack([m[..., :3] * al, al]), (w, h), interpolation=cv2.INTER_CUBIC if m.shape[1] < w else cv2.INTER_AREA); a = np.clip(o[..., 3:], 0, 1)
        if ext == "mp4": o = o[..., :3] + (1 - a) * np.array([7, 3, 2], np.float32); p.stdin.write(np.clip(o + .5, 0, 255).astype(np.uint8).tobytes()); continue
        c = np.where(a > .004, o[..., :3] / np.maximum(a, .004), 0); obj = np.clip((c.max(axis=2) - 6) / 30, 0, 1); k = r + (1 - r) * obj if la or ab else r   # solo se difumina la sombra (negra), no el objeto
        p.stdin.write(np.clip(np.dstack([c, a[..., 0] * k * corte * 255]) + .5, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait(); print(n, len(fs), sal.stat().st_size // 1024, "KB")
