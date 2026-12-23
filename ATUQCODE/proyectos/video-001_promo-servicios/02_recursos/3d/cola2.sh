cd /tmp/claude-0/s/582414060298/scratchpad/atuq
corre(){ s=$(date +%s); vb/bin/python bl/esc.py $1 $2 $3 -e$4 2>&1 | grep -E "LISTO"; echo "$1 $2 $3 $(( $(date +%s)-s )) s"; }
corre tienda 0 93 .8
sed -i 's/samples=int(samples\*.5)/samples=int(samples*.42)/' bl/lib.py
corre muro 0 41 .8; corre laptop 0 76 .75; corre gmal 0 73 .8; corre gsol 53 100 .8; corre maquina 0 78 .75; corre linea 0 76 .75; corre poster 0 109 .75; corre idea 0 124 .7
