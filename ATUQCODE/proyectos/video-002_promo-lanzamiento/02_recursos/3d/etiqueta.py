"""Estampado de la bolsa kraft: código QR real a https://atuqcode.com con el gato de la marca. Uso: uvx --with segno python etiqueta.py <carpeta> <tipografía>"""
import segno,sys,re,base64
B=sys.argv[1]; q=segno.make("https://atuqcode.com",error="h",boost_error=False); M=[list(r) for r in q.matrix]; n=len(M); c=37; L=n*c
svg=open(B+"/marca_mono.svg").read(); ps=re.findall(r'<path fill="([^"]+)" d="([^"]+)"',svg)
W=2000; x0=(W-L)/2; cu=[]
k=7  # hueco central para el gato (la corrección H lo permite)
for y in range(n):
    for x in range(n):
        if M[y][x] and not (abs(x-n//2)<=k//2 and abs(y-n//2)<=k//2): cu.append(f'<rect x="{x0+x*c-.4:.1f}" y="{x0+y*c-.4:.1f}" width="{c+.8}" height="{c+.8}"/>')
g="".join(f'<path fill="{"#fff" if f=="#020307" else "#000"}" d="{d}"/>' for f,d in ps); h=c*6.4; e=h/1288
f64=base64.b64encode(open(sys.argv[2],"rb").read()).decode()
html=f'''<style>@font-face{{font-family:H;src:url(data:font/woff2;base64,{f64});font-weight:100 900}}*{{margin:0}}</style><svg width="{W}" height="{W}" viewBox="0 0 {W} {W}"><rect width="{W}" height="{W}" fill="#fff"/><defs><path id="a" d="M {W/2-830} {W/2} A 830 830 0 0 1 {W/2+830} {W/2}"/><path id="b" d="M {W/2-905} {W/2} A 905 905 0 0 0 {W/2+905} {W/2}"/></defs>
<g fill="#000">{"".join(cu)}<g transform="translate({W/2-413*e-191*e} {W/2-h/2-12*e}) scale({e})">{g}</g><g font-family="H" font-weight="800" font-size="104" letter-spacing="21"><text text-anchor="middle"><textPath href="#a" startOffset="50%">ATUQCODE · CUSCO, PERÚ</textPath></text><text text-anchor="middle"><textPath href="#b" startOffset="50%">ESCANEA Y EMPIEZA</textPath></text></g><circle cx="{W/2-868}" cy="{W/2+10}" r="13"/><circle cx="{W/2+868}" cy="{W/2+10}" r="13"/></g></svg>'''
open(B+"/bolsa/et.html","w").write(html); print("QR",n,"módulos",q.designator)
