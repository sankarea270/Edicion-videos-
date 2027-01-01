"""Papel kraft propio (ruido + fibras) con la etiqueta estampada. Uso: python3 kraft.py <carpeta>/"""
import cv2,numpy as np,sys
S=sys.argv[1]; e=cv2.imread(S+'et.png'); print('lee QR:',cv2.QRCodeDetector().detectAndDecode(e)[0])
W,H=2600,4680; r=np.random.default_rng(8); n=np.zeros((H,W),'f4')
for s,a in ((6,.9),(24,.7),(90,.6),(320,.8)): q=r.normal(size=(H//s+3,W//s+3)).astype('f4'); n+=a*cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)
n+=.9*r.normal(size=(H,W)).astype('f4'); f=np.zeros((H,W),'f4')
for i in range(26000):
    x,y=r.integers(0,W),r.integers(0,H); a=r.normal()*.5+1.57*(r.random()<.25); l=r.integers(14,60); cv2.line(f,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(r.choice([-1,1])*r.uniform(.3,1)),1,cv2.LINE_AA)
f=cv2.GaussianBlur(f,(0,0),.8); k=1+.018*n+.085*f; im=np.array([104,150,190],'f4')[None,None]*k[...,None]
t=1-cv2.cvtColor(e,cv2.COLOR_BGR2GRAY).astype('f4')/255; E=1700; t=cv2.resize(t,(E,E),interpolation=cv2.INTER_AREA); t=cv2.GaussianBlur(t,(0,0),1.0); m=np.zeros((H,W),'f4'); x0=(W-E)//2; y0=H//2-E//2; m[y0:y0+E,x0:x0+E]=t
m*=np.clip(.93+.05*n+.10*f,.6,1); im=im*(1-m[...,None])+np.array([26,20,18],'f4')*m[...,None]
im=np.clip(im,0,255).astype('u1'); cv2.imwrite(S+'kraft.png',im); print('lee en kraft:',cv2.QRCodeDetector().detectAndDecode(cv2.resize(im[y0:y0+E,x0:x0+E],(1100,1100),interpolation=cv2.INTER_AREA))[0])
