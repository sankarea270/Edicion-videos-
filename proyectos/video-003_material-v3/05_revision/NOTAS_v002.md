# Vídeo 3 · v002

Generador: `03_escenas/reel/construir_v002.py` (la v001 se reproduce con `construir.py`). Mezcla: `02_recursos/audio/mezcla_v002.py`.
Render: `04_versiones/v002.mp4` (1080×1920, 30 fps, 33,1 s; −12,8 LUFS, pico −1,0 dBFS).

## Cambios pedidos por el usuario
| Momento | Pedido | Hecho |
| --- | --- | --- |
| 0:04 | Toma de casa con dron | Dron sobre casas (Mixkit) en tarjeta flotante con fondo desenfocado |
| 0:12 | Logo colapsado | El logo se salía de la tarjeta (imagen 900×440 en caja de 150 px). Ahora va recortado y en tarjeta a su proporción |
| 0:18 | Persona llamando o hablando con otra | Hombre al teléfono (Mixkit) con el paso 2 del plan |
| 0:21 | Apretón de manos / cerrar trato | Entrega de llaves y apretón de manos (Mixkit) |
| 0:24 | Sonido de dinero | Monedas + bolsa de dinero en «comisión» y monedas en «económica» |
| 0:29 | Foto al final | Cierre como la referencia 6: fondo desenfocado, logo, foto de la presentadora, «plan de referidos», habita.pe |
| — | Efectos más exactos y más fuertes | 44 efectos de Mixkit, alineados por su pico con la palabra o el corte |
| — | Música | «Better Times are Coming» (Mixkit), −6 dB automáticos bajo la voz, sube en el cierre |
| — | Estilo | Referencia 6: halos de luz, iconos de línea (casa, teléfono, moneda), burbuja de mensaje, zoom con desenfoque y destello en cada corte |
| — | Tipografía | Referencia 1 (Poppins minúsculas, pesos mezclados, palabras apiladas) con el verde Habita como acento |
| — | No tocar los colores | T2–T6 usan las tomas con color del usuario sin ningún filtro. T1 no se subió con color: usa la copia sin etalonar |

## Revisión
- `hyperframes check`: 0 errores. Avisos aceptados: subtítulos breves ligados a la voz (line_unread), contraste de
  «¿sabías que puedes» sobre el cielo claro de T1 (lleva sombra) y el texto del cierre cerca del borde inferior.
- «comisión» va detrás de la presentadora (efecto de recorte); su cabeza tapa 2–3 letras en parte del tramo.
- Pendiente: versión con color de T1 si el usuario la tiene.

## v003 / v004
- v003: cierre con la tarjeta final del cliente (`cierre-habita-usuario.png`), efectos Mixkit más fuertes (bus comprimido +9 dB).
- v004: misma imagen que v003; solo cambia el audio. Efectos de la carpeta Drive «SFX 1» del usuario, 40 sonidos distintos
  (antes un mismo whoosh/impacto se repetía 7 veces). Monedas de Mixkit (no hay en «SFX 1»). −10.7 LUFS, pico −1 dBFS.
  `04_versiones/v004.mp4` = vídeo de v003 + `mezcla_v004.wav` (remux sin recodificar la imagen).
- v005: misma imagen que v003/v004. Audio `mezcla_v006.wav` (script `02_recursos/audio/mezcla_v006.py`; la mezcla_v005 quedó
  como paso intermedio sin render): música de fondo del usuario (AUD-20261215-WA0031, −5.8 dB para igualar nivel),
  Riser_1 del usuario de entrada (pico en 0:00.9), clics de ratón y BANT 4 en tarjetas (0:05.3, 0:05.8, 0:14.7, 0:17.2, 0:27.9),
  obturadores en los destellos (0:08.1, 0:22.6), máquina de escribir bajo «¡Escríbenos aquí!» (0:28.1).
  Limitador final con sobremuestreo (pico real −1 dBTP). −10.9 LUFS.
- v006: misma imagen. Audio `mezcla_v007.wav`: efectos −4 dB (bus +5 dB) y música −3 dB (−17 dB bajo la voz, −10 dB en el cierre)
  para que la voz mande; se quitan efectos que coincidían en el mismo instante (burbuja 0:14.8, clic 0:17.2, bolsa de dinero 0:22.9);
  el clic de ratón 3 pasa a 0:14.8. −11.7 LUFS, −1 dBTP.
- v007: misma imagen. Audio `mezcla_v008.wav`. Niveles (LUFS integrados por pista): voz −14.6, efectos −16.8, música −21.8
  (música del usuario más presente: −7 dB bajo la voz con atenuación de −4 dB, −3 dB en el cierre; efectos −5 dB respecto a v006).
  Sincronía: cada efecto alineado por su pico con el fotograma en que arranca su animación (tiempos sacados de construir_v007.py):
  obturadores ahora en los acercamientos con destello (0:09.3 y 0:22.0); «terreno» (0:08.1) lleva un pop y «una» (0:22.6) un clic;
  se quita el efecto de 0:30.0 (no había movimiento).
- v008: igual que v007 con los efectos al 75 % (−2.5 dB, «de 60 a 45»). Audio `mezcla_v009.wav`.
- v009: igual que v008 con los efectos a «40 de 60» (−3.5 dB respecto a v007). Audio `mezcla_v010.wav`.
- **v009 aprobada por el usuario y copiada a `entregas/video-03_habita-plan-referidos_v009.mp4`.**
- v010: 0:03.8 el boom «WooshAndBoom 2» (cola larga que chocaba con el whoosh del corte de 0:04.6) se cambia por un pop limpio «GarnaVutka Bright Pops 05» (Drive SFX 1). Audio `mezcla_v011.wav`.
- v011: el usuario marcó con un clip (0:02.6–0:03.6) el sonido de entrada de la toma del dron (0:03.4, «Infographic Swooshes»); se cambia por «Swoosh Transition 1», un barrido suave. Audio `mezcla_v012.wav`.
- v012: voz +15 % (ganancia 1,15 ≈ +1,2 dB); música y efectos sin cambios. Audio `mezcla_v013.wav` (−12,5 LUFS, pico −2,3 dBFS), imagen de v003. Generador `construir_v012.py`.
