import cv2,numpy as np,sys
N0,N1=int(sys.argv[1]),int(sys.argv[2]); F=38
def cuadro(f):  # cuatro esquinas de la pantalla azul en 4K, ajustando una recta por lado
    s=cv2.resize(f,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); h=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); m=cv2.inRange(h,(105,140,80),(130,255,255)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+st[1:,4].argmax()
    c=max(cv2.findContours((l==k).astype("u1"),0,1)[0],key=len); hu=cv2.convexHull(c)[:,0].astype("f4"); (cx,cy),(w,H),a=cv2.minAreaRect(hu); b=cv2.boxPoints(((cx,cy),(w,H),a)); 
    b=b[np.argsort(b.sum(1))]; tl=min(b,key=lambda p:p[0]*.27+p[1]); br=max(b,key=lambda p:p[0]*.27+p[1]); o=[p for p in b if (p!=tl).any() and (p!=br).any()]; tr=max(o,key=lambda p:p[0]); bl=min(o,key=lambda p:p[0]); Q=[tl,tr,br,bl]; L=[]; P=c[:,0].astype("f4")
    for i in range(4):
        A,B=Q[i],Q[(i+1)%4]; d=B-A; le=np.linalg.norm(d); d/=le; r=P-A; t=r@d/le; e=np.abs(r@np.array([-d[1],d[0]])); q=P[(t>(.2 if i%2 else .74 if i==0 else .2))&(t<(.8 if i%2 else .9 if i==0 else .8))&(e<26)]
        if i==0: q=np.vstack([q,P[(t>.1)&(t<.26)&(e<26)]])
        vx,vy,x,y=cv2.fitLine(q,cv2.DIST_HUBER,0,.01,.01).ravel(); L.append((np.array([x,y]),np.array([vx,vy])))
    def cr(a,b): M=np.array([a[1],-b[1]]).T; return a[0]+a[1]*np.linalg.solve(M,b[0]-a[0])[0]
    return np.array([cr(L[3],L[0]),cr(L[0],L[1]),cr(L[1],L[2]),cr(L[2],L[3])])*2
if sys.argv[3]=="pista":
    c=cv2.VideoCapture("mk/t2160.mp4"); c.set(1,F); Q=[]
    for i in range(90): ok,f=c.read(); Q.append(cuadro(f))
    Q=np.array(Q); from scipy.ndimage import gaussian_filter1d,median_filter; Q=median_filter(Q,(5,1,1)); S=gaussian_filter1d(Q,1.6,axis=0); print("temblor px",np.abs(Q-S).max(),np.abs(Q-S).mean()); np.save("tel/q.npy",S); sys.exit()
Q=np.load("tel/q.npy"); c=cv2.VideoCapture("mk/t2160.mp4"); c.set(1,F+N0)
E=.62; T=np.array([[E,0,0],[0,E,0],[0,0,1.]]); ce=Q[40].mean(0); T[0,2]=590-ce[0]*E; T[1,2]=800-ce[1]*E
for i in range(N0,N1):
    ok,f=c.read(); g=f.astype("f4"); b,v,r=g[...,0],g[...,1],g[...,2]
    dom=v-np.maximum(r,b); fondo=np.clip((dom-14)/34,0,1); al=1-fondo; al=np.clip((al-.12)/.8,0,1)
    az=np.clip((b-np.maximum(r,v)-40)/60,0,1)
    hu=np.zeros(f.shape[:2],"f4"); cv2.fillConvexPoly(hu,cv2.convexHull(Q[i].astype("i4")),1.); az*=cv2.dilate(hu,np.ones((25,25)))
    gr=.8*r+.1*v+.1*b; gr=np.clip((gr/255-.04)*1.06,0,1); gr=gr**1.05; gr=gr*.92
    ui=cv2.imread(f"tel/ui/{i:03d}.png"); h,w=ui.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),Q[i].astype("f4")); sc=cv2.warpPerspective(ui,M,(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype("f4")/255
    # el azul de la pantalla se refleja en el marco: en gris queda limpio
    im=np.dstack([gr]*3); im=im*(1-az[...,None])+sc*az[...,None]; al=np.maximum(al,az)
    o=cv2.warpAffine(np.dstack([im*al[...,None],al]),T[:2],(1080,1500),flags=cv2.INTER_AREA); a=o[...,3:]; o[...,:3]=np.where(a>.003,o[...,:3]/np.maximum(a,.003),0)
    cv2.imwrite(f"tel/f/{i:04d}.png",(np.clip(o,0,1)*255+.5).astype("u1"),[1,2])
