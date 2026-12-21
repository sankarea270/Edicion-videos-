# Vídeo 2 · v016

Pedido del cliente sobre v015: «en el meme se da el audio completo pero el video no; corrige eso y dame en alta resolución».

- En v011–v015 la imagen del meme 1 se congelaba en 212,50 s porque a 212,617 s entra otra toma de la película.
  El audio («…me interesa») sigue hasta 212,99.
- v016: la imagen va a velocidad normal de 210,85 a 211,60. El último tramo de Derbez (211,60–212,61) va al 72,7 %
  y cubre todo el audio. Ya no hay imagen congelada ni se cuela la otra toma.
  Archivos: `montar_v016.py` → `m02_MEMEinteresa_v016.mp4` (CRF 12) y `edl_v016.json`.
- Audio igual que v015. Mezcla: `mezcla_v016.py`, idéntica a `mezcla_v015.wav`. Builder: `construir_v016.py`.
- Check: igual que v015 (solo el contraste pendiente de «a la UNSAAC»).
- Render en alta calidad: `--quality delivery --crf 12`, 1080×1920, ~22 Mbps, 27,57 s, −12,8 LUFS, pico −2,1 dBFS.
