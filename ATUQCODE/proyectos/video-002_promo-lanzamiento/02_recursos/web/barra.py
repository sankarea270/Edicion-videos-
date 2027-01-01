# pantalla de móvil: barra de estado + la web real debajo. python3 barra.py <carpeta> <color del cielo b,g,r>
import cv2,numpy as np,sys,glob,os
from concurrent.futures import ThreadPoolExecutor
n=sys.argv[1]; col=np.array([float(x) for x in sys.argv[2].split(',')],'f4'); W='/tmp/claude-0/s/582414060298/scratchpad/a2/web/'; e=cv2.imread(W+'est_cl.png',-1).astype('f4'); a=e[...,3:]/255; os.makedirs(W+n+'_s',exist_ok=True)
def f(p):
    im=cv2.imread(p); im=cv2.resize(im,(780,1688)); o=np.zeros_like(im); o[104:]=im[:1584]; g=np.linspace(0,1,104)[:,None,None]**2.2; top=im[0:1].astype('f4').mean(1,keepdims=True)*0+col; b=np.repeat(np.repeat(top,104,0),780,1)*(1-g)+cv2.blur(im[0:3],(31,1)).mean(0,keepdims=True)*g; b=b*(1-a)+e[...,:3]*a; o[:104]=np.clip(b,0,255); cv2.imwrite(W+n+'_s/'+os.path.basename(p)[:4]+'.jpg',o,[1,96])
with ThreadPoolExecutor(4) as x: list(x.map(f,sorted(glob.glob(W+n+'/*.png'))))
print(n,len(os.listdir(W+n+'_s')))
