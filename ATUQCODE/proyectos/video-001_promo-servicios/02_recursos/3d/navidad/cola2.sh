cd /tmp/claude-0/s/582414060298/scratchpad/atuq
while pgrep -f nav/cola.sh >/dev/null; do sleep 3; done
s=$(date +%s); node hoyo/r.js b 121 152; echo "hoyo_b $(( $(date +%s)-s )) s"
s=$(date +%s); vb/bin/python bl/esc_nav.py laptop 0 76 -e.75 2>&1 | grep -E "LISTO|Error"; echo "laptop $(( $(date +%s)-s )) s"
