"""Base del vídeo 6 v001: las tomas de cámara (brutos 4K, solo lectura) con cortes al pulso, reencuadre suave que sigue su cabeza y zooms con intención. Sin tocar el color.
Las tomas en off (T4 y T7) solo dan la voz: debajo va la propia plaza muy desenfocada y oscurecida, como fondo de estudio.
Transiciones hechas aquí: T5→T6 acelerón de cámara · T8→cierre, la cámara sube al cielo y baja la imagen oficial. T2→T3 barrido de luz · T7→T8 trazo de firma (firma_0987.webm). El papel que se rasga y el portón van en construir_v001.py.
Uso: python3 montar_v001.py <trabajo> base a b → <trabajo>/base_aaaa.mp4 · python3 montar_v001.py <trabajo> camara a b → <trabajo>/cam/*.jpg · … firma · … ver f1 f2 …"""
import json, subprocess, sys, math, functools, pathlib, numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
cv2.setNumThreads(1); P = pathlib.Path(__file__).resolve().parent; J = json.load(open(P / "edl.json")); E = {s["seg"]: s for s in J["segmentos"]}; B = P.parents[1] / "brutos/video-006_material-v6"; W, H = 1080, 1920; T = pathlib.Path(sys.argv[1]); SW, SH = 1620, 2880; CI = J["cierre"]
ac = lambda f, a, b: max(0., min(1., (f - a) / (b - a))); sale = lambda k, n=4: 1 - (1 - k) ** n; entra = lambda k, n=3: k ** n; io = lambda k, n=3: .5 * (2 * k) ** n if k < .5 else 1 - .5 * (2 - 2 * k) ** n; lerp = lambda a, b, k: a + (b - a) * k
class Toma:
    def __init__(s, k, ini): s.n, s.M = max(0, ini), {}; s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{s.n / 30:.4f}", "-i", str(B / f"T{k}V6.mp4"), "-vf", f"scale={SW}:{SH}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); s.u = s.n - 1
    def __call__(s, n):
        n = max(s.n, int(n))
        while s.u < n:
            b = s.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: return s.M[s.u]
            s.u += 1; s.M[s.u] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3)
            for q in [q for q in s.M if q < s.u - 4]: del s.M[q]
        return s.M[max(n, min(s.M))]
A_ = {}
def toma(k, n):
    if k not in A_: A_[k] = Toma(k, int(n) - 3)
    return A_[k](n)
CAB = {int(k[1:]): gaussian_filter1d(np.float32(v), 13, axis=0, mode="nearest") for k, v in json.load(open(P / "01_transcripcion/cabeza.json")).items()}
# (fotograma, zoom, altura de su cabeza en pantalla, curva)
Z = {1: [(0, 1.62, 640, 0), (15, 1.14, 520, "s"), (58, 1.18, 524, "l"), (72, 1.36, 560, "io"), (124, 1.42, 566, "l")],
     2: [(116, 1.30, 600, 0), (134, 1.10, 520, "s"), (174, 1.13, 522, "l"), (188, 1.32, 552, "io"), (225, 1.35, 556, "l"), (240, 1.14, 530, "io"), (262, 1.16, 530, "l")],
     3: [(250, 1.42, 640, 0), (272, 1.16, 540, "s"), (296, 1.19, 542, "l"), (310, 1.38, 560, "io"), (330, 1.40, 560, "l"), (344, 1.22, 540, "io"), (374, 1.26, 544, "l")],
     5: [(562, 1.02, 500, 0), (580, 1.16, 512, "s"), (606, 1.19, 514, "l"), (618, 1.06, 500, "io"), (660, 1.08, 502, "l"), (674, 1.20, 516, "io"), (720, 1.24, 520, "l")],
     6: [(700, 1.50, 600, 0), (722, 1.18, 540, "s"), (744, 1.21, 542, "l"), (758, 1.40, 566, "io"), (770, 1.41, 566, "l"), (784, 1.16, 540, "io"), (826, 1.20, 544, "l")],
     8: [(988, 1.42, 640, 0), (1008, 1.14, 530, "s"), (1034, 1.17, 532, "l"), (1048, 1.02, 520, "io"), (1108, 1.06, 524, "l"), (1122, 1.32, 556, "io"), (1180, 1.38, 560, "l")]}
CU = {"l": lambda k: k, "s": lambda k: sale(k, 4), "io": lambda k: io(k, 3), 0: lambda k: k}
def cam(k, f):
    L = Z[k]; z, y = L[0][1:3] if f <= L[0][0] else L[-1][1:3]
    for a, b in zip(L, L[1:]):
        if a[0] < f <= b[0]: u = CU[b[3]](ac(f, a[0], b[0])); z, y = lerp(a[1], b[1], u), lerp(a[2], b[2], u); break
    c = CAB[k]; hx, hy = c[min(len(c) - 1, max(0, int(round(f - E[k]["desfase"]))))]; cx, cy = hx, hy + (960 - y) / z; return z, min(max(cx, 540 / z), W - 540 / z), min(max(cy, 960 / z), H - 960 / z)
def aplica(I, z, x, y): e = SW / W; m = np.float32([[e / z, 0, (x - 540 / z) * e], [0, e / z, (y - 960 / z) * e]]); m[:, 2] += (e / z - 1) / 2; return cv2.warpAffine(I, m, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def placa(k, f, ex=1.):
    z, x, y = cam(k, f); z *= ex; x, y = min(max(x, 540 / z), W - 540 / z), min(max(y, 960 / z), H - 960 / z); I = toma(k, f - E[k]["desfase"])
    if z < 1.4: I = cv2.GaussianBlur(I, (0, 0), .40 * (1.5 / z - .85) + .05)
    return aplica(I, z, x, y)
def radial(I, a, c=(540, 760)):
    if a < .004: return I
    n = int(min(41, 9 + a * 90)); S = np.zeros((H, W, 3), np.float32)
    for j in range(n): z = 1 + a * j / (n - 1); S += cv2.warpAffine(I, np.float32([[z, 0, c[0] * (1 - z)], [0, z, c[1] * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (S / n).astype(np.uint8)
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32); R = np.random.default_rng(3)
def fondo(k, f, a, tono, luz):      # la plaza desenfocada como fondo de estudio
    I = cv2.resize(toma(k, 30 + (f - a) * .5), (270, 480), interpolation=cv2.INTER_AREA); s = 1.35 + .0008 * (f - a); I = cv2.GaussianBlur(I, (0, 0), 15).astype(np.float32); I = cv2.warpAffine(I, np.float32([[4 * s, 0, 540 - 135 * 4 * s + (f - a) * .5], [0, 4 * s, 960 - 200 * 4 * s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) / 255
    g = I.mean(2, keepdims=True) ** .8; I = g * .7 + I * .3; t = np.float32(tono) / 255; d = np.exp(-(((gx - luz[0]) / 700) ** 2 + ((gy - luz[1]) / 820) ** 2))[..., None]; F = I * t * (.55 + .95 * d) + np.float32((26, 40, 12)) / 255 * (.3 + 1.1 * d); F *= 1 - .5 * np.clip((np.abs(gy - 960) - 480) / 480, 0, 1)[..., None]
    return np.clip(F * 255 + R.normal(0, 1.3, (H, W, 1)), 0, 255).astype(np.uint8)
@functools.lru_cache(1)
def cierre(): return cv2.resize(cv2.imread(str(P.parents[1] / "MARCA-HABITA/cierre/cierre-habita.png")), (W, H), interpolation=cv2.INTER_AREA)
def sube(A, C, s, ds):      # la cámara sube: la toma baja y desde arriba entra el cierre, con la unión fundida y desenfoque de movimiento
    so = 420; r = np.linspace(0, 1, so)[:, None, None] ** 1.2; j = (C[H - so:] * (1 - r) + cv2.GaussianBlur(A[:so], (0, 0), 6) * r).astype(np.uint8); X = np.concatenate([C[:H - so], j, A[so:]], 0); L = X.shape[0] - H; y = (1 - s) * L; Y = cv2.warpAffine(cv2.copyMakeBorder(X, 400, 400, 0, 0, cv2.BORDER_REFLECT), np.float32([[1, 0, 0], [0, 1, -(y + 200)]]), (W, H + 400), flags=cv2.INTER_LINEAR); k = int(min(460, abs(ds) * L * .6)) | 1
    if k > 2: Y = cv2.blur(cv2.blur(Y, (1, k)), (1, max(1, k // 3) | 1))
    return Y[200:200 + H]
def cuadro(f):
    if f < 120: return placa(1, f)
    if f < 250: return placa(2, f)
    if f < 267:      # el barrido de luz que cambia la casa vuelve hacia la izquierda y destapa la toma siguiente (la línea se dibuja en construir_v001.py)
        x = int(round(W * (1 - io(ac(f, 250, 266), 2.4)))); F = placa(2, f); F[:, x:] = placa(3, f)[:, x:]; return F
    if f < 369: return placa(3, f)
    if f < 566: return fondo(3, f, 369, (74, 84, 40), (540, 1130))
    if f < 711 - 8: return placa(5, f)
    if f < 711 + 9:      # acelerón: se entra en su gesto y se sale ya en la toma siguiente
        if f < 711: k = entra(ac(f, 702, 711), 2.4); return radial(placa(5, f, 1 + .75 * k), .5 * k, (540, 700))
        k = 1 - sale(ac(f, 710, 721), 2.6); return radial(placa(6, f, 1 + .5 * k), .42 * k, (540, 700))
    if f < 823: return placa(6, f)
    if f < 1008: return fondo(6, f, 823, (74, 84, 40), (540, 1130))
    if f < CI - 8: return placa(8, f)
    g = lambda f: io(ac(f, CI - 8, CI + 10), 3); return cierre() if f >= CI + 10 else sube(placa(8, min(f, 1172)), cierre(), g(f), g(f + .5) - g(f - .5))
PF = np.float32([(-260, 1990), (1300, 1750), (-160, 1480), (1260, 1240), (-180, 1000), (1260, 740), (-180, 500), (1300, 240), (-220, -30)]); LF = np.r_[0, np.cumsum(np.hypot(*np.diff(PF, axis=0).T))]
def firma(f):      # trazo de firma: la tinta verde va destapando la toma 8 (con alfa, por encima de la escena de la firma)
    k = io(ac(f, 987, 1006), 1.7) * LF[-1]; j = int(np.searchsorted(LF, k)); P = list(PF[:max(1, j)]); P += [PF[j - 1] + (PF[j] - PF[j - 1]) * (k - LF[j - 1]) / (LF[j] - LF[j - 1])] if j else []; m = [np.zeros((H, W), np.uint8) for _ in range(2)]
    for M, g in zip(m, (590, 540)): cv2.polylines(M, [np.int32(np.float32(P) * 8)], False, 255, g, cv2.LINE_AA, 3)
    a, b = (cv2.GaussianBlur(M, (0, 0), 1.2).astype(np.float32) / 255 for M in m); v = np.float32([133, 217, 69]) * (1 - gy / H)[..., None] + np.float32([87, 174, 31]) * (gy / H)[..., None]; F = placa(8, f); X = F * b[..., None] + v * (1 - b[..., None]); return np.dstack([X.clip(0, 255).astype(np.uint8), (a * 255).round().astype(np.uint8)])
if __name__ == "__main__":
    que = sys.argv[2]
    if que == "ver":
        (T / "ver").mkdir(exist_ok=True)
        for f in map(int, sys.argv[3:]): cv2.imwrite(str(T / f"ver/{f:04d}.jpg"), cv2.resize(cuadro(f), (360, 640), interpolation=cv2.INTER_AREA), [1, 90]); [A_.pop(q).p.kill() for q in list(A_)]
    elif que == "firma":
        a, b = 987, 1008; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "12", "-threads", "2", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "10", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", str(P / "03_escenas/reel/assets/video/firma_0987.webm")], stdin=subprocess.PIPE)
        for f in range(a, b): X = firma(f); cv2.imwrite(str(T / f"firma_{f}.png"), cv2.resize(X, (216, 384), interpolation=cv2.INTER_AREA)) if f % 3 == 0 else None; p.stdin.write(X.tobytes())
        p.stdin.close(); assert p.wait() == 0
    elif que == "camara":
        (T / "cam").mkdir(exist_ok=True); a, b = int(sys.argv[3]), int(sys.argv[4]); k = max(s for s in E if E[s]["corte"] <= a)
        for f in range(a, b): cv2.imwrite(str(T / f"cam/{f:04d}.jpg"), placa(k, f), [1, 97])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4]); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "11", "-g", "15", "-bf", "2", "-threads", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(T / f"base_{a:04d}.mp4")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(cuadro(f).tobytes()); print(f, flush=True) if f % 20 == 0 else None
        p.stdin.close(); assert p.wait() == 0
    [q.p.kill() for q in A_.values()]
