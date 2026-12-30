import sys,glob,re,os
from PIL import Image,ImageDraw
d=max(glob.glob(".hyperframes/artifacts/snapshots/*/"),key=os.path.getmtime); fs=glob.glob(d+"**/*.png",recursive=True); k=lambda f:float((re.findall(r"at-([\d.]+)s",f) or ["0"])[0]); fs.sort(key=k); c=int(sys.argv[2]) if len(sys.argv)>2 else 6
im=[Image.open(f).convert("RGB").resize((360,640)) for f in fs]; W=Image.new("RGB",(360*c,640*((len(im)+c-1)//c)))
for i,(m,f) in enumerate(zip(im,fs)): ImageDraw.Draw(m).text((6,6),"%.2f"%k(f),fill="red"); W.paste(m,(360*(i%c),640*(i//c)))
W.save(sys.argv[1],quality=88); print(d,len(im))
