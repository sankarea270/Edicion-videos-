# Vídeo 5 · v010 (27-12-2026)

Pregunta del cliente sobre la v009: «cómo podrías darme más profesionalismo, seriedad y también mejorar ese aura, tal vez otro tipo de forma, pero no tosca».
Se le enseñaron muestras en imagen (`muestras_v010/`) y respondió: «aura la 1 y 2 y aplica tu propuesta».

- **Aura (0:29,6–0:31)**, `aura_v010.py`: las dos elegidas en una sola. Humo negro transparente (la 2) con hilos de seda blanca por dentro (la 1), sobre una sombra suave. Humo real filmado (Mixkit 50951, licencia libre),
  a 0,8 de su velocidad; rodea todo el cuerpo, sin pico, siempre detrás de él. En blanco y negro; la toma sigue en color.
- **Más serio**, `construir_v010.py`: títulos planos en azul marino, blanco y dorado (antes, un color y un canto 3D por título); «principiantes» casi recto; fondos de médicos, ingenieros, «mejor» y calendario más profundos;
  subtítulo con la misma letra en etiqueta azul marino, una por línea, que nace con la primera palabra y crece con cada una (anchos medidos con `medir_etiquetas.cjs` → `etiquetas_v010.json`; antes, mancha gris).
- **Profesor sin contorno de pegatina** en «médicos e ingenieros» y en el calendario: siluetas nuevas (`silueta_limpia.py`; antes, `generar_siluetas.py <clip> todo` con la máscara de cada fotograma sola, guardada como `<clip>_cruda.webm`).
- **Sin filtro de color** sobre el vídeo (lección de la v006). Música, efectos, tiempos, gráfico de «trayectoria» y cierre del zorro: idénticos a la v009 (`mezcla_v010.wav` es copia de `mezcla_v009.wav`).
- Descartado al probar: seda dibujada (globo gris), halo grueso (pegatina), ondas de líneas (mecánico), franja de lado a lado bajo el subtítulo (raya gris en la pared).

**Comprobado:** `check` sin errores; 1080×1920, 38,8 s, 1164 fotogramas, 167 MB; −13,8 LUFS, pico −1,6 dBFS; sonido idéntico al de la v009; cierre (desde 0:31,5) idéntico al de la v009; sin saltos de brillo. Enviado al cliente el 27-12-2026, a la espera de su visto bueno.
