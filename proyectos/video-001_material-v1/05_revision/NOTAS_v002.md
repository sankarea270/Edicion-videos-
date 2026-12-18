# Vídeo 1 (material V1) — v002 y v003

## Cambios pedidos
- **Música de fondo del usuario**: `02_recursos/audio/musica_fondo_AUD-20261216-WA0014.mp3` (original en `brutos/video-001_material-v1/subidos-app/`).
  Bajo la voz (≈ −7 dB), se agacha más cuando habla y sube un poco en el cierre, con fundidos.
- **Efectos con volumen igualado**: cada efecto se normaliza a la misma sonoridad percibida (K-weighting BS.1770, máximo en ventanas de 100 ms)
  antes de mezclarse (`mezcla_v002.py`, `SFX_LUFS = -13.8`), y todas las familias tienen ganancia 0: ningún efecto suena más que otro.
- **Sonido tosco en 0:33–0:34** (entrada de «CRM»): se quitaron `glitchy_riser_2`, `wooshboom_5` y los swooshes de infografía;
  queda un solo golpe limpio `tittle_3`.
- **Cierre**: la imagen del usuario `cierre-habita-usuario.png` a pantalla completa (la misma del vídeo 3).
- **Tomas de apoyo**: Pixabay y Pexels bloquean descargas automáticas (Cloudflare 403), así que se usaron clips gratuitos de **Mixkit**
  (lista y licencia en `02_recursos/broll/FUENTES.md`). Ninguno se presenta como propiedad, cliente ni oficina de Habita.
  No había tomas de Cusco disponibles.

## Mezcla
Voz −17.4 LUFS · música −21.7 · bus de efectos −19.9 · total −14.8 LUFS, pico −1.9 dBFS. 91 efectos, sin repeticiones.

## v003
v002 mostraba «y un» como «yun» en 0:33 (espacio demasiado estrecho en los titulares grandes). v003 ensancha el espacio (`construir_v003.py`);
el resto es idéntico. Check: 0 errores. **Versión a revisar: v003.**

## v004
- «estos tres errores» (0:05–0:06): el 3 verde gigante iba detrás de la cabeza usando el recorte de la persona; el recorte fallaba en el
  micrófono y el pelo, y el verde se colaba sobre la cara. Ahora el 3 va delante, a la derecha del cuerpo, junto a «estos errores»,
  sin tocar la cara; se quitó también el resplandor verde detrás de la cabeza. (`construir_v004.py`)
- Efectos −2 dB y música −2 dB (`mezcla_v003.py`). Voz igual. Total −15.6 LUFS, pico −2.4 dBFS.
- Check: 0 errores. **Versión a revisar: v004.**

## v005 (18-12-2026)
Pedido del usuario sobre v004:
- 0:07: toma de una casa bonita (interior luminoso con terraza, Mixkit 4029) en la tarjeta de «fotos», desde «publicarla».
- 0:19: en lugar del reloj de arena, tomas de marketing con pizarra (Mixkit 9069 y 8932) con velo oscuro para leer el texto.
- 0:21: entrada nueva del logo Habita.pe: barrido de luz verde que lo revela, anillo que se expande y flotación; efectos nuevos.
- 0:24–0:28: sin la toma del celular; animación de métricas (vistas 12 480, guardados 1 260, mensajes 318) con cifras que giran
  como un odómetro y barras que crecen. **Cifras ilustrativas**: cambiarlas si el usuario da las reales.
- 0:29: el vídeo termina tras «potenciales compradores» con la tarjeta final (edl_v005.json; T4–T6 fuera). Duración 33,9 s.
- Música nueva: «Motivating Mornings» (Mixkit 33). Efectos +3,5 dB y colocados en el fotograma de cada animación (mezcla_v004).
- Check: 0 errores. Render 04_versiones/v005.mp4: −14,1 LUFS, pico −2,7 dBFS.
