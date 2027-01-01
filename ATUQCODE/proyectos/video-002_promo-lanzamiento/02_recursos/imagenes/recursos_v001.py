"""Imágenes de la composición: tarjetas, capturas reales de las webs, pompas y fondo desenfocado. Uso: python3 recursos_v001.py <carpeta de trabajo> <assets/img>"""
import cv2,numpy as np,sys,glob,shutil
S,O=sys.argv[1],sys.argv[2]; WEB='/home/user/atuqcode-web/public/projects/'
def web(n,im,w,q=90): h=round(im.shape[0]*w/im.shape[1]); cv2.imwrite(f'{O}/{n}.webp',cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,q])
for p in glob.glob(S+'/tar/c_*.png'): im=cv2.imread(p); web(p.split('/')[-1][:-4],im,im.shape[1],92)
ld=cv2.imread(S+'/web/lad_d_0.png'); web('p_ladera',ld,760); web('p_forge',cv2.imread(WEB+'forge/inicio.webp'),760); web('p_forge2',cv2.imread(WEB+'forge/zonas.webp'),760)
L=sorted(glob.glob(S+'/web/lad/*.png')); a=cv2.imread(L[40]); web('p_cereza',a[330:1330],480); a=cv2.imread(L[-1]); web('p_taza',a[560:1560],480); web('p_origen',cv2.imread(WEB+'ladera/origen.webp')[:, 300:960],480)
web('p_forge_m',cv2.imread(WEB+'forge/movil.webp'),420); web('p_atuq_m',cv2.imread(S+'/web/atq_m_0.png'),420)
h=cv2.imread(S+'/web/atq_d_0.png'); cv2.imwrite(O+'/hero.webp',h,[cv2.IMWRITE_WEBP_QUALITY,95]); web('p_atuq',h,760)
g=cv2.GaussianBlur(cv2.resize(h,(1440,810)),(0,0),16); g=cv2.resize(g,(1900,1069))[:, 560:1160]; g=cv2.resize(g,(1080,1924)); g=cv2.GaussianBlur(g,(0,0),22); cv2.imwrite(O+'/hero_des.jpg',np.clip(g.astype('f4')*1.15+np.random.default_rng(1).normal(size=g.shape)*1.1,0,255),[cv2.IMWRITE_JPEG_QUALITY,95])
# pompa: película fina con borde de Fresnel, irisado azul y dos brillos
n=640; y,x=np.mgrid[0:n,0:n]; x=(x-n/2+.5)/(n/2-6); y=(y-n/2+.5)/(n/2-6); r=np.sqrt(x*x+y*y); z=np.sqrt(np.clip(1-r*r,0,1)); fr=(1-z)**3.2
ins=np.clip((1-r)*n/2/1.5,0,1); ang=np.arctan2(y,x); ir=.5+.5*np.sin(ang*2+r*5)
al=.05+.62*fr+.10*np.clip(-y*.6-x*.5,0,1)*(r>.55); def_=lambda cx,cy,sx,sy,a:np.exp(-((((x-cx)*np.cos(a)+(y-cy)*np.sin(a))/sx)**2+((-(x-cx)*np.sin(a)+(y-cy)*np.cos(a))/sy)**2))
b1=def_(-.42,-.60,.26,.085,-.62); b2=def_(.50,.62,.16,.045,-.68); b3=def_(-.66,-.30,.05,.03,-1.1); br=np.clip(b1*.95+b2*.7+b3*.8,0,1)
c=np.stack([255*np.ones_like(r),(196+50*ir),(160+70*ir)],-1); c=c*(1-fr[...,None]*.25)+np.array([255,255,255.])*fr[...,None]*.25; A=np.clip(al+br,0,1)*ins; c=(c*(al/np.maximum(al+br,1e-3))[...,None]+255*(br/np.maximum(al+br,1e-3))[...,None]); cv2.imwrite(O+'/pompa.webp',np.dstack([np.clip(c,0,255),A*255]).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,95])
b=cv2.imread(S+'/bl/bolsa/0000.png'); cv2.imwrite(O+'/bolsa.webp',b,[cv2.IMWRITE_WEBP_QUALITY,95])
shutil.copy(S+'/tar/signos.json',O+'/signos.json'); print('ok',len(glob.glob(O+'/*')))
