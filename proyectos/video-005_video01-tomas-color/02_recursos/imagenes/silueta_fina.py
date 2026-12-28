"""Silueta fina del presentador (v004): sustituye a silueta.py en la toma 1, donde el modelo rápido no detectaba bien el pelo detrás de «meses» y «nadie».
Paso 1, máscaras: birefnet-portrait sobre un recorte cuadrado de cabeza y hombros (así el pelo recibe toda la resolución del modelo), un fotograma sí y otro no.
Paso 2, montaje: las intermedias se obtienen moviendo las vecinas con flujo óptico (nada de fundidos, que dejan fantasmas); el borde se limpia del color del fondo.
Uso (desde la carpeta del proyecto): python3 02_recursos/imagenes/silueta_fina.py mascaras CARPETA   ·   python3 02_recursos/imagenes/silueta_fina.py montar CARPETA
Salida: 03_escenas/reel/assets/video/T1V1_sil_v004.webm (VP9 alfa, 1080×1920, fotogramas 0–125 del clip)."""
import sys, time, pathlib, subprocess, numpy as np, cv2
CLIP = "03_escenas/reel/assets/video/T1V1.mp4"; SAL = "03_escenas/reel/assets/video/T1V1_sil_v004.webm"
X, Y, L, N = 210, 360, 1200, 126
paso, D = sys.argv[1], pathlib.Path(sys.argv[2]); D.mkdir(parents=True, exist_ok=True)
CL = sorted(set(range(0, N, 2)) | {N - 1})

def fotogramas():
    cap = cv2.VideoCapture(CLIP); return [cap.read()[1] for _ in range(N)]

if paso == "mascaras":
    from PIL import Image
    import onnxruntime as ort
    from rembg import new_session, remove
    F = [f[Y:Y + L, X:X + L].copy() for f in fotogramas()]
    o = ort.SessionOptions(); o.intra_op_num_threads = 4; o.enable_cpu_mem_arena = False; o.enable_mem_pattern = False
    s = new_session("birefnet-portrait", sess_opts=o)
    for k in sorted(CL, key=lambda k: (k < 40, k)):        # primero «meses» y «nadie»
        q = D / f"m{k:03d}.png"
        if q.exists(): continue
        t = time.time(); m = np.asarray(remove(Image.fromarray(F[k][..., ::-1]), session=s, only_mask=True).convert("L")); cv2.imwrite(str(q), m); print(k, round(time.time() - t, 1), flush=True)
    print("ok máscaras", len(CL)); sys.exit()

from pymatting import estimate_foreground_ml
F = fotogramas(); G = [cv2.cvtColor(f[Y:Y + L, X:X + L], cv2.COLOR_BGR2GRAY) for f in F]
M = {k: cv2.imread(str(D / f"m{k:03d}.png"), 0).astype(np.float32) / 255 for k in CL}
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy, xx = np.mgrid[0:L, 0:L].astype(np.float32)
def lleva(k, a): f = dis.calc(G[k], G[a], None); return cv2.remap(M[a], xx + f[..., 0], yy + f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
for k in range(N):
    if k not in CL: M[k] = (lleva(k, k - 1) + lleva(k, k + 1)) / 2
# estabiliza el borde: cada máscara se promedia con las vecinas llevadas a su sitio (sin retraso ni estela)
M2 = [M[k] if k in (0, N - 1) else .5 * M[k] + .25 * (lleva(k, k - 1) + lleva(k, k + 1)) for k in range(N)]
W, H = 1080, 1920
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "10",
                      "-row-mt", "1", "-cpu-used", "3", "-auto-alt-ref", "0", "-g", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", SAL], stdin=subprocess.PIPE)
baja = np.clip((np.arange(L, dtype=np.float32)[::-1, None]) / 60, 0, 1)      # el recorte se desvanece en su borde inferior (ahí ya no hay texto)
lado = np.clip(np.minimum(np.arange(L), np.arange(L)[::-1]).astype(np.float32)[None] / 40, 0, 1)
for k in range(N):
    f = F[k]; c = f[Y:Y + L, X:X + L].astype(np.float64) / 255; m = M2[k]
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); g = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); m = m * cv2.dilate((lab == g).astype(np.uint8), np.ones((9, 9), np.uint8))
    a = np.clip((m - .18) / .74, 0, 1)
    z = slice(0, 760); fg = c.copy(); fg[z] = estimate_foreground_ml(c[z], np.clip(m[z], 0, 1).astype(np.float64))
    s = (m > .97).astype(np.float64); w = cv2.GaussianBlur(s, (0, 0), 9) + 1e-4; loc = cv2.GaussianBlur(fg * s[..., None], (0, 0), 9) / w[..., None]
    t = np.clip((1 - a) * 1.3, 0, 1)[..., None]; fg = np.where((fg > loc) & (w[..., None] > .02), fg * (1 - t) + loc * t, fg)
    rgb = f.copy(); rgb[Y:Y + L, X:X + L] = np.where(a[..., None] < 1, (fg * 255).round().clip(0, 255), rgb[Y:Y + L, X:X + L]).astype(np.uint8)
    al = np.zeros(f.shape[:2], np.float32); al[Y:Y + L, X:X + L] = a * baja * lado
    rgb = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_AREA); al = cv2.resize(al, (W, H), interpolation=cv2.INTER_AREA)
    p.stdin.write(np.dstack([rgb, (al * 255).round().clip(0, 255).astype(np.uint8)]).tobytes())
p.stdin.close(); p.wait(); print("ok", SAL, N)
