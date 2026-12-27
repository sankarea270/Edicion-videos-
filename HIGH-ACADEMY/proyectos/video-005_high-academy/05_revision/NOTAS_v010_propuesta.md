# Vídeo 5 · propuesta v010 (27-12-2026), sin aprobar

Pregunta del cliente sobre la v009: «cómo podrías darme más profesionalismo, seriedad y también mejorar ese aura, tal vez otro tipo de forma, pero no tosca».
Se le enseñan **muestras en imagen** antes de tocar el vídeo (en la v006 no gustó que cambiara todo sin pedirlo). La v009 sigue siendo la versión entregada.

- **Más serio** (`muestras_v010/antes_despues.jpg`, montaje de prueba `construir_v010.py`): títulos planos en azul marino, blanco y dorado, sin el canto 3D ni un color por título; el profesor sin contorno de pegatina;
  fondos de médicos, ingenieros, calendario y «mejor» más profundos; subtítulo en etiqueta azul marino en vez de la mancha gris. Sin filtro de color sobre la imagen.
- **Aura** (`muestras_v010/auras.jpg`, `02_recursos/siluetas/muestras_aura_v010.py`): 1 seda blanca (recomendada), 2 humo negro transparente, 3 luz limpia sin humo. Las dos primeras con humo real filmado (Mixkit 50951, licencia libre).
- Descartado al probar: seda dibujada (globo gris), halo grueso (pegatina), ondas de líneas (mecánico).

Si lo aprueba, falta: pasar el aura elegida a vídeo (con el cambio de plano de 29,6 a 30,0 s), animar la entrada de la etiqueta del subtítulo, revisar todas las escenas, `check`, render y enviar la v010.

Siluetas de la prueba: `generar_siluetas.py <clip> todo` guardada como `<clip>_suave.webm` y después `silueta_limpia.py <clip>` (`p03b_T1`, `p15_T5`). Pendiente en la definitiva: un hueco pequeño en la manga izquierda del calendario (seg. 24–25).
El montaje activo de `03_escenas/reel` sigue siendo el de la v009; para la prueba: `python3 construir_v010.py`.
