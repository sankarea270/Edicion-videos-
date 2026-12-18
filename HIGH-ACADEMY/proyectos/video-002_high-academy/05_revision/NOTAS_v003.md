# Notas de revisión · v003 (High Academy, vídeo 2)

Pedidos del cliente:
1. «Mantén el estilo del primer vídeo» → aclarado: el vídeo 1 de HIGH ACADEMY (no Prestaclick). Se vuelve al estilo de v001
   (Poppins, subtítulos blancos por frase a la altura del ombligo, palabras detrás de la cabeza con letras que caen, golpes de zoom),
   con los memes, la música y los efectos del vídeo 2.
2. «En el vídeo 1 los títulos salen enteros sin bordes; el del vídeo 2 tiene bordes» → se quitan el borde blanco de los titulares
   y el contorno oscuro de los subtítulos. El CSS base es ahora idéntico al de construir_v005.py del vídeo 1 (comprobado con diff).

Sonido: efectos de v002 (al pulso de la música ~117 BPM y afinados a sol), sin los 3 que acompañaban animaciones del estilo v002.
Los momentos fuertes de la imagen se movieron a esos golpes (CAPO 1.227, DE CAPOS 1.483, golpes de zoom, estrella, check, escudo, EXCLUSIVOS).

Control: check sin errores. Nota: sin contorno, el control de contraste marcaba «a la UNSAAC» sobre el polo blanco al entrar;
se legibiliza con la misma sombra que el vídeo 1 (revisado en snapshot) y su entrada se movió a 6.24 s (empieza «a» 6.23).
Render: 04_versiones/v003.mp4 · 1080×1920 · 29.03 s · −12.5 LUFS · pico −2.3 dBFS.
