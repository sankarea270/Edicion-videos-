"""Base del vídeo 5 v003: las cinco tomas de cámara con encuadre que sigue a la presentadora (posición de la cabeza medida cuadro a cuadro), acercamientos al ritmo de la voz y transiciones que nacen de los objetos 3D.
  T1→T2 una moneda tapa el cuadro y gira como una puerta (la pinta la composición; aquí solo cambia la toma) · T2→T3 la cámara persigue al carrito (barrido real con desenfoque) · T3→escena gráfica: la monta la composición ·
  escena→T5 las hojas pasan por delante (composición) · T5→T6 se entra por el eslabón que queda suelto (máscara renderizada en 3D). Sin tocar el color de las tomas.
Uso: python3 montar_v003.py <trabajo> cam                 → <trabajo>/cam.json (cámara por fotograma, para las piezas 3D y las siluetas)
     python3 montar_v003.py <trabajo> limpia a b           → fotogramas encuadrados sin transición (<trabajo>/cam/)
     python3 montar_v003.py <trabajo> base a b             → <trabajo>/base_aaaa.mp4      ·  ver f…  → <trabajo>/ver/
Las tomas son los segmentos ya cortados de 03_escenas/reel/assets/video (1080×1920); la voz no cambia de sitio."""
import os, sys, json, math, pathlib, subprocess, functools, numpy as np, cv2
cv2.setNumThreads(1); P = pathlib.Path(__file__).resolve().parent; T = pathlib.Path(sys.argv[1]); W, H = 1080, 1920; V = P / "03_escenas/reel/assets/video"
F0 = {1: 0, 2: 85, 3: 178, 5: 439, 6: 589}; ARCH = {1: "seg01_T1V5", 2: "seg02_T2V5", 3: "seg03_T3V5", 5: "seg05_T5V5", 6: "seg06_T6V5"}
ac = lambda f, a, b: max(0., min(1., (f - a) / (b - a))); sale = lambda k, n=4: 1 - (1 - k) ** n; entra = lambda k, n=3: k ** n; io = lambda k, n=3: .5 * (2 * k) ** n if k < .5 else 1 - .5 * (2 - 2 * k) ** n; lerp = lambda a, b, k: a + (b - a) * k
# cabeza medida cada 6 fotogramas: (alto de la cabeza, centro x)
CAB = {1: [(640, 545), (640, 545), (636, 555), (628, 562), (622, 566), (614, 559), (612, 553), (614, 541), (610, 526), (604, 512), (608, 510), (608, 513), (614, 512), (622, 499), (622, 491)],
       2: [(376, 535), (378, 545), (380, 550), (384, 551), (382, 551), (386, 551), (384, 546), (382, 544), (374, 538), (374, 529), (378, 522), (376, 529), (372, 543), (372, 566), (360, 600), (352, 634)],
       3: [(388, 529), (388, 531), (394, 532), (396, 535), (396, 535), (396, 534), (398, 529), (398, 523), (398, 515), (396, 510)],
       5: [(532, 586), (534, 598), (540, 592), (544, 579), (542, 564), (538, 552), (532, 542), (528, 541), (522, 549), (514, 561), (516, 569), (506, 573), (502, 570), (504, 558), (506, 547), (504, 532), (502, 512), (492, 510), (484, 519), (482, 538), (488, 563), (480, 572), (466, 559), (462, 547), (458, 552)],
       6: [(686, 546), (684, 550), (686, 548), (682, 533), (674, 520), (670, 511), (662, 511), (658, 513), (658, 519), (650, 532), (640, 547), (638, 558), (634, 559), (632, 555), (630, 545), (624, 529), (622, 521), (620, 519), (624, 523), (632, 539), (632, 539)]}
def _suave(k):
    a = np.array(CAB[k], float); n = (len(a) - 1) * 6 + 1; x = np.arange(-60, n + 60); q = np.stack([np.interp(x, np.arange(len(a)) * 6, a[:, j]) for j in (0, 1)], 1); g = np.exp(-.5 * (np.arange(-40, 41) / 9.) ** 2); g /= g.sum()
    return np.stack([np.convolve(np.pad(q[:, j], 40, mode="edge"), g, mode="valid") for j in (0, 1)], 1)
SU = {k: _suave(k) for k in CAB}; cab = lambda k, f: SU[k][int(np.clip(round(f - F0[k]) + 60, 0, len(SU[k]) - 1))]
# cámara: (fotograma, zoom, alto de la cabeza en pantalla, desplazamiento x de la cabeza, curva)
C = {1: [(0, 1.0, 640, 0, 0), (11, 1.10, 610, 0, "l"), (18, 1.50, 566, 0, "io"), (25, 1.54, 562, 0, "l"), (35, 1.20, 540, 0, "io"), (58, 1.24, 536, 0, "l"), (66, 1.42, 540, 0, "io"), (95, 1.50, 540, 0, "l")],
     2: [(78, 1.26, 480, 0, 0), (100, 1.06, 402, 0, "s"), (138, 1.10, 414, 0, "l"), (150, 1.03, 390, 0, "io"), (190, 1.06, 400, 0, "l")],
     3: [(170, 1.10, 430, 0, 0), (192, 1.05, 414, 0, "s"), (214, 1.07, 420, 0, "l"), (226, 1.01, 398, 0, "io"), (250, 1.0, 396, 0, "l")],
     5: [(430, 1.32, 570, 0, 0), (453, 1.14, 548, 20, "s"), (474, 1.17, 548, 10, "l"), (484, 1.07, 520, 0, "io"), (512, 1.09, 520, 0, "l"), (524, 1.34, 520, -20, "io"), (546, 1.38, 516, -20, "l"), (557, 1.05, 490, 0, "io"), (596, 1.10, 490, 0, "l")],
     6: [(578, 1.70, 600, 0, 0), (603, 1.40, 552, 0, "s"), (642, 1.46, 548, 0, "l"), (655, 1.28, 548, 0, "io"), (720, 1.33, 540, 0, "l")]}
CU = {"l": lambda k: k, "s": lambda k: sale(k, 4), "io": lambda k: io(k, 3), 0: lambda k: k}
def cam(k, f):
    """(zoom, centro x, centro y) en coordenadas de la toma."""
    L = C[k]; a = b = L[0]
    for a, b in zip(L, L[1:]):
        if f <= b[0]: break
    u = CU[b[4]](ac(f, a[0], b[0])); z, ht, dx = (lerp(a[j], b[j], u) for j in (1, 2, 3)); hy, hx = cab(k, f); return z, float(np.clip(hx - dx / z, 540 / z, W - 540 / z)), float(np.clip(hy + (960 - ht) / z, 960 / z, H - 960 / z))
@functools.lru_cache(8)
def toma(k):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(V / f"{ARCH[k]}.mp4"), "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], capture_output=True, check=True).stdout; return np.frombuffer(p, np.uint8).reshape(-1, H * 3 // 2, W)
def fuente(k, f):
    q = toma(k); n = f - F0[k]; m = len(q) - 1
    m = min(m, {3: 55, 6: 107}.get(k, m))      # los últimos cuadros de la 3 y tres de la 6 salieron movidos de cámara: se vuelve hacia atrás antes de llegar a ellos
    n = -n if n < 0 else 2 * m - n if n > m else n; return yuv(q[int(np.clip(n, 0, m))])      # fuera de la toma: ida y vuelta (solo dentro de una transición)
def yuv(q):      # BT.709 rango de vídeo → BGR
    y = q[:H].astype(np.float32) - 16; u = cv2.resize(q[H:H + H // 4].reshape(H // 2, W // 2), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) - 128; v = cv2.resize(q[H + H // 4:].reshape(H // 2, W // 2), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) - 128; y *= 1.16438
    return np.clip(np.dstack([y + 2.11240 * u, y - .21325 * u - .53291 * v, y + 1.79274 * v]) + .5, 0, 255).astype(np.uint8)
def placa(k, f, ex=1., dy=0):
    z, x, y = cam(k, f); z *= ex; x, y = float(np.clip(x, 540 / z, W - 540 / z)), float(np.clip(y + dy, 960 / z, H - 960 / z)); I = cv2.warpAffine(fuente(k, f), np.float32([[1 / z, 0, x - 540 / z], [0, 1 / z, y - 960 / z]]), (W, H), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    if z > 1.08: b = cv2.GaussianBlur(I, (0, 0), 1.1 * z); I = cv2.addWeighted(I, 1 + .55 * min(1, (z - 1.0) / .4), b, -.55 * min(1, (z - 1.0) / .4), 0)      # recupera el detalle al acercar
    return I
def barre(I, k): k = int(abs(k)) | 1; return cv2.blur(cv2.blur(I, (k, 1)), (max(1, k // 3) | 1, 1)) if k > 2 else I
def lado(A, B, s, ds, sol=260):
    r = np.linspace(0, 1, sol)[None, :, None]; j = (A[:, W - sol:] * (1 - r) + B[:, :sol] * r).astype(np.uint8); X = np.concatenate([A[:, :W - sol], j, B[:, sol:]], 1); L = X.shape[1] - W; p = 560; X = cv2.copyMakeBorder(X, 0, 0, p, p, cv2.BORDER_REFLECT_101); X = barre(X, ds * L * .5); x = p + s * L
    return cv2.warpAffine(X, np.float32([[1, 0, x], [0, 1, 0]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
def radial(I, a, c=(540, 760)):
    if a < .004: return I
    n = int(min(41, 9 + a * 90)); S = np.zeros((H, W, 3), np.float32)
    for j in range(n): z = 1 + a * j / (n - 1); S += cv2.warpAffine(I, np.float32([[z, 0, c[0] * (1 - z)], [0, z, c[1] * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (S / n).astype(np.uint8)
EC = (589 - 9, 589 + 5)      # fotogramas del eslabón (renders ESL y HUE de escenas_v003.py)
def capa(d, f): i = cv2.imread(str(T / f"w/{d}/{f:04d}.png"), -1).astype(np.float32); a = i[..., 3:]; i[..., :3] *= a / 255; i = cv2.GaussianBlur(i, (0, 0), .8); return np.dstack([i[..., :3] * 255 / np.maximum(i[..., 3:], 1), i[..., 3]]).clip(0, 255)
def cuadro(f):
    if f < 84: return placa(1, f)
    if f < 171: return placa(2, f)
    if f < 186: g = lambda f: io(ac(f, 170, 186), 3); return lado(placa(2, f), placa(3, f), g(f), g(f + .5) - g(f - .5))
    if f < 340: return placa(3, min(f, 262))
    if f < EC[0]: return placa(5, f)
    if f < EC[1] and not os.environ.get("SIN_ESLABON"):      # se entra por el eslabón (la variable es solo para pruebas)
        m = capa("hueco", f)[..., 3:].astype(np.float32) / 255; e = capa("eslabon", f).astype(np.float32); a = e[..., 3:] / 255; A = radial(placa(5, f), .30 * entra(ac(f, EC[0], EC[1]), 1.6), (540, 1180)).astype(np.float32); B = placa(6, f).astype(np.float32); I = A * (1 - m) + B * m; return np.clip(I * (1 - a) + e[..., :3] * a, 0, 255).astype(np.uint8)
    return placa(6, f)
if __name__ == "__main__":
    que = sys.argv[2]
    if que == "cam": json.dump({f: [k, *map(lambda v: round(v, 4), cam(k, f))] for f in range(0, 720) for k in [max(q for q in F0 if F0[q] <= max(f, 0))] }, open(T / "cam.json", "w")); print("ok")
    elif que == "limpia":
        (T / "cam").mkdir(exist_ok=True); a, b = map(int, sys.argv[3:5]); k = max(q for q in F0 if F0[q] <= a + 8)
        for f in range(a, b): cv2.imwrite(str(T / f"cam/{f:04d}.jpg"), placa(k, f), [1, 97])
        print("ok", a, b)
    elif que == "ver": (T / "ver").mkdir(exist_ok=True); [cv2.imwrite(str(T / f"ver/{int(f):04d}.jpg"), cv2.resize(cuadro(int(f)), (360, 640), interpolation=cv2.INTER_AREA), [1, 90]) for f in sys.argv[3:]]
    else:
        a, b = map(int, sys.argv[3:5]); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-g", "15", "-threads", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(T / f"base_{a:04d}.mp4")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(cuadro(f).tobytes())
        p.stdin.close(); assert p.wait() == 0; print("ok", a, b)
