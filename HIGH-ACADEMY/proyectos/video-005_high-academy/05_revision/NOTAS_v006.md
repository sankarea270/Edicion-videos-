# Vídeo 5 · v006 (27-12-2026)

Pedido del cliente: «cambia el cierre con la nueva imagen»; «el enfoque está bien de elementos, efectos y así, solo llevarlo un poco más a que sea más serio (no aburrido), con efectos en
blanco y negro… darle más aura; por ejemplo quitar el efecto de colores del segundo 0:31»; «cambiar la música por estas, sacar con estas versiones» (dos enlaces de YouTube).

**Imagen** (`construir_v006.py`, `edl_v006.json`; mismo montaje, textos y sincronía que la v005)
- Paleta: negro, blanco y el amarillo de la marca. Fuera los fondos verde, azul, morado y rojo, el confeti y las cintas. Los colores del logo solo salen en el logo.
- Cuando habla: color sobrio. En los golpes de voz (mejor, ojo, método, trayectoria, especialista, el calendario, High Academy, la mano) la imagen pasa a blanco y negro y la sala se apaga.
- Aura: vapor de luz que nace del contorno del profesor y sube (`02_recursos/siluetas/aura_v006.py`), en «MEJOR», «comprobada», «ESPECIALISTA» y la mano.
- Médicos e ingenieros en blanco y negro con él en color; trayectoria con gradas de grafito a plata y la curva dorada; calendario negro con el 3 en amarillo.
- 0:30–0:31: sin cintas ni piezas de colores; el aura crece y se convierte en el papel blanco del cierre.
- Recortes de cuerpo entero para el fondo negro: `siluetas/silueta_completa.py` (p06n, p13n y p16n; el último, desde el fotograma 84).
- Cierre: `MARCA/cierre/cierre-high-academy_exclusivo-fisica_original.webp` en capas (`02_recursos/cierre_capas_v006.py`): el logo se posa, el zorro entra por la derecha, lo señala y
  parpadea, y los textos entran uno a uno. Textos sin cambios.

**Sonido** (`sintetizar_sfx_v006.py`): golpe grave de cine y soplo del aura en lugar de marimbas y brillos.

**Música** (`mezcla_v006_canciones.py <retrograde|tiki-tiki>`): dos versiones con la misma imagen, una por canción. El cliente bajó los archivos y los subió (YouTube pide iniciar sesión desde este
entorno). Tocadas desde su principio, en las dos el golpe fuerte de la canción cae solo en «¡OJO!» (9,6 s), y hay primer tiempo en «especialista», el calendario, «High Academy» y el logo.
- `v006_retrograde.mp4`: «RETROGRADE», AURA PHONK (youtube zbfm5vBl4CE). De 104 a 100 pulsos/min, un poco más lenta y grave; los efectos propios bajan al tono de la canción.
- `v006_tiki-tiki.mp4`: «TIKI TIKI (Slowed)» (canal HyperTunes, youtube aSGeQA5eRqw). De 138 a 150 pulsos/min sin cambiar el tono.
- Voz unos 12 dB por encima y con hueco en la zona de la palabra; cada canción termina con su propia nota grave.
- `v006.mp4` es solo la imagen con la música de la v005: de ahí sale la imagen de las dos (no se entrega).
- Son canciones comerciales: Instagram, TikTok o Facebook pueden silenciar el vídeo en cuentas de empresa o en anuncios (avisado al cliente).

Renders enviados el 27-12-2026, solo en máxima calidad: `v006_retrograde.mp4` (139 MB, −13,8 LUFS, pico −1,7 dBFS) y `v006_tiki-tiki.mp4` (139 MB, −13,7 LUFS, pico −1,7 dBFS); 1080×1920, 30 fps,
38,8 s, 1164 fotogramas. `hyperframes check` sin errores, sin fotogramas negros, sin saltos de luz y con la voz completa en las dos (Whisper). Primer render descartado: al pasar a blanco y negro la imagen
se oscurecía un instante (8,8 y 9,8 s). Pendiente: que el cliente elija versión para copiarla a `HIGH-ACADEMY/entregas/`.
