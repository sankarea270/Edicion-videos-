# High Academy · vídeo 6 — «Tres modalidades»

Pedido (31-12-2026): «comencemos con este nuevo vídeo siguiendo con el estilo». Cuatro tomas de cámara (`HIGH-ACADEMY/brutos/video-006/T1V6…T4V6.MP4`, 4K vertical a 29,97 fps; no están en git).

Guion (dicho por la presentadora): ¿quieres ser el próximo cachimbo de la UNSAAC?, la academia más exclusiva del Cusco; para este verano, tres modalidades: Ordinario (los que ya terminaron el cole),
Primera Opción (4.º y 5.º de secundaria) y Reforzamiento Escolar (1.º, 2.º y 3.º de secundaria); 35 alumnos por salón en Ordinario y Primera Opción y solo 15 en Reforzamiento Escolar; reserva tu vacante.

| Paso | Archivo |
| --- | --- |
| Transcripción | Parakeet (`T?V6_palabras.json`), Whisper medium (`whisper/`), alineado forzado por palabra `alinear_palabras.py` → `T?V6_alineado.json` |
| Montaje | `edl.json` (30 fps; 120 ppm = 15 fotogramas por pulso; todos los cortes caen en pulso) |
| Seguimiento | `02_recursos/siluetas/rastreo_fachada.py` → `seguimiento_fachada_T1.npy`; `rastreo_suelo.py` → `seguimiento_suelo_T2.npy` |
| Recorte de la presentadora | `siluetas/rvm_toma.py` (tomas completas, para que las letras del lugar pasen por detrás) y `siluetas/silueta_v001.py` (titulares de detrás de la cabeza) |
| Piezas 3D | `02_recursos/3d/piezas_v001.py` (Blender): letras de plaza 4.º 5.º 1.º 2.º 3.º con su sombra, carpetas y cifra que gira de 35 a 15 |
| Base | `montar_v001.py <trabajo> base a b` por partes → `03_escenas/reel/assets/video/base_v001.mp4` |
| Voz | `02_recursos/audio/limpiar_v001.py` y `voz_v001.py` |
| Mezcla | `02_recursos/audio/spray_v001.py` (aerosol) y `mezcla_v001.py` |
| Composición | `03_escenas/reel/construir_v001.py` → `index.html` |
| Cambios v002 | `02_recursos/cierre_modalidades_v002.py` (imagen de cierre nueva), `CIERRE=cierre-high-academy_modalidades.png python3 montar_v001.py <trabajo> base 900 1335` → `base_v002.mp4`, `construir_v002.py`; la mezcla es la de la v001 |

Los clips de `assets/video/` y los WAV de voz y mezcla no están en git: se regeneran con los pasos de arriba.
