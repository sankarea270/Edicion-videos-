# High Academy · vídeo 5 — «Trayectoria comprobada»

Pedido (24-12-2026): «pasemos con el vídeo 5, te paso las tomas y también otro con tomas de apoyo y un vídeo de referencia; mejóralo a nuestro caso con nuestro método;
ponle música, efectos y así como siempre».

| Paso | Archivo |
| --- | --- |
| Transcripción | Parakeet (`*_palabras.json`), Whisper medium (`whisper/`), alineado forzado por palabra `alinear_palabras.py` → `*_alineado.json` |
| Montaje y voz | `montar_v001.py` → `edl.json`, `palabras_montaje.json`, clips y `voz_v001.wav` (cada corte en un pulso de la música: 0,6 s = 18 fotogramas) |
| Recorte del profesor | `02_recursos/siluetas/generar_siluetas.py`: p01 1000 · p03 todo borde · p04 1000 · p05 todo · p06 1000 · p07 1000 · p08 1000 · p10 1000 · p11 1000 · p13 1000 · p15 todo borde · p16 1000 · p17 1000 |
| Repaso del recorte | `repasar_p05.py`; `repasar_borde.py p03_T1 12` y `repasar_borde.py p15_T5 17` (contorno blanco sin parpadeos) |
| Cambios v003 | `montar_v003.py` (franja central y toma que señala), `siluetas/recortar_profesionales.py medicos` e `ingenieros`, `broll/fondos_v003.py`, `siluetas/recorte_fino.py p17b_C0644`, `p08b_T3` y `p03b_T1 borde` (p03b y p08b son copias de p03_T1 y p08_T3), `logos_piezas.py`, `cierre_fecha.py` (03 de enero); `dedo_p17b.json` = seguimiento de la punta del dedo |
| Cambios v004 | `montar_v004.py` (tomas en que lo dice y enlaces `pre_NN`), `broll/ambientes_v004.py`, `siluetas/recorte_fino.py p07b_T3` y `p10b_C0642`, `caras_enlace.py`, `cierre_capas.py`, `audio/sintetizar_sfx_v004.py` |
| Cambios v006 | `cierre_capas_v006.py` (cierre nuevo con el zorro), `siluetas/silueta_completa.py p06_T3 p06n_T3`, `p13_T4 p13n_T4` y `p16_T6 p16n_T6 84`, `siluetas/aura_v006.py p05_T2 49 23`, `p13n_T4 0 45`, `p17b_C0644 0 30` y `p08b_T3 22 41`, `audio/sintetizar_sfx_v006.py`, `audio/mezcla_v006_canciones.py retrograde` y `tiki-tiki` (la imagen se renderiza una vez, `v006.mp4`, y cada mezcla se une sin recomprimirla) |
| Composición v006 | `03_escenas/reel/construir_v006.py [versión]` (seria, blanco y negro y aura; `edl_v006.json`) |
| Composición v007 | `03_escenas/reel/construir_v007.py` (colores de la v005; blanco y negro solo con el aura de 0:30–0:31; `edl_v007.json`) y `audio/mezcla_v007_canciones.py retrograde` y `tiki-tiki` |
| Composición v008 | `siluetas/aura_v008.py` (aura en blanco y negro sobre la toma en color), `03_escenas/reel/construir_v008.py` (`edl_v008.json`) y `audio/mezcla_v008.py` (TIKI TIKI desde su mitad) |
| Composición v009 | `siluetas/aura_v009.py` (aura que sigue el cuerpo, sin pico) y `03_escenas/reel/construir_v009.py` (`edl_v009.json`); el sonido es el de la v008 (`mezcla_v009.wav` = copia de `mezcla_v008.wav`) |
| Composición v010 | `siluetas/aura_v010.py` (aura de humo real), `siluetas/silueta_limpia.py` (profesor sin contorno) y `03_escenas/reel/construir_v010.py` (`edl_v010.json`); el sonido es el de la v009 |
| Composición v005 | `03_escenas/reel/construir_v005.py` (v004: `construir_v004.py`; v005 = v004 con la animación de la mano 1 s más corta, `edl_v005.json`) + `base_ha.py` (estilo aprobado del vídeo 3) |
| Audio | `02_recursos/audio/sintetizar_sfx_v003.py` y `sintetizar_sfx_v004.py`, `mezcla_v005.py`; fuentes en `02_recursos/audio/FUENTES.md` |

Los clips de `assets/video/` y los WAV no están en git: se regeneran con los pasos de arriba (si faltan los 4K, usar `00_fuente/ligeras/` y `TOMAS-APOYO/pizarra/`).
