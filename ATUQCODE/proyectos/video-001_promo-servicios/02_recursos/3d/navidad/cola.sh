cd /tmp/claude-0/s/582414060298/scratchpad/atuq
corre(){ s=$(date +%s); vb/bin/python bl/esc_nav.py $1 $2 $3 -e$4 2>&1 | grep -E "LISTO|Error"; echo "$1 $2 $3 $(( $(date +%s)-s )) s"; }
corre idea 95 124 .7; corre gsol 42 100 .8; corre gmal 0 73 .8; corre maquina 0 78 .75; corre linea 0 76 .75; corre muro 0 57 .8; corre tienda 0 93 .8; corre poster 0 109 .75
