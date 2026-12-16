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
