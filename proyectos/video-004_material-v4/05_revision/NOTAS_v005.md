# Vídeo 4 · v005 (29-12-2026)
Pedido: «nos quedamos con la versión v003… en vez de imágenes se muestran iconos, cambiemos eso… segundo 36… segundo 40… solo cambia por reales… no quiero casas de lujo americanas».

Base: v003 (sin las tomas de apoyo de la v004). Cambios, y nada más:
- **0:02 «has visto en internet»:** seis tarjetas con fotos reales (calle de Cusco, lote de Ollantaytambo, edificio, casa blanca, dormitorio, casa de Ollantaytambo).
- **0:37 «opciones según tus preferencias»:** casa de Ollantaytambo, casa de San Sebastián (elegida) y terreno de Chinchero, las tres de habita.pe.
- **0:40 «cientos de anuncios»:** 13 fotos distintas repartidas para que no queden iguales juntas.
- **0:43 «lo que realmente necesitas»:** la misma casa de San Sebastián, así se entiende que es la opción elegida.
- Se quita la franja oscura de un fotograma de los 13,2 s (ya corregida en la v004).
Voz, música, efectos, textos y tiempos: idénticos a la v003. Fuentes: `02_recursos/imagenes/tarjetas_v005/FUENTES.md`.

## Render y control
`04_versiones/v005.mp4`: 1080×1920, 30 fps, 1612 fotogramas, 53,7 s, 154 MB (crf 12). Audio idéntico al de la v003 (−13,8 LUFS, pico −1,7 dBFS). Enviada el 29-12-2026.
Check: 0 errores. Sin fotogramas negros. La imagen solo cambia frente a la v003 en 1,6–3,8 s, 13,0–13,3 s, 37,0–39,3 s, 40,0–42,2 s y 42,4–44,0 s.
Un primer render se descartó: en 3,07 s un solo cuadro salió con la mitad inferior del fondo sin pintar (fallo al azar de Chrome; al repetir el render, el resto de cuadros salió igual). Para detectarlo: `python3 05_revision/cuadros_sueltos.py video.mp4 hoja.jpg`; pasarlo a cada render antes de enviarlo.
Captura: `render_v005.jpg`.
