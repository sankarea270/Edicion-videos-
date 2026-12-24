# High Academy · vídeo 4 — «Cómo llegar a High Academy»

Pedido (23-12-2026): tomas grabadas + tomas de apoyo de dron + vídeo de referencia; estilo de la academia, música acorde, efectos de sonido y la
animación de cierre con la imagen de cierre.

| Paso | Archivo |
| --- | --- |
| Transcripción | Parakeet (`*_palabras.json`), Whisper medium (`whisper/`), alineado forzado por palabra `alinear_palabras.py` → `*_alineado.json` |
| Montaje y voz | `montar_v001.py` → `edl.json`, `palabras_montaje.json`, clips y `voz_v001.wav` (cortes en el pulso de la música, ±16 ms) |
| Recorte de las chicas | `02_recursos/siluetas/generar_siluetas.py` (p01_T1 1100 · p06_T3 1100 · p11_T6 900) |
| Etiquetas pegadas al dron | `02_recursos/seguimiento/seguir_drones.py` + `puntos.json` → `seguimiento.json` |
| Composición | `03_escenas/reel/construir_v002.py` + `base_ha.py` (estilo aprobado del vídeo 3) |
| Audio | `02_recursos/audio/sintetizar_sfx_v001.py`, `mezcla_v002.py`; fuentes en `02_recursos/audio/FUENTES.md` |

Los clips de `assets/video/` y los WAV no están en git: se regeneran con los pasos de arriba (si faltan los 4K, usar `00_fuente/ligeras/` y `TOMAS-APOYO/dron/`).
