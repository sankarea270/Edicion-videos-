"""Base del vídeo 5 v001: las 8 tomas (brutos 4K, solo lectura) con cortes al pulso de la música, reencuadres suaves y transiciones hechas cuadro a cuadro con desenfoque de movimiento real. Sin tocar el color.
  T1→T2 barrido de cámara que enlaza con su giro (rampa de velocidad) · T2→T3 la casa que forma con las manos se abre y se entra por ella · T3→T4 deslizar hacia arriba, como en redes · T4 anillo 360 a su alrededor y entrada al recorrido
  T4→T5 el giro 360 sigue y aterriza en la toma · T5→T6 barrido de reloj («24 horas») · T6→T7 la ficha del CRM crece hasta llenar el cuadro · T7→T8 láminas verticales, como los troncos
Uso: python3 montar_v001.py <trabajo> camara a b           → fotogramas limpios (sin anillo ni transición) para la silueta: <trabajo>/cam/
     python3 montar_v001.py <trabajo> base a b [mitad]      → <trabajo>/base_aaaa.mp4   (a, b = fotogramas del vídeo)
Requiere <trabajo>/pano/lebombo_6k.png (Poly Haven «Lebombo», CC0) y <trabajo>/alfa4/*.png (silueta de T4)."""
import json, subprocess, sys, math, functools, pathlib, numpy as np, cv2
cv2.setNumThreads(1); P = pathlib.Path(__file__).resolve().parent; E = {s["seg"]: s for s in json.load(open(P / "edl.json"))["segmentos"]}; B = P.parents[1] / "brutos/video-005_material-v5"; W, H = 1080, 1920; T = pathlib.Path(sys.argv[1]); SW, SH = 1620, 2880
ac = lambda f, a, b: max(0., min(1., (f - a) / (b - a))); sua = lambda k: k * k * (3 - 2 * k); sale = lambda k, n=4: 1 - (1 - k) ** n; entra = lambda k, n=3: k ** n; io = lambda k, n=4: .5 * (2 * k) ** n if k < .5 else 1 - .5 * (2 - 2 * k) ** n; lerp = lambda a, b, k: a + (b - a) * k
class Toma:      # lectura en orden, con una memoria corta
    def __init__(s, k, ini): s.k, s.n, s.M = k, max(0, ini), {}; s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, s.n) / 30:.4f}", "-i", str(B / f"T{k}V5.mp4"), "-vf", f"scale={SW}:{SH}:flags=area", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); s.u = s.n - 1
    def __call__(s, n):
        n = max(s.n, int(n))
        while s.u < n:
            b = s.p.stdout.read(SW * SH * 3)
            if len(b) < SW * SH * 3: return s.M[s.u]
            s.u += 1; s.M[s.u] = np.frombuffer(b, np.uint8).reshape(SH, SW, 3)
            for q in [q for q in s.M if q < s.u - 5]: del s.M[q]
        return s.M[max(n, min(s.M))]
A_ = {}
def toma(k, n):
    if k not in A_: A_[k] = Toma(k, int(n) - 4)
    return A_[k](n)
def fuente(k, f):
    """Fotograma de la toma k para el fotograma f del vídeo; en T2, rampa: el giro va rápido y aterriza a velocidad normal en «En Habita.pe»."""
    n = f - E[k]["desfase"]
    if k == 2 and f < 122:
        g = lambda f: 69 - (122 - f) - 17 * entra(ac(122 - f, 0, 24), 1.7); a, b = g(f - .5), g(f + .5); q = sorted({int(round(a + (b - a) * j / 2)) for j in range(3)} if b - a > 2.2 else {int(round((a + b) / 2))}); I = [toma(2, x).astype(np.uint16) for x in q]; return (sum(I) // len(I)).astype(np.uint8) if len(I) > 1 else I[0].astype(np.uint8)
    return toma(k, n)
# cámara: (fotograma, zoom, cx, cy, curva hasta ese punto) en coordenadas de 1080×1920 de la toma
C = {1: [(0, 1.52, 556, 800, 0), (16, 1.15, 548, 900, "s"), (68, 1.21, 548, 890, "l"), (82, 1.44, 548, 806, "io"), (120, 1.50, 550, 800, "l")],
     2: [(90, 1.30, 548, 880, 0), (122, 1.24, 535, 880, "l"), (200, 1.30, 532, 874, "l"), (214, 1.50, 541, 846, "io"), (262, 1.56, 543, 846, "l")],
     3: [(236, 1.40, 575, 800, 0), (262, 1.14, 606, 880, "s"), (302, 1.17, 612, 876, "l"), (315, 1.27, 624, 842, "io"), (362, 1.31, 628, 838, "l")],
     4: [(330, 1.06, 550, 930, 0), (372, 1.05, 550, 930, "l"), (420, 1.10, 551, 915, "l"), (470, 1.12, 552, 910, "l")],
     5: [(440, 1.16, 522, 880, 0), (472, 1.05, 520, 914, "s"), (522, 1.08, 516, 900, "l"), (536, 1.0, 540, 960, "io"), (590, 1.03, 536, 950, "l")],
     6: [(560, 1.26, 545, 880, 0), (584, 1.12, 545, 890, "s"), (625, 1.15, 548, 886, "l"), (640, 1.0, 545, 960, "io"), (750, 1.05, 536, 940, "l")],
     7: [(720, 1.10, 532, 900, 0), (746, 1.05, 532, 922, "s"), (786, 1.08, 532, 906, "l"), (800, 1.0, 540, 960, "io"), (870, 1.03, 536, 950, "l")],
     8: [(836, 1.05, 548, 920, 0), (858, 1.04, 548, 920, "l"), (900, 1.07, 545, 906, "l"), (914, 1.16, 530, 870, "io"), (944, 1.18, 520, 868, "l"), (975, 1.34, 508, 800, "e")]}
CU = {"l": lambda k: k, "s": lambda k: sale(k, 4), "io": lambda k: io(k, 3), "e": lambda k: entra(k, 3), 0: lambda k: k}
def cam(k, f):
    L = C[k]
    if f <= L[0][0]: z, x, y = L[0][1:4]
    else:
        for a, b in zip(L, L[1:]):
            if f <= b[0]: u = CU[b[4]](ac(f, a[0], b[0])); z, x, y = (lerp(a[j], b[j], u) for j in (1, 2, 3)); break
        else: z, x, y = L[-1][1:4]
    return z, min(max(x, 540 / z), W - 540 / z), min(max(y, 960 / z), H - 960 / z)
def aplica(I, z, x, y):
    e = SW / W; m = np.float32([[e / z, 0, (x - 540 / z) * e], [0, e / z, (y - 960 / z) * e]]); m[:, 2] += (e / z - 1) / 2; return cv2.warpAffine(I, m, (W, H), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP if False else cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
def placa(k, f, ex=1., dx=0, dy=0):
    z, x, y = cam(k, f); z *= ex; x, y = min(max(x + dx, 540 / z), W - 540 / z), min(max(y + dy, 960 / z), H - 960 / z); I = fuente(k, f)
    if z < 1.3: I = cv2.GaussianBlur(I, (0, 0), .42 * (1.5 / z - .85) + .05)      # evita dientes de sierra al reducir de 1620 a 1080
    return aplica(I, z, x, y)
def barre(I, k, eje): k = int(abs(k)) | 1; return cv2.blur(cv2.blur(I, (k, 1) if eje else (1, k)), (max(1, k // 3) | 1, 1) if eje else (1, max(1, k // 3) | 1)) if k > 2 else I
def radial(I, a, c=(540, 760), n=9):
    if a < .004: return I
    n = int(min(41, 9 + a * 90))
    S = np.zeros((H, W, 3), np.float32)
    for j in range(n): z = 1 + a * j / (n - 1); S += cv2.warpAffine(I, np.float32([[z, 0, c[0] * (1 - z)], [0, z, c[1] * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return (S / n).astype(np.uint8)
def masc(P_, r=1., bl=0):      # polígono suavizado (supermuestreo ×4 por bits de cv2)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(P_) * 256).astype(np.int32)], 255, cv2.LINE_AA, 8); return m if not bl else cv2.GaussianBlur(m, (0, 0), bl)
mez = lambda A, B, m: (A * (1 - m[..., None]) + B * m[..., None]).astype(np.uint8) if m.dtype != np.uint8 else mez(A.astype(np.float32), B.astype(np.float32), m.astype(np.float32) / 255)
def redondo(x, y, w, h, r, n=12): return [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cy + r * math.sin(math.radians(a0 + 90 * i / n))) for cx, cy, a0 in ((x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180), (x + w - r, y + r, 270)) for i in range(n + 1)]
def casa(cx, cy, w):      # contorno de casa (tejado y paredes) con esquinas redondeadas; w = ancho
    h = w * 1.04; V = [(0, -.56 * h), (.56 * w, -.1 * h), (.44 * w, -.1 * h), (.44 * w, .5 * h), (-.44 * w, .5 * h), (-.44 * w, -.1 * h), (-.56 * w, -.1 * h)]; V = [(0, -.58 * h), (.5 * w, -.12 * h), (.5 * w, .5 * h), (-.5 * w, .5 * h), (-.5 * w, -.12 * h)]; O = []; r = .07 * w
    for a, b, c in zip(V[-1:] + V[:-1], V, V[1:] + V[:1]):
        a, b, c = map(np.array, (a, b, c)); u, v = (a - b) / np.linalg.norm(a - b), (c - b) / np.linalg.norm(c - b); p, q = b + u * r, b + v * r
        for k in range(9): t = k / 8; O.append(tuple(p * (1 - t) ** 2 + b * 2 * t * (1 - t) + q * t * t + (cx, cy)))
    return O
def neon(I, P_, g, op=1., c1=(133, 217, 69), c2=(255, 255, 255), frac=1.):      # trazo luminoso; c en BGR
    q = np.array(P_ + P_[:1], np.float32)
    if frac < 1: L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; t = np.linspace(0, L[-1] * frac, 160); q = np.stack([np.interp(t, L, q[:, 0]), np.interp(t, L, q[:, 1])], 1)
    k = np.round(q * 256).astype(np.int32); a, b = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8); cv2.polylines(a, [k], False, 255, max(1, int(g * 1.9)), cv2.LINE_AA, 8); cv2.polylines(b, [k], False, 255, max(1, int(g)), cv2.LINE_AA, 8)
    d = cv2.resize(cv2.GaussianBlur(cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), max(1., g * .75)), (W, H)); F = I.astype(np.float32); gl = np.clip(d.astype(np.float32) / 255 * 1.25, 0, 1)[..., None] * op * .8; F = F * (1 - gl * .55) + np.float32(c1) * gl; m = (cv2.GaussianBlur(a, (0, 0), 1.2).astype(np.float32) / 255)[..., None] * op; F = F * (1 - m) + np.float32(c1) * m; m = (b.astype(np.float32) / 255)[..., None] * op; return np.clip(F * (1 - m) + np.float32(c2) * m, 0, 255).astype(np.uint8)
# ---------- recorrido 360
@functools.lru_cache(1)
def pano():
    """Panorámica con los puntos de paso de un recorrido virtual, pintados sobre el suelo en su perspectiva real."""
    i = cv2.imread(str(T / "pano/lebombo_6k.png")).astype(np.float32); h, w = i.shape[:2]; y0 = int(h * .54); la = (.5 - (np.arange(y0, h) + .5) / h) * math.pi; lo = (np.arange(w) + .5) / w * 2 * math.pi; r = (-1 / np.tan(la))[:, None]; X, Z = r * np.sin(lo)[None], r * np.cos(lo)[None]
    for gr, di in PUNTOS:
        cx, cz = di * math.sin(gr), di * math.cos(gr); d = np.hypot(X - cx, Z - cz); px = np.maximum(r * math.pi / h * 1.2, .004); a = lambda q: np.clip((q - d) / px + .5, 0, 1); m = np.maximum(a(.2), (a(.36) - a(.30))); s_ = np.clip(1 - (d / .52) ** 2, 0, 1) * .3; Q = i[y0:]; Q *= 1 - (s_ * (1 - m))[..., None]; Q[:] = Q * (1 - (m * .93)[..., None]) + np.float32((255, 255, 255)) * (m * .93)[..., None]
    i = i.astype(np.uint8); return np.concatenate([i, i[:, :64]], 1)
PUNTOS = [(3.72, 2.0), (4.75, 2.4), (2.6, 2.3), (5.75, 2.2), (.7, 2.4), (1.65, 2.1)]      # (rumbo, distancia) en alturas de cámara
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
def mira(yaw, pitch, fov, roll=0., planeta=0.):
    """Vista de la esfera en proyección estereográfica (de «pequeño planeta» a vista normal). fov en grados sobre el ancho."""
    P_ = pano(); h, w = P_.shape[0], P_.shape[1] - 64; s = 2 * math.tan(math.radians(fov) / 4) / 540; x, y = (gx - 539.5) * s, (gy - 959.5) * s; cr, sr = math.cos(roll), math.sin(roll); x, y = x * cr - y * sr, x * sr + y * cr; d = x * x + y * y
    X, Y, Z = 4 * x / (4 + d), -4 * y / (4 + d), (4 - d) / (4 + d); cp, sp = math.cos(pitch), math.sin(pitch); Y, Z = Y * cp + Z * sp, -Y * sp + Z * cp; u = ((np.arctan2(X, Z) + yaw) / (2 * math.pi) % 1) * w; v = np.clip((.5 - np.arcsin(np.clip(Y, -1, 1)) / math.pi) * h, 0, h - 1)
    return cv2.remap(P_, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR if fov > 150 else cv2.INTER_CUBIC)
def cinta(yaw, frac, cx=548, cy=1034, R=440, alto=250, el=math.radians(15), lej=5.2):
    """Cinta panorámica cilíndrica alrededor de ella: devuelve (detrás, delante) como BGRA premultiplicado. frac = parte ya desplegada."""
    P_ = pano(); h, w = P_.shape[0], P_.shape[1] - 64; ce, se = math.cos(el), math.sin(el); x, y = (gx - cx) / R / lej, -(gy - cy) / R / lej; D = np.stack([x, y * ce - se, -(ce + y * se)], -1); O = np.array([0, lej * se, lej * ce]); a = D[..., 0] ** 2 + D[..., 2] ** 2; b = 2 * (O[2] * D[..., 2]); c = O[2] ** 2 - 1; q = b * b - 4 * a * c; ok = q > 0; r = np.sqrt(np.maximum(q, 0)); S = []; hh = alto / R / 2
    for sg in (1, -1):      # detrás (segundo corte), delante (primer corte)
        t = (-b + sg * r) / (2 * a); X, Yy, Z = D[..., 0] * t, O[1] + D[..., 1] * t, O[2] + D[..., 2] * t; an = np.arctan2(X, Z); u = (((an if sg < 0 else an) + yaw) / (2 * math.pi) % 1) * w; v = (.5 - (Yy / hh) * .185 + .015) * h
        I = cv2.remap(P_, u.astype(np.float32), np.clip(v, 0, h - 1).astype(np.float32), cv2.INTER_AREA if False else cv2.INTER_LINEAR).astype(np.float32); px = 1 / (R * np.maximum(np.abs(D[..., 1] * 0 + 1), 1e-3)); m = np.clip((hh - np.abs(Yy)) / (1.2 / R) + .5, 0, 1) * ok * np.clip(np.sqrt(np.maximum(1 - (np.abs(X)) ** 2, 0)) / .02, 0, 1)
        A0 = (an + math.pi * 2.5) % (2 * math.pi) / (2 * math.pi); m *= np.clip((frac * 1.02 - A0) / .004, 0, 1)      # se despliega dando la vuelta
        I *= (.62 if sg > 0 else 1) * (1 - .34 * np.abs(X)[..., None] ** 3); br = np.clip(1 - np.abs(np.abs(Yy) - hh) * R / 7, 0, 1) * (1 if sg < 0 else .75); I = I * (1 - br[..., None]) + np.float32((150, 232, 96)) * br[..., None]; I += np.clip(1 - np.abs(frac * 1.02 - A0) / .012, 0, 1)[..., None] * (frac < 1) * 190
        S.append((np.clip(I, 0, 255), m.astype(np.float32)))
    return S
@functools.lru_cache(4)
def alfa4(f): i = cv2.imread(str(T / f"alfa4/{f:04d}.png"), 0); return i.astype(np.float32) / 255
def anillo(I, f):
    k = ac(f, 372, 396)
    if k <= 0: return I
    yaw = .4 + 2.6 * sale(ac(f, 372, 402), 2) + .035 * (f - 372); op = 1.; (a, ma), (b, mb) = cinta(yaw, io(k, 2.2)); F = I.astype(np.float32); s = alfa4(f); so = cv2.GaussianBlur(mb, (0, 0), 18); so = np.roll(so, 34, 0) * .42; F = F * (1 - (ma * (1 - s))[..., None]) + a * (ma * (1 - s))[..., None]; F *= 1 - (so * s)[..., None]; return (F * (1 - mb[..., None]) + b * mb[..., None]).astype(np.uint8)
def vista(f):      # dentro del recorrido: del pequeño planeta a la sala, giro lento y salida acelerada
    k = io(ac(f, 402, 422), 2.4); fov = lerp(268, 92, k); pit = lerp(-math.pi / 2, -.03, k); v = .0125; yaw = 3.55 + v * (f - 422) + lerp(1.5, 0, sale(ac(f, 402, 426), 2)) + (.34 * entra(ac(f, 438, 459), 3.2)); return mira(yaw, pit, fov, 0.)
def lado(A, B_, s, ds, sol=260):      # A sale por la izquierda y B entra por la derecha en un solo barrido, con la unión fundida; s = 0..1, ds = velocidad por fotograma
    r = np.linspace(0, 1, sol)[None, :, None]; j = (A[:, W - sol:] * (1 - r) + B_[:, :sol] * r).astype(np.uint8); X = np.concatenate([A[:, :W - sol], j, B_[:, sol:]], 1); L = X.shape[1] - W; p = 560; X = cv2.copyMakeBorder(X, 0, 0, p, p, cv2.BORDER_REFLECT); Y = cv2.warpAffine(X, np.float32([[1, 0, -(s * L + p // 2)], [0, 1, 0]]), (W + p, H), flags=cv2.INTER_LINEAR); return barre(Y, min(520, abs(ds) * W * .62), True)[:, p // 2:p // 2 + W]
def cuadro(f):
    if f < 107 - 7: return placa(1, f)
    if f < 107 + 9:
        g = lambda f: io(ac(f, 99, 116), 3); return lado(placa(1, f), placa(2, f), g(f), g(f + .5) - g(f - .5))
    if f < 222: return placa(2, f)
    if f < 260:      # la casa de sus manos
        cx, cy = 541, 846; I = placa(2, f) if f < 256 else None; w1 = lerp(120, 860, io(ac(f, 224, 240), 2.4)) + 26 * ac(f, 240, 246); u = entra(ac(f, 241, 257), 2.6); w1 *= 1 + 9 * u; w2 = 60 + 4300 * entra(ac(f, 243, 259), 2.5); ya = lambda w: cy - 46 * (1 - ac(w, 120, 860)) + 90 * ac(w, 300, 860)
        if I is not None: I = radial(I, .16 * ac(f, 242, 256), (cx, 900))
        if f >= 243:
            q = 1 - sale(ac(f, 243, 262), 2.4); B_ = placa(3, f, 1 + .34 * q, dy=-70 * q); yb = lerp(990, 740, sua(ac(f, 243, 250))) + 200 * ac(f, 250, 259); m = masc(casa(cx, yb, w2)); I = B_ if I is None or w2 > 3900 else mez(I, B_, m)
            if w2 < 3900: I = neon(I, casa(cx, yb, w2), 7 + w2 / 160)
        if f >= 224 and w1 < 5200: I = neon(I, casa(cx, ya(w1), w1), 6 + w1 / 170, min(1, (f - 223) / 3), frac=io(ac(f, 223, 233), 2))
        return I
    if f < 348 - 7: return placa(3, f)
    if f < 348 + 9:      # deslizar como en redes
        g = lambda f: io(ac(f, 340, 357), 3); s, ds = g(f), g(f + .5) - g(f - .5); e = 1 - .12 * math.sin(math.pi * ac(f, 340, 357)) ** .7; F = np.empty((H, W, 3), np.uint8); F[:] = (12, 20, 6); r = 90 * min(1, (1 - e) / .05); ga = 70 * (1 - e) / .12
        for I, y0 in ((placa(3, min(f, 354)), -s * (H + ga)), (placa(4, f), (1 - s) * (H + ga))):
            y1, h = (y0 - 0) * e + (1 - e) * 960, H * e
            if y1 > H or y1 + h < 0: continue
            J = cv2.warpAffine(I, np.float32([[e, 0, 540 * (1 - e)], [0, e, y1]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); J = barre(J, abs(ds) * H * .42, False); F = mez(F, J, masc(redondo(540 * (1 - e), y1, W * e, h, max(1, r))))
        return F
    if f < 402: return anillo(placa(4, f), f)
    if f < 416:      # entrada al recorrido por un círculo que crece desde la cinta
        A = radial(anillo(placa(4, f), f), .5 * entra(ac(f, 401, 414), 1.6), (548, 1000)); r = 1250 * entra(ac(f, 401, 415), 2.2) + 8; m = np.clip(r - np.hypot(gx - 548, gy - lerp(1010, 960, ac(f, 401, 414))), 0, 1.5) / 1.5; V = vista(f); an = np.clip(1 - np.abs(np.hypot(gx - 548, gy - lerp(1010, 960, ac(f, 401, 414))) - r) / 9, 0, 1); F = mez(A.astype(np.float32), V.astype(np.float32), m.astype(np.float32)).astype(np.float32); return (F * (1 - an[..., None]) + np.float32((150, 232, 96)) * an[..., None]).astype(np.uint8)
    if f < 458 - 7: return vista(f)
    if f < 458 + 9:
        g = lambda f: io(ac(f, 449, 467), 3); return lado(vista(f), placa(5, f), g(f), g(f + .5) - g(f - .5))
    if f < 575 - 8: return placa(5, f)
    if f < 575 + 9:      # barrido de reloj
        k = io(ac(f, 566.5, 583.5), 2.6); A, B_ = placa(5, min(f, 578), 1 + .05 * k), placa(6, f, 1.1 - .1 * k); c = (540, 380); an = (np.arctan2(gx - c[0], -(gy - c[1])) / (2 * math.pi)) % 1; d = np.hypot(gx - c[0], gy - c[1]); m = np.clip((k - an) * 2 * math.pi * np.maximum(d, 1) / 1.6 + .5, 0, 1).astype(np.float32) if k < 1 else np.ones((H, W), np.float32); I = mez(A.astype(np.float32), B_.astype(np.float32), m)
        w = 1 - ac(f, 579, 584); da = np.abs(((an - k + .5) % 1) - .5) * 2 * math.pi * d; g = (np.clip(1 - da / 3.2, 0, 1) + .5 * np.exp(-(da / 20) ** 2)) * np.clip((d - 40) / 160, 0, 1) * (1 - .8 * np.clip(1 - np.hypot(gx - 545, gy - 640) / 230, 0, 1)) * w; g = np.clip(g, 0, 1)[..., None].astype(np.float32); I = np.clip(I.astype(np.float32) * (1 - g) + np.float32((190, 240, 160)) * g, 0, 255).astype(np.uint8)      # filo de luz solo fuera del rostro
        return I
    if f < 736 - 8: return placa(6, f)
    if f < 736 + 9:      # la ficha crece hasta llenar el cuadro (rectángulo inicial = la ficha destacada de construir_v001.py)
        k = io(ac(f, 727, 744), 3); x, y, w, h = (lerp(a, b, k) for a, b in zip((330, 1060, 420, 300), (0, 0, W, H))); A = (radial(placa(6, f), .12 * k, (540, 1210)) * (1 - .45 * k)).astype(np.uint8); e = max(w / W, h / H); B_ = placa(7, f, 1.18 - .18 * k); J = cv2.warpAffine(B_, np.float32([[e, 0, x + w / 2 - 540 * e], [0, e, y + h / 2 - lerp(700, 960, k) * e]]), (W, H), flags=cv2.INTER_AREA if e < .8 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); r = lerp(38, 0.5, k)
        if k < 1: b = 11 * (1 - k); q = masc(redondo(x - b, y - b, w + 2 * b, h + 2 * b, r + b)); s = cv2.GaussianBlur(q, (0, 0), 26); A = (A * (1 - .5 * np.roll(s, 22, 0)[..., None] / 255.)).astype(np.uint8); A = mez(A, np.full_like(A, 255), q); return mez(A, J, masc(redondo(x, y, w, h, r)))
        return J
    if f < 853 - 8: return placa(7, f)
    if f < 853 + 10:      # láminas verticales alternas, como troncos
        A, B_ = placa(7, f), placa(8, f); F = A.copy(); n = 5; an = W // n
        for j in range(n):
            t0 = 844 + abs(j - 2) * 1.1; g = lambda f: io(ac(f, t0, t0 + 14), 3); s, ds = g(f), g(f + .5) - g(f - .5); sg = 1 if j % 2 else -1; x = j * an; J = np.concatenate([A[:, x:x + an], B_[:, x:x + an]], 0) if sg > 0 else np.concatenate([B_[:, x:x + an], A[:, x:x + an]], 0); y = s * H if sg > 0 else (1 - s) * H; J = cv2.warpAffine(J, np.float32([[1, 0, 0], [0, 1, -y]]), (an, H), flags=cv2.INTER_LINEAR); J = barre(J, abs(ds) * H * .5, False)
            if 0 < s < 1: v = math.sin(math.pi * s); J = J.astype(np.float32); J[:, :10] *= (1 - .35 * v * np.linspace(1, 0, 10))[None, :, None]; J[:, -10:] *= (1 - .35 * v * np.linspace(0, 1, 10))[None, :, None]; J = J.astype(np.uint8)
            F[:, x:x + an] = J
        return F
    return placa(8, min(f, 968))
if __name__ == "__main__":
    que, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    if que == "camara":
        (T / "cam").mkdir(exist_ok=True); k = max(s for s in E if E[s]["corte"] <= a)
        for f in range(a, b): cv2.imwrite(str(T / f"cam/{f:04d}.jpg"), placa(k, f), [1, 97])
    elif que == "ver":
        for f in map(int, sys.argv[3:]): cv2.imwrite(str(T / f"ver/{f:04d}.jpg"), cv2.resize(cuadro(f), (360, 640), interpolation=cv2.INTER_AREA), [1, 90]); print(f, flush=True); [A_.pop(q).p.kill() for q in list(A_)]
    else:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "11", "-g", "15", "-bf", "2", "-threads", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(T / f"base_{a:04d}.mp4")], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(cuadro(f).tobytes()); print(f, flush=True) if f % 20 == 0 else None
        p.stdin.close(); assert p.wait() == 0
    [q.p.kill() for q in A_.values()]
