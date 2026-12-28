# Habita.pe · vídeo 1 nuevo (tomas colorizadas)

Vídeo hecho de nuevo (no es una corrección del montaje anterior). El presentador y su voz salen solo de las tomas colorizadas que pasó
el usuario el 22-12-2026 (`brutos/video-001_tomas-colorizadas/`). Del trabajo anterior solo se reutilizan tomas de apoyo y tipografía, con su permiso.

**ESTADO: v003 aprobada el 23-12-2026 (en `entregas/`). v004 con correcciones del 28-12-2026, en revisión.**

## v004 (28-12-2026) · 60,4 s
| Pedido | Cómo quedó |
|---|---|
| 0:02–0:04, «meses» y «nadie» no detectan bien la cabeza | Recorte nuevo de la toma 1 (`silueta_fina.py`: birefnet-portrait sobre cabeza y hombros, flujo óptico entre fotogramas, borde sin el color del fondo). Además, «meses» pasa de 305 a 250 px y «nadie» de 360 a 280 px, más arriba: solo rozan el pelo |
| 0:08–0:09, cambiar las fotos en negro | Las tres fotos «malas» del usuario (28-12-2026) a todo color, sin filtro: fachada → casa → cuarto; la línea convierte el cuarto en la sala buena. Se recortaron los márgenes blancos, el coche con matrícula y los rótulos ajenos (`fotos_v004.py`) |
| 2 s más de imagen de cierre | 54,1–60,4 s; la música sigue y se apaga al final (`mezcla_v004.py`; voz, efectos y niveles iguales) |

Todo lo demás, igual que la v003. Generador: `construir_v004.py`.
Render: `04_versiones/v004.mp4` (194 MB, 1812 fotogramas, −13,8 LUFS, pico −1,2 dBFS). Enviada el 28-12-2026. Control: check 0 errores; 10,0–55,6 s sin cambios frente a la v003; audio idéntico hasta 56,5 s. Capturas: `05_revision/render_v004.jpg` y `pelo_v004.jpg`.

## v003 (23-12-2026)
Sobre la v002: «está perfecto, solo cambia las fotos o vídeos del carrusel por otros de terrenos o casas con vista de su área».
Carrusel de «creamos videos» (21,9–24,1 s): seis tomas aéreas en movimiento, cada una con el contorno de su terreno pegado al suelo
(`02_recursos/imagenes/areas.py` → `assets/broll/area1–6.mp4`), sin m² porque no hay datos reales. Botón de reproducir en la esquina.
Todo lo demás, igual que la v002 (misma mezcla). Generador: `construir_v003.py`.

## v002, enviada a revisión (1080×1920, 30 fps, 58,4 s)
| Pedido | Cómo quedó |
|---|---|
| Música del usuario | «Funky» (Nastelbom) desde su golpe de entrada (17,80 s) |
| Tomas colorizadas | T1, T3, T4, T5, T6 en imagen; T2 solo voz en off |
| 0:07 fotos con efecto | Sus 3 fotos: apagadas en el visor → una línea barre y aparecen vivas (6,6–11,1 s) |
| 0:02 imágenes | Los 3 anuncios suben como tarjetas «EN VENTA» (1,5–3,2 s) y vuelven en el carrusel de «creamos videos» (21,9–24,1 s) |
| 0:56 quitar cierre | Sin cierre propio: solo la imagen oficial `MARCA-HABITA/cierre/cierre-habita.png` (54,1–58,4 s) |
| Voz más alta, música y efectos más bajos | Voz −13,5 LUFS; música 15 LU por debajo al hablar; efectos ~6 dB menos que en el montaje anterior |

- v001 (no enviada): el carrusel reaparecía en 27,9 s sobre «para llegar a»; corregido en `construir_v002.py` (misma mezcla `mezcla_v001.py`).
- Estilo: Inter Tight 800/600, blanco, verde #45d985–#1fae57, noche #06140c, claro #f3f7f3. Texto detrás del presentador (silueta con rembg).
- «tu precio / mercado», «vistas / guardados / mensajes» y el tablero del CRM son ilustraciones sin cifras (no hay datos reales).
- Voz: `montar.py` coloca cada toma midiendo su retardo; `05_revision/sync.py` confirma 0 ms respecto al original.
- Los tiempos de `construir_v002.py` y `mezcla_v001.py` están en tiempos de la transcripción; ambos aplican el desplazamiento por toma.

## Regenerar (los clips a 1620×2880 y las siluetas no van a git por tamaño)
1. `00_fuente/*_color_1080.mov`: copias a 1080 de los brutos. 2. `python3 montar.py`
3. `python3 02_recursos/imagenes/silueta.py` (T3V1 40–120, T6V1 0–110) y, para la toma 1, `silueta_fina.py mascaras CARPETA` (unos 16 min) y `silueta_fina.py montar CARPETA`
4. `python3 02_recursos/audio/mezcla_v004.py` 5. en `03_escenas/reel`: `python3 construir_v004.py`, check, render `--quality delivery --crf 12`
