"""Fondos propios de AtuqCode vídeo 2: manchas de color de la marca (azul #3d6cf0, azul claro #b3ccff, azul profundo #16307a) muy desenfocadas y en movimiento lento.
blanco: limpio, con el color solo abajo (escenas de texto) · malla: color en todo el cuadro (escenas de móvil). Bucles perfectos de 12 s.
Uso: python3 fondos_v001.py <carpeta de salida>"""
import numpy as np,cv2,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
OUT=sys.argv[1]; N=360; w,h=135,240; Y,X=np.mgrid[0:h,0:w]; X=X/w; Y=Y/h*16/9
H=lambda s:np.array([int(s[i:i+2],16) for i in (0,2,4)],'f4')
AZ,CL,PR,BL=H("3d6cf0"),H("a9c6ff"),H("16307a"),H("ffffff")
def g(cx,cy,rx,ry,an=0.):
    dx,dy=X-cx,Y-cy; c,s=np.cos(an),np.sin(an); return np.exp(-(((dx*c+dy*s)/rx)**2+((-dx*s+dy*c)/ry)**2))
def blanco(t):
    s,c=np.sin,np.cos; a=2*np.pi*t; im=np.ones((h,w,3),'f4')*BL
    L=[(CL,.95,(.12+.06*s(a),1.74+.03*c(a),.46,.20+.02*s(2*a))),(CL,.95,(.98+.05*c(a+1),1.70+.04*s(a),.40,.24)),(AZ,.80,(.56+.10*s(a+.6),1.84+.02*c(2*a),.20+.03*s(a),.25+.03*c(a),.5+.25*s(a)))]
    for col,k,p in L: m=(k*g(*p))[...,None]; m=np.clip(m*1.15,0,1); im=im*(1-m)+col*m
    return im
def malla(t):
    s,c=np.sin,np.cos; a=2*np.pi*t; im=np.ones((h,w,3),'f4')*H("eef4ff")
    L=[(CL,1.,(.95+.1*s(a),.25+.1*c(a),.55,.42)),(AZ,.97,(-.02+.10*c(a),.38+.12*s(a),.46,.46+.05*s(2*a))),(CL,1.,(.1+.1*s(a+2),1.35+.08*c(a),.5,.36)),(AZ,.93,(1.02+.08*s(a+1),1.48+.10*c(a+1),.44,.42)),(BL,.9,(.52+.1*c(a+.5),.92+.1*s(a+.5),.40,.36)),(BL,.75,(.2+.1*s(a+3),1.8,.4,.2)),(PR,.28,(-.1,.20+.05*s(a),.22,.3))]
    for col,k,p in L: m=(k*g(*p))[...,None]; im=im*(1-m)+col*m
    return im
def hace(n):
    f={"blanco":blanco,"malla":malla}[n]; rng=np.random.default_rng(4); gr=[(rng.random((1920,1080,1),'f4')+rng.random((1920,1080,1),'f4')-1)*1.3 for _ in range(6)]
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv -threads 2 {OUT}/fondo_{n}.mp4",shell=True,stdin=subprocess.PIPE)
    for i in range(N):
        im=cv2.resize(f(i/N),(1080,1920),interpolation=cv2.INTER_CUBIC)+gr[i%6]; p.stdin.write(np.clip(im+.5,0,255).astype('u1').tobytes())
    p.stdin.close(); p.wait(); return n
if __name__=="__main__":
    with ProcessPoolExecutor(2) as e: print(list(e.map(hace,("blanco","malla"))))
