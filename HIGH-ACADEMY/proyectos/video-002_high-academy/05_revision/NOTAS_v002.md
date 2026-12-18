# Notas de revisión · v002 (High Academy, vídeo 2)

Pedido: «más dinámico la tipografía, el estilo y las animaciones de entrada de cada texto; cambia los sonidos acorde con la música y los sonidos de las tomas».

Tipografía y animación (construir_v002.py):
- Subtítulos palabra a palabra sincronizados con la voz; cada frase entra con un estilo distinto: pop, caída con rebote, barrido inclinado,
  estiramiento elástico, giro, desenfoque. La palabra clave va en caja amarilla de marca (texto negro) que late al aparecer.
- Titulares detrás de la cabeza con animación propia: CAPO cae de golpe y tiembla; DE ← → CAPOS entran desde los lados;
  AMAUTA sube tras una máscara mientras sus letras se juntan; EXCLUSIVOS voltea las letras desde el centro.
- Reencuadres digitales (acercamientos de golpe a la cara) en ven/únete, exclusiva, ¡Ven!, ingreso, sí exclusivos.
- El logo gira y suelta 8 chispas con los colores de la estrella. Meme 1 entra con barrido lateral; meme 2 con golpe de zoom.
Sonido (mezcla_v002.py + ritmo.py):
- Pulso de la música medido con librosa: ~117 BPM. La música arranca en 1,025 s del tema para que los cortes caigan en golpe.
- Los momentos fuertes (titulares, acercamientos, iconos, escudo, logo) y sus efectos caen en el pulso (medio golpe más cercano, ≤0,13 s).
  Transiciones y palabras de la voz no se mueven (barridos que terminan justo en el corte).
- Efectos nuevos, percusivos (tambor de mano, tambor tribal, tambores rituales en AMAUTA, ba-dum-tss en «sí exclusivos»),
  afinados a sol mixolidio, la tonalidad del tema (±1,5 semitonos como máximo; detalle en efectos_v002.json).
- Audio de los memes igual que v001, igualado a la voz; música más baja debajo de ellos.

Control: check sin errores (se cambió letterSpacing por desplazamiento de letras); snapshots revisados (17 momentos).
Render: 04_versiones/v002.mp4 · 1080×1920 · 29.03 s · −12.5 LUFS · pico −2.4 dBFS.
