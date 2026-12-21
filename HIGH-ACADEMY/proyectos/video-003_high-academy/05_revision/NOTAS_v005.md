# Vídeo 3 · v005

## Pedido del cliente (sobre la v004)

«Perfecto, solo esto»:

1. Después de «y un ambiente motivador» (seg 0:20), agregar el meme de Luisito: «ahora sí viene lo chido».
2. Bajar el volumen de la música de fondo.

## Cambios

**1. Meme**
- El meme de Pinterest no tenía vídeo con voz, así que el usuario envió el archivo (TikTok).
- Ver `02_recursos/memes/FUENTES.md`.
- **Montaje** (`montar_v005.py`, `edl_v005.json`, `palabras_montaje_v005.json`):
  - entra como segmento 8 en 20,64 s y dura 1,55 s;
  - «No lo olvides…» y el cierre se desplazan 1,55 s;
  - la voz del profe se desplaza igual (`voz_v005.wav`).
- **Formato:** el del meme de Patacláun.
  - Va a lo ancho, 1080×810, sobre su copia desenfocada.
  - Entra con destello y golpe de zoom (efecto «muelle») y sale con un destello blanco hacia «¡No lo olvides!» (barrido).
  - Solo suena su voz; la música baja 10 dB bajo el meme, como en el otro.

**2. Música:** −9,5 → −12 dB respecto de la voz, es decir, 2,5 dB más baja (`mezcla_v005.py`). La voz no cambia.

Todo lo demás es igual que la v004, que el cliente aprobó («perfecto»).

## Control de calidad

- **`check`:** 0 errores.
- **Snapshots:** «motivador», el meme (entrada, mitad y final), «¡No lo olvides!», «más exclusiva del Cusco» y el cierre.
- **Render:** `--quality delivery --crf 12` → `04_versiones/v005.mp4`.
  - 1080×1920, 35,03 s, ~21,4 Mbps.
  - −12,8 LUFS, pico −3,7 dBFS.
