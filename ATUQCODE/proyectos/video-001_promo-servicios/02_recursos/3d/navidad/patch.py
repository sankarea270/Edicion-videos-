"""Genera bl/esc_nav.py a partir de bl/esc.py: las mismas escenas de v001 con decoración navideña (salidas n_*)."""
S="/tmp/claude-0/s/582414060298/scratchpad/atuq/"; t=open(S+"bl/esc.py").read()
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r("from lib import *","from lib import *; from nav import *")
r('saca("tienda"','saca("n_tienda"'); r('saca("muro"','saca("n_muro"'); r('saca("linea"','saca("n_linea"'); r('saca("gato_"+modo','saca("n_gato_"+modo'); r('saca("maquina"','saca("n_maquina"'); r('saca("poster"','saca("n_poster"'); r('saca("idea"','saca("n_idea"')
# tienda: gorro, nieve en la cornisa y el letrero, luces, corona y arbolito
r('g,_=gato(.62,(1.12,.15,2.64),math.radians(-14)); g.parent=R','g,ob=gato(.62,(1.12,.15,2.64),math.radians(-14)); gorro_gato(ob); g.parent=R\n    nieve(-1.72,1.72,-.97,.97,2.63,.1,R,borde="f"); nieve(-1.25,1.25,-.96,-.84,3.19,.07,R,borde="f",sem=5); LU=luces([(-1.7,-1.0,2.52),(-.85,-1.0,2.52),(0,-1.0,2.52),(.85,-1.0,2.52),(1.7,-1.0,2.52)],.13,6,R)\n    corona(.27,(.93,-1.02,1.32),R); arbol(1.55,(2.05,-1.25,0),R,LU)')
r('R.location=(0,0,.0)\n','R.location=(0,0,.0); brilla(LU,f)\n')
# muro: nieve arriba, guirnalda y gorro
r('g,_=gato(1.02,(1.75,.0,H-.03),math.radians(-24)); g.parent=R','g,ob=gato(1.02,(1.75,.0,H+.05),math.radians(-24)); gorro_gato(ob); g.parent=R; nieve(-W/2,W/2,-.44,.4,H-.06,.13,R,borde="f",sem=9,r=(.1,.2)); LU=luces([(-4.7,-.5,5.75),(-2.45,-.5,5.7),(-.1,-.5,5.75),(2.2,-.5,5.68),(4.6,-.5,5.75)],.5,9,R,rad=.075)')
r('cam((-1.6+eo(f/60)*1.9+f*.006,-20,5.2),(.1,0,5.55),54)','cam((-1.6+eo(f/60)*1.9+f*.006,-20,5.2),(.1,0,5.55),54); brilla(LU,f)')
# tienda en línea
r('g,_=gato(.72,(1.75,-.55,0),math.radians(-32))','g,ob=gato(.72,(1.75,-.55,0),math.radians(-32)); gorro_gato(ob); nieve(-1.46,1.46,-.17,.02,4.72,.08,R,borde="f",sem=4); LU=luces([(-1.42,-1.0,3.98),(-.47,-1.0,3.98),(.47,-1.0,3.98),(1.42,-1.0,3.98)],.17,6,R,rad=.05)')
r('cam((0,-14,2.9),(.3,0,2.42),52)','cam((0,-14,2.9),(.3,0,2.42),52); brilla(LU,f)')
# gato grande: gorro de alambre y sólido
r('g,ob=gato(1,(0,0,0),0); s.frame_set(1);','g,ob=gato(1,(0,0,0),0); s.frame_set(1); go=gorro_gato(ob);')
r('w=o.modifiers.new("w","WIREFRAME"); w.thickness=.012; w.use_replace=True; w.use_even_offset=False; o.data.materials.clear(); o.data.materials.append(m)','w=o.modifiers.new("w","WIREFRAME"); w.thickness=.012; w.use_replace=True; w.use_even_offset=False; o.data.materials.clear(); o.data.materials.append(m)\n        alambre(go,m)')
# máquina: los cubos salen como regalos y la máquina lleva gorro
r('cu_.append(caja("cu",(.78,.78,.78),(0,0,0),az,.09,6,padre=R))','cu_.append(regalo(az,R))'); r('c.hide_render=x<=0','oculta(c,x<=0)')
r('caja("te",(2.0,1.8,.12),(0,0,3.3),ng,.05,padre=R)','caja("te",(2.0,1.8,.12),(0,0,3.3),ng,.05,padre=R); nieve(-1.0,1.0,-.9,.9,3.35,.09,R,borde="f",sem=6); gg=gorro(1.6); gg.parent=R; gg.location=(.38,-.2,3.42); gg.rotation_euler=(0,math.radians(-9),math.radians(8)); LU=luces([(-1.12,-1.1,3.17),(0,-1.1,3.17),(1.12,-1.1,3.17)],.09,8,R,rad=.045)')
r('cam((0,-13,4.4),(.05,0,1.75),50)','cam((0,-13,4.4),(.05,0,1.75),50); brilla(LU,f)')
# póster
r('g,_=gato(1.62,GP,math.radians(-40));','g,ob=gato(1.62,GP,math.radians(-40)); gorro_gato(ob);')
# idea: la esfera termina como adorno de Navidad
r('piso(-1.75); luz("AREA",(-4,-5,7),(0,0,0),700,3)','E=colgante(1.35); piso(-1.75); luz("AREA",(-4,-5,7),(0,0,0),700,3)')
r('kk=eio((f-FO-2)/16);','kk=eio((f-FO-2)/16); ke=eo((f-FO-10)/12); E.scale=(max(ke,.001),)*3; oculta(E,ke<=0);')
# portátil: el gorro cae sobre la esquina de la pantalla al terminar de abrirse
r('saca("laptop"','saca("n_laptop"'); r('o.location=(0,-.058,1.44); o.parent=T; pon(o,pan)','o.location=(0,-.058,1.44); o.parent=T; pon(o,pan); gl=gorro(1.25); gl.parent=T; gl.rotation_euler=(math.radians(6),math.radians(12),0)')
r('k=eo(f/30); T.rotation_euler','q=eo((f-15)/14); gl.location=(1.72,-.02,2.9+1.2*(1-q)); gl.scale=(1.25*max(q,.001),)*3; oculta(gl,q<=0); k=eo(f/30); T.rotation_euler')
open(S+"bl/esc_nav.py","w").write(t)
