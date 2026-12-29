# Vídeo 4 · v004 (29-12-2026)

Igual que la **v003**, con tres tomas de apoyo reales. Pidió: «si necesitas tomas de apoyo descarga y complementa según el caso».

| Momento | Toma |
|---|---|
| 0:01.4–0:02.8 «has visto en internet» | Una mano desliza fotos de casas en una tableta; las tarjetas salen de ahí y siguen alrededor del presentador |
| 0:39.2–0:40.4 «deja de buscar entre» | Un hombre cansado frente a la computadora; corte al presentador rodeado de anuncios |
| 0:46.0–0:47.7 «tu próxima propiedad» | Una niña entra sonriendo a su casa; la puerta enlaza con la puerta del isotipo |

Licencias y descartes: `02_recursos/broll/FUENTES.md`. También se quita la franja oscura de un fotograma al abrirse la puerta en 13,2 s.
Voz, música, efectos, textos y tiempos: los de la v003. Generador: `03_escenas/reel/construir_v004.py`.

## Render y control
`04_versiones/v004.mp4`: 1080×1920, 30 fps, 1612 fotogramas, 53,7 s, 147 MB (crf 12), −13,8 LUFS, pico −1,7 dBFS. Enviada el 29-12-2026.
Check: 0 errores, contraste 13/13. Sin fotogramas negros. El audio es idéntico al de la v003 y la imagen solo cambia en 1,4–3,0 s, 13,0–13,3 s, 39,2–42,1 s y 46,0–47,8 s.
Un primer render se descartó: la tableta entraba con zoom y desenfoque a la vez y Chrome dejaba sin pintar la parte baja durante 2–3 fotogramas (1,40–1,47 s). Regla: en una toma a pantalla completa dentro de otra capa escalada, animar solo la escala del `<video>`, sin `filter`.
Captura: `render_v004.jpg`.
