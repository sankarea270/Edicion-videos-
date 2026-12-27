"""Capas del cierre nuevo (v006, imagen del cliente «ciclo exclusivo de física» con el zorro): textos por separado, papel y zorro animado.
Nada se redibuja: los textos son la tinta de la imagen; el logo es el original de la marca, en su sitio. El zorro se deforma con suavidad (cabeza, brazo que señala, parpadeo).
Uso (desde la carpeta del proyecto): python3 02_recursos/cierre_capas_v006.py"""
import json, pathlib, subprocess
import numpy as np, cv2
O = pathlib.Path("03_escenas/reel/assets/img"); M = pathlib.Path("../../MARCA/cierre/cierre-high-academy_exclusivo-fisica_original.webp")
im = cv2.imread(str(M)).astype(np.float32); K = 1080 / 941; Z = 2 * K        # las capas salen al doble de tamaño para que el acercamiento quede nítido
gr = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def amplia(a, w, h):
    b = cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC); return np.clip(b + .55 * (b - gr(b, 1.6)), 0, 255)
# papel: el del cierre anterior del cliente (misma textura), con la claridad del nuevo
pa = cv2.imread(str(O / "cierre_papel.jpg")).astype(np.float32); pa = 255 - (255 - pa) * .55; cv2.imwrite(str(O / "cierre6_papel.jpg"), pa, [cv2.IMWRITE_JPEG_QUALITY, 95])
CAJAS = {"placa": (90, 819, 854, 911), "vacante": (236, 940, 706, 990), "inicio": (232, 1030, 712, 1076), "fono": (288, 1104, 654, 1170)}        # en la imagen original
D = {}
for n, (x0, y0, x1, y1) in CAJAS.items():
    g = 6; x0, y0, x1, y1 = x0 - g, y0 - g, x1 + g, y1 + g; w, h = round((x1 - x0) * Z), round((y1 - y0) * Z); a = amplia(im[y0:y1, x0:x1], w, h)
    if n == "placa":        # placa opaca: rectángulo redondeado
        d = a.min(2) < 120; ys, xs = np.where(d); X0, X1, Y0, Y1 = xs.min(), xs.max(), ys.min(), ys.max(); al = np.zeros((h, w), np.float32); r = int(17 * Z)
        s = np.zeros((h * 2, w * 2), np.uint8); p, q, u, v, r2 = 2 * X0 + 2, 2 * Y0 + 2, 2 * X1 - 1, 2 * Y1 - 1, 2 * r
        cv2.rectangle(s, (p + r2, q), (u - r2, v), 255, -1); cv2.rectangle(s, (p, q + r2), (u, v - r2), 255, -1); [cv2.circle(s, c, r2, 255, -1, cv2.LINE_AA) for c in ((p + r2, q + r2), (u - r2, q + r2), (p + r2, v - r2), (u - r2, v - r2))]
        al = cv2.resize(s, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; q = a / 255; oscuro = np.array([8, 6, 6], np.float32) / 255; bor = gr(al, 2.5)[..., None]; q = np.where(bor < .97, np.minimum(q, oscuro * 1.6), q)
    else:
        r = np.clip(a / 251.5, 0, 1); al = np.clip((1 - r.min(2) - .05) / .90, 0, 1); q = np.clip((r - (1 - al[..., None])) / np.maximum(al[..., None], 1e-3), 0, 1)
    cv2.imwrite(str(O / f"cierre6_{n}.png"), (np.dstack([q, al]) * 255).round().astype(np.uint8)); D[n] = [round(x0 * K, 2), round(y0 * K, 2), round((x1 - x0) * K, 2), round((y1 - y0) * K, 2)]
D["logo"] = [round(v, 2) for v in (358 * K, 502 * K, 229 * K, 228 * K)]
# zorro: recorte (birefnet) y animación por deformación, 30 fps
X, Y = 500, 160; f = im[Y:930, X:]; m = cv2.imread("02_recursos/zorro_mascara.png", 0).astype(np.float32) / 255
# el pelo del borde conserva algo de papel blanco: se corrige el color y se funde el bajo de la camiseta
al = np.clip((m - .08) / .9, 0, 1); fg = np.clip((f - 252 * (1 - al[..., None])) / np.maximum(al[..., None], .25), 0, 255); f = np.where(al[..., None] > .97, f, fg)
yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]].astype(np.float32); al *= np.clip((742 - yy) / 70, 0, 1) ** .8
E = 46; f = cv2.copyMakeBorder(f, 0, 0, 0, E, cv2.BORDER_REFLECT_101); al = cv2.copyMakeBorder(al, 0, 0, 0, E, cv2.BORDER_REPLICATE)
W, H = 2 * round(f.shape[1] * K * 1.25 / 2), 2 * round(f.shape[0] * K * 1.25 / 2); F = amplia(f, W, H); A = np.clip(cv2.resize(al, (W, H), interpolation=cv2.INTER_CUBIC), 0, 1); e = W / f.shape[1]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); xx /= e; yy /= e; N = round(7.8 * 30)
gau = lambda cx, cy, sx, sy: np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2)
CAB = 1 / (1 + np.exp((yy - 425 - .10 * (xx - 300)) / 16)); BR = np.clip(gau(190, 520, 95, 62) * 1.15, 0, 1) * (1 - CAB); OI = gau(95, 215, 55, 75); OD = gau(395, 95, 60, 80); OJ = [(231, 331, 42, 39, -8), (377, 283, 40, 39, -8)]      # centro, radios y giro de cada ojo
su = lambda v: (lambda u: u * u * (3 - 2 * u))(np.clip(v, 0, 1)); T0 = .62          # segundo en que entra
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "16", "-row-mt", "1", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", str(O.parent / "video/zorro.webm")], stdin=subprocess.PIPE)
for k in range(N):
    t = k / 30 - T0; w = su(t / .5)
    # cabeza: asiente e inclina un poco; brazo: dos toques hacia el logo; orejas con un leve retraso; respiración
    an = np.radians(1.5 * np.sin(1.55 * t - .4) + 2.6 * np.exp(-max(t, 0) * 2.4) * np.cos(5.2 * t)) * w; cx, cy = 330, 450
    toque = sum(np.exp(-((t - c) / .13) ** 2) for c in (1.02, 1.46, 4.3, 4.74)); dx = -9 * toque + 2.0 * np.sin(1.9 * t); dy = -3.2 * toque + 2.4 * np.sin(1.55 * t + .8)
    X1 = xx + CAB * (np.cos(-an) * (xx - cx) - np.sin(-an) * (yy - cy) + cx - xx) - BR * dx; Y1 = yy + CAB * (np.sin(-an) * (xx - cx) + np.cos(-an) * (yy - cy) + cy - yy) - BR * dy - 1.6 * np.sin(1.55 * t) * (1 - CAB) * np.clip((yy - 430) / 200, 0, 1)
    tw = 7 * np.exp(-((t - 2.35) / .10) ** 2) + 5 * np.exp(-((t - 2.62) / .10) ** 2); X1 += OI * (tw + 2.2 * np.sin(1.55 * t - 1.2)); Y1 += OD * 2.0 * np.sin(1.55 * t - 1.4)
    mx, my = (X1 * e).astype(np.float32), (Y1 * e).astype(np.float32); a = cv2.remap(A, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); r = cv2.remap(F, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    # parpadeo: baja un párpado con el pelo de encima del ojo y una línea oscura en el filo
    ci = max(np.exp(-((t - c) / .068) ** 4) for c in (.92, 3.3, 5.9))
    if ci > .02:
        for ox, oy, rx, ry, gi in OJ:
            c_, s_ = np.cos(np.radians(gi)), np.sin(np.radians(gi)); u, v = ((X1 - ox) * c_ + (Y1 - oy) * s_) / rx, (-(X1 - ox) * s_ + (Y1 - oy) * c_) / ry; dn = np.clip((1.06 - np.hypot(u, v)) / .07, 0, 1)
            arr = -np.sqrt(np.clip(1.12 - u ** 2, 0, 1.2)); aba = .62 * np.sqrt(np.clip(1.12 - u ** 2, 0, 1.2)); filo = arr + (aba - arr) * ci; d = (v - arr) / np.maximum(aba - arr, .05)
            su_ = (X1 + 0 * u, (oy - ry * 1.10 - 9 * np.clip(d, 0, 1) + u * rx * np.sin(np.radians(gi)))); pl = cv2.remap(F, ((su_[0] * .55 + ox * .45) * e).astype(np.float32), (su_[1] * e).astype(np.float32), cv2.INTER_CUBIC) * (1 - .16 * np.clip(d, 0, 1))[..., None]
            k1 = (dn * np.clip((filo - v) * ry / 1.4 + .5, 0, 1))[..., None]; r = r * (1 - k1) + pl * k1; k2 = (np.clip((1.02 - np.abs(u)) / .1, 0, 1) * np.clip(1 - np.abs((v - filo) * ry) / 3.4, 0, 1) ** .6 * np.clip((ci - .1) * 4, 0, 1))[..., None]; r = r * (1 - k2) + np.array([14, 20, 34.]) * k2
    p.stdin.write(np.dstack([r, a * 255]).round().clip(0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); D["zorro"] = [round(X * K, 2), round(Y * K, 2), round(f.shape[1] * K, 2), round(f.shape[0] * K, 2)]
pathlib.Path("03_escenas/reel/cierre_capas_v006.json").write_text(json.dumps(D)); print(D, W, H, N)
