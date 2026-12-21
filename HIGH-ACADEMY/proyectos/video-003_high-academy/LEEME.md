# High Academy · vídeo 3 — «Te doy tres ventajas para matricularte» (profe Miguel Ugarte, «el zorro de física»)

Pedido del cliente (21-12-2026): «Este clip faltaba, únelo y ordénalo; mejora los diseños, transiciones, efectos y más;
toma de referencia Habita y Prestaclick: tienen estilos y animaciones, pero en la academia falta eso».
De Habita y Prestaclick se toman SOLO las técnicas de animación; la identidad es 100 % High Academy (Poppins, paleta del
logo, estrella de 8 puntas, logo y cierre de la marca), como manda `HIGH-ACADEMY/CLAUDE.md`.

| Carpeta | Contenido |
| --- | --- |
| `00_fuente/` | Copias 1080×1920 de T1V3, T2V3, T2V3_1 y T3V3 (Lanczos, 30 fps, CRF 14, sin tocar el color; no se suben a git) |
| `01_transcripcion/` | Parakeet (`*_palabras.json`), Whisper medium (`whisper/`), alineado por energía (`alinear_palabras.py` → `*_alineado.json`) y `palabras_montaje.json` |
| `02_recursos/` | meme (`memes/FUENTES.md`), audio (`audio/FUENTES.md`: voz, música del usuario, efectos sintetizados, mezcla), siluetas |
| `03_escenas/reel/` | Proyecto HyperFrames: `construir_v001.py` genera las composiciones; `seguir_fichas.py` sigue los folletos |
| `04_versiones/` | Renders vNNN (no se suben a git) |
| `05_revision/` | Notas de control de calidad |

Orden de las tomas (`montar_edl.py` → `edl.json`):
1. T1V3 0,45–6,14 s: «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.»
2. Meme Patacláun «¡La curiosidad me está matando!» (Pinterest; frase completa, solo su voz).
3. T2V3_1 0,91–4,50 s (clip que faltaba, 4K): «Número 1. Profesores top con alto nivel académico.»
   Sustituye al mismo tramo de T2V3, que solo existía en 720p.
4. T3V3 0,50–3,74 s: «Número 2, fichas y boletines actualizados.»
5. Cierre del cliente de 8 s, con acercamiento y logo animado (el aprobado en el vídeo 2 v014+).

Solo llegaron grabadas las ventajas 1 y 2: no se inventa la tercera ni se muestra una lista de tres.
Datos: solo lo que dice la voz y la imagen de cierre (Ciclo Verano 2027, grupos A, B, C y D, inicio 04 de enero, 963 846 115).
