"""Busca destellos de un solo cuadro zona a zona (más fino que cuadros_sueltos.py): una zona cambia mucho al entrar y al salir, y antes y después se parece. Hay que mirar la hoja: los movimientos rápidos también salen. Uso: saltos.py video hoja.jpg"""
import subprocess, sys, numpy as np, cv2
p = subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","scale=180:320:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
b = np.frombuffer(p, np.uint8).reshape(-1,320,180,3); f = b.astype(np.int16)
def z(x,y): q=np.abs(f[x]-f[y]).mean(2); return np.array([[q[i*40:(i+1)*40, j*45:(j+1)*45].mean() for j in range(4)] for i in range(8)])
Z=[z(k,k+1) for k in range(len(b)-1)]
# zona a zona: cambia mucho al entrar y al salir, y antes y después se parecen
R=[]
for k in range(1,len(b)-1):
    a,c,e=Z[k-1],Z[k],z(k-1,k+1); m=np.minimum(a,c); s=(m>9)&(e<.6*m)
    if s.any(): R.append((k, round(float(m[s].max()),1), int(s.sum())))
print(R)
ks=[r[0] for r in R][:40]
if ks: cv2.imwrite(sys.argv[2], np.vstack([np.hstack([np.vstack([b[k-1],b[k],b[k+1]]) if k else np.zeros((960,180,3),np.uint8) for k in (ks[i:i+14]+[0]*14)[:14]]) for i in range(0,len(ks),14)]))
