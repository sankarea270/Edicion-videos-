"""Busca cuadros sueltos dañados: un cuadro muy distinto del anterior Y del siguiente, cuando esos dos se parecen entre sí. Uso: sueltos.py video hoja.jpg"""
import subprocess, sys, numpy as np, cv2
p = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","scale=180:320:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
b = np.frombuffer(p, np.uint8).reshape(-1, 320, 180, 3); f = b.astype(np.int16)
def d(x, y): # la peor de 8×4 zonas, para ver también fallos parciales
    q = np.abs(f[x] - f[y]).mean(2); return max(q[i*40:(i+1)*40, j*45:(j+1)*45].mean() for i in range(8) for j in range(4))
M = [k for k in range(1, len(b)-1) if min(d(k,k-1), d(k,k+1)) > 14 and d(k-1,k+1) < .55*min(d(k,k-1), d(k,k+1))]
print(len(b), "cuadros; sospechosos:", [(k, round(k/30, 2), round(min(d(k,k-1), d(k,k+1)), 1), round(d(k-1,k+1), 1)) for k in M])
if M: cv2.imwrite(sys.argv[2], np.hstack([np.vstack([b[k-1], b[k], b[k+1]]) for k in M[:14]]))
