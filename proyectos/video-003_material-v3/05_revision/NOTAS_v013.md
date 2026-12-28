# Vídeo 3 · v013 (28-12-2026)

Parte de la **v012** (`VIDEO_03_FINAL.mp4`, enviado por el usuario). Pidió «solo cambiar lo siguiente».

| Pedido | Cómo quedó |
|---|---|
| Imagen de cierre con los 2 números | `MARCA-HABITA/cierre/cierre-habita.png` (928 240 004 / 917 442 678), misma entrada que antes |
| 2 s más de cierre | 29,1–34,6 s (antes hasta 32,6 s); la música sigue y se apaga al final |
| Iconos no básicos, pero tampoco muy robóticos | Los tres iconos de línea pasan a piezas 3D propias. **Casa** (0:07.7): brota del césped, el tejado cae en su sitio y la cerca rodea el terreno al decir «terreno». **Celular** (0:14.7): entra girando y suena dos veces, con «propietario» en pantalla. **Monedas** (0:22.8): suben girando, pierden fuerza y se balancean, con «S/». En la tarjeta, el punto verde pasa a ser el isotipo de Habita y los números ganan volumen |

Todo lo demás, igual que la v012: tomas, textos, tiempos, voz, música y efectos de sonido (el audio es idéntico hasta 31,4 s, donde antes empezaba a apagarse la música).

Generadores: `03_escenas/reel/construir_v013.py`, `02_recursos/audio/mezcla_v014.py`, `02_recursos/3d/` (ver `FUENTE.md`).

## Render y control
`04_versiones/v013.mp4`: 1080×1920, 30 fps, 1038 fotogramas, 34,6 s, 115 MB (crf 12), −12,6 LUFS, pico −2,2 dBFS. Enviada el 28-12-2026.
Frente a la v012, la imagen solo cambia en 7,7–9,0 s (casa), 14,7–19,4 s (celular y tarjeta), 22,9–24,3 s (monedas) y desde 29,1 s (cierre); el resto son los mismos fotogramas y el mismo color.
Check: 0 errores en los momentos cambiados. En el muestreo por defecto salen 2 avisos de contraste a 1,92 s («¿sabías que puedes» 2,66:1 y «simplemente» 2,44:1): son textos de la v012 que no se pidió tocar. Captura: `render_v013.jpg`.
