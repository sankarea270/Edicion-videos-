"""Tarjetas del carrusel v003: tomas aéreas (Mixkit) en 9:16 con el área del terreno marcada y pegada al suelo (homografía por flujo óptico).
Coordenadas en 1920×1080 sobre el fotograma de referencia. Sin m² ni datos: son ilustrativas. Uso: python3 02_recursos/imagenes/areas.py [n]"""
import cv2, numpy as np, subprocess, sys
D = "02_recursos/broll/aereas/"; O = "03_escenas/reel/assets/broll/area"; N, W, H = 78, 600, 1066
# clip, t inicio, t referencia, velocidad, centro x, y0, alto, polígono, rejilla de lotes (solo cuadriláteros)
T = [("24945", 16.6, 18, 1.2, 1255, 180, 900, [(1062, 502), (1432, 517), (1490, 842), (1015, 842)], None),
     ("32466", 16.3, 17, .75, 1000, 60, 1020, [(735, 590), (1040, 548), (1235, 612), (770, 835)], (2, 2)),
     ("24945", 16.6, 18, 1.2, 480, 0, 1080, [(258, 226), (668, 222), (768, 420), (768, 590), (430, 915), (215, 800), (330, 640), (225, 440)], None),
     ("14249", 22.6, 24, 1.4, 1040, 200, 880, [(888, 868), (1175, 752), (1268, 860), (1268, 985), (1055, 1045)], None),
     ("41397", 9.3, 10, .8, 1190, 160, 920, [(960, 655), (1400, 634), (1430, 920), (945, 945)], (3, 2)),
     ("27004", 12.6, 14, 1.4, 1000, 160, 920, [(748, 748), (850, 738), (1255, 783), (1255, 945), (960, 880), (748, 818)], None)]
def pinta(m, P, p, grid):
    P = P.astype(np.float32); sh = 4; q = lambda a: np.round(a * 2 ** sh).astype(np.int32)
    seg = np.linalg.norm(np.roll(P, -1, 0) - P, axis=1); tot = seg.sum() * min(1, p / .6); pts = [P[0]]
    for i in range(len(P)):
        if tot <= 0: break
        k = min(1, tot / seg[i]); pts.append(P[i] + (P[(i + 1) % len(P)] - P[i]) * k); tot -= seg[i]
    a = np.clip((p - .55) / .45, 0, 1)
    if a > 0:
        f = m.copy(); cv2.fillPoly(f, [q(P)], (133, 217, 69), cv2.LINE_AA, sh); o = (.3 if len(P) < 8 else .2) * a; m = cv2.addWeighted(f, o, m, 1 - o, 0)
        if grid:
            f = m.copy(); h = cv2.getPerspectiveTransform(np.float32([(0, 0), (1, 0), (1, 1), (0, 1)]), P); t = lambda x: cv2.perspectiveTransform(np.float32([x]), h)[0]
            for i in range(1, grid[0]): cv2.polylines(f, [q(t([(i / grid[0], 0), (i / grid[0], 1)]))], False, (255, 255, 255), 3, cv2.LINE_AA, sh)
            for i in range(1, grid[1]): cv2.polylines(f, [q(t([(0, i / grid[1]), (1, i / grid[1])]))], False, (255, 255, 255), 3, cv2.LINE_AA, sh)
            m = cv2.addWeighted(f, .8 * a, m, 1 - .8 * a, 0)
    s = m.copy(); cv2.polylines(s, [q(np.array(pts) + (0, 3))], False, (10, 30, 12), 12, cv2.LINE_AA, sh); m = cv2.addWeighted(cv2.GaussianBlur(s, (0, 0), 3), .45, m, .55, 0) if len(pts) > 1 else m
    cv2.polylines(m, [q(np.array(pts))], False, (255, 255, 255), 7, cv2.LINE_AA, sh)
    for c in pts[:len(P)]: cv2.circle(m, tuple(q(c)), 10 << sh, (255, 255, 255), -1, cv2.LINE_AA, sh); cv2.circle(m, tuple(q(c)), 5 << sh, (79, 167, 35), -1, cv2.LINE_AA, sh)
    return m
for n, (v, t0, tr, vel, cx, y0, alto, pol, grid) in enumerate(T, 1):
    if len(sys.argv) > 1 and str(n) not in sys.argv[1:]: continue
    c = cv2.VideoCapture(D + v + ".mp4"); fps = c.get(5); a = int(t0 * fps); b = min(int(c.get(7)) - 1, a + int(N / 30 * vel * fps) + 2); c.set(1, a); F = []
    for _ in range(a, b):
        ok, m = c.read()
        if not ok: break
        F.append(m)
    k = 1920 / F[0].shape[1]; g = [cv2.cvtColor(m, cv2.COLOR_BGR2GRAY) for m in F]; r = min(len(F) - 1, int(tr * fps) - a)
    P0 = np.float32(pol) / k; mask = np.zeros_like(g[0]); (x, y), (w, h) = P0.min(0), np.ptp(P0, 0); mask[max(0, int(y - h * .4)):int(y + h * 1.4), max(0, int(x - w * .4)):int(x + w * 1.4)] = 255
    Hs = {r: np.eye(3)}
    for paso in (1, -1):
        i = r
        while 0 <= i + paso < len(F):
            Pi = cv2.perspectiveTransform(P0[None], Hs[i])[0]; mk = np.zeros_like(g[0]); (x, y), (w, h) = Pi.min(0), np.ptp(Pi, 0); mk[max(0, int(y - h * .4)):max(1, int(y + h * 1.4)), max(0, int(x - w * .4)):max(1, int(x + w * 1.4))] = 255
            p = cv2.goodFeaturesToTrack(g[i], 700, .004, 6, mask=mk); u, st, _ = cv2.calcOpticalFlowPyrLK(g[i], g[i + paso], p, None, winSize=(25, 25), maxLevel=4)
            M, inl = cv2.findHomography(p[st == 1], u[st == 1], cv2.RANSAC, 1.0); Hs[i + paso] = M @ Hs[i]; i += paso
    e = H / alto; x0 = cx - W / e / 2
    A = np.float32([[k * e, 0, -x0 * e], [0, k * e, -y0 * e]])
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "eq=contrast=1.05:saturation=1.12:brightness=0.015,unsharp=5:5:0.5",
        "-c:v", "libx264", "-crf", "15", "-g", "10", "-pix_fmt", "yuv420p", f"{O}{n}.mp4"], stdin=subprocess.PIPE)
    for j in range(N):
        i = min(len(F) - 1, int(round(j / 30 * vel * fps))); m = cv2.warpAffine(F[i], A, (W, H), flags=cv2.INTER_CUBIC)
        P = cv2.perspectiveTransform(P0[None], Hs[i])[0] @ A[:, :2].T + A[:, 2]
        ff.stdin.write(pinta(m, P, np.clip((j - 3) / 22, 0.001, 1), grid).tobytes())
    ff.stdin.close(); ff.wait(); print(n, v, len(F), "fotogramas")
