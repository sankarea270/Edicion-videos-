"""v005 · La composición de la v002 con los textos y objetos de la voz en off (S4) en el instante real de cada palabra, y «prestarte» (S6) igual.
Los tiempos de la v002 se midieron con el viento encima y varias palabras salían de 0,1 a 0,36 s tarde; ahora se miden sobre la voz limpia (limpiar_v004.py). Diseño, resto de escenas y duración: los de la v002.
Voz (local S4): Porque .16 · sabemos .42 · tiempo 1.10 · vale 1.36 · te 2.11 · atención 2.70 · rápida 3.22 · personalizada 3.80 · y sin 4.76 · complicaciones 5.03 · innecesarias 5.76 (fin 6.46). S6: prestarte 2.86.
Uso (desde 03_escenas/reel): python3 construir_v005.py  → index.html y compositions/"""
import pathlib, sys
s = pathlib.Path("construir_v002.py").read_text(); i, j, k = s.index("# ---------------------------------------------------------------- S4"), s.index("# ---------------------------------------------------------------- S5"), s.index("# ---------------------------------------------------------------- S7"); A, S4, M, Z = s[:i], s[i:j], s[j:k], s[k:]
def cambia(t, L):
    for a, b in L: assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
    return t
S4 = cambia(S4, [
    ('BG(tl, "#s4-a", 1.24, 0.035); CHIP(tl, "#s4-a", 1.70);', 'BG(tl, "#s4-a", 1.08, 0.028); CHIP(tl, "#s4-a", 1.34);'),
    ('strokeDashoffset: 124, duration: 0.44, ease: "power2.inOut", immediateRender: false }}, 1.24);', 'strokeDashoffset: 124, duration: 0.27, ease: "power2.inOut", immediateRender: false }}, 1.08);'),
    ('svgOrigin: "240 240", duration: 0.44, ease: "power2.inOut", immediateRender: false }}, 1.24);', 'svgOrigin: "240 240", duration: 0.27, ease: "power2.inOut", immediateRender: false }}, 1.08);'),
    ('immediateRender: false }}, 1.66);', 'immediateRender: false }}, 1.31);'), ('immediateRender: false }}, 1.70);', 'immediateRender: false }}, 1.35);'),
    ('"#s4-raf line", 60, 1.70, 0.18)', '"#s4-raf line", 60, 1.35, 0.18)'), ('immediateRender: false }}, 1.86);', 'immediateRender: false }}, 1.51);'),
    ('OUT(tl, "#s4-a", 2.12);', 'OUT(tl, "#s4-a", 1.98);'), ('ease: "power2.in" }}, 2.10);', 'ease: "power2.in" }}, 1.96);'),
    ('SM(tl, "#s4-b", 2.26); BG(tl, "#s4-b", 2.91, 0.03);', 'SM(tl, "#s4-b", 2.12); BG(tl, "#s4-b", 2.69, 0.028);'), ('immediateRender: false }}, 2.34);', 'immediateRender: false }}, 2.14);'),
    ('immediateRender: false }}, 2.86);', 'immediateRender: false }}, 2.64);'), ('"#s4-ding path", 50, 2.92, 0.18, 0.02)', '"#s4-ding path", 50, 2.70, 0.18, 0.02)'), ('immediateRender: false }}, 3.2);', 'immediateRender: false }}, 2.98);'), ('immediateRender: false }}, 2.94);', 'immediateRender: false }}, 2.72);'),
    ('PEGA(tl, "#s4-r", 3.46, -4); PEGA(tl, "#s4-pe", 3.92, 3);', 'PEGA(tl, "#s4-r", 3.17, -4); PEGA(tl, "#s4-pe", 3.75, 3);'), ('OUT(tl, "#s4-b", 4.42);', 'OUT(tl, "#s4-b", 4.50);'), ('stagger: 0.03 }}, 4.42);', 'stagger: 0.03 }}, 4.50);'),
    ('SM(tl, "#s4-c", 4.62); BG(tl, "#s4-c", 4.90, 0.022); SM2(tl, "#s4-c", 5.66);', 'SM(tl, "#s4-c", 4.72); BG(tl, "#s4-c", 5.01, 0.022); SM2(tl, "#s4-c", 5.74);'), ('4.72 + k * 0.09', '4.82 + k * 0.09'),
    ('"#s4-vie path", 1600, 5.54, 0.34, 0.05)', '"#s4-vie path", 1600, 5.62, 0.34, 0.05)'), ('immediateRender: false }}, 5.96);', 'immediateRender: false }}, 6.02);'), ('5.62 + k * 0.035', '5.70 + k * 0.035'),
    ('immediateRender: false }}, 5.92);', 'immediateRender: false }}, 5.96);'), ('"#s4-ok path", 110, 6.04, 0.26)', '"#s4-ok path", 110, 6.06, 0.26)'), ('immediateRender: false }}, 6.0);', 'immediateRender: false }}, 6.04);')])
M = cambia(M, [('BG(tl, "#s6-c", 3.04, 0.03);', 'BG(tl, "#s6-c", 2.87, 0.03);'), ('x: 700, duration: 0.86,', 'x: 700, duration: 0.72,'), ('scaleX: 1, duration: 0.86,', 'scaleX: 1, duration: 0.72,'), ('immediateRender: false }}, 3.02);', 'immediateRender: false }}, 2.86);'), ('immediateRender: false }}, 3.04);', 'immediateRender: false }}, 2.88);')])
A = cambia(A, [('tl.fromTo("#s1-bill", {{ y: 70, rotate: 0 }}', 'tl.fromTo("#s1-bill", {{ y: 0, rotate: 0 }}')])      # v002: el billete saltaba hacia abajo durante un cuadro (1,60 s); ahora sale desde donde está
Z = cambia(Z, [('mezcla_v002.wav', 'mezcla_v005.wav')]); sys.argv = ["construir_v002.py"]
exec(compile(A + S4 + M + Z, "construir_v002.py", "exec"), {"__name__": "__main__", "__file__": str(pathlib.Path("construir_v002.py").resolve())}); print("ok · v005")
