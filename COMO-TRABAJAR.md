# Cómo trabajar en este repositorio

Sistema de edición de vídeo con **Claude Code + HyperFrames**. Los vídeos se editan como código (HTML + animaciones) y se renderizan a MP4.
Las reglas permanentes del sistema están en [CLAUDE.md](CLAUDE.md). Léelas antes de editar.

## Qué hay aquí

| Carpeta | Contenido | ¿En GitHub? |
| --- | --- | --- |
| `proyectos/`, `entregas/`, `MARCA-HABITA/` | Vídeos de **Habita** | Sí |
| `PRESTACLICK/` | Vídeos de **Prestaclick**, con su `CLAUDE.md`, marca, proyectos y entregas | Sí |
| `HIGH-ACADEMY/` | Vídeos de **High Academy**, igual | Sí |
| `ATUQCODE/` | Vídeos de **AtuqCode**, igual | Sí |
| `herramientas/` | Programas de revisión comunes a todos los vídeos ([LEEME](herramientas/LEEME.md)) | Sí |
| `REFERENCIAS/` | Referencias de estilo | Sí |
| `brutos/`, `MATERIAL-GRABADO/`, `TOMAS-DE-APOYO/` | Material original en 4K | **No** |
| `04_versiones/` | Renders v001, v002… | **No**: descárgalos del chat o vuelve a renderizar |

Dentro de cada proyecto (`video-NNN_<nombre>/`): `01_transcripcion/`, `02_recursos/`, `03_escenas/`, `04_versiones/`, `05_revision/` y `NOTAS.md`.
El estado detallado de cada vídeo y las decisiones tomadas están en [HANDOFF.md](HANDOFF.md).

## Flujo de trabajo de cada vídeo

1. **Recibir las tomas.** Van a `brutos/video-NNN…/` y no se tocan más. Las marcadas «off» son solo voz. Se trabaja sobre copias.
2. **Transcribir** palabra por palabra, con dos motores (Parakeet y Whisper) cuando haya dudas. El texto en pantalla dice lo mismo que la voz.
3. **Montar** los cortes en `edl.json`, al pulso de la música, con una transición distinta entre tomas y encuadres que siguen la cara.
4. **Voz primero.** Limpiarla e igualar el volumen de todas las tomas; las voces en off deben sonar unidas a las demás.
5. **Diseñar** con la marca del cliente: textos con la voz, gráficos relacionados con lo que se dice, nada básico ni robótico. Nunca tapar ojos ni boca.
6. **Música y efectos** por debajo de la voz. Fuentes: la música que mande el usuario o Mixkit (licencia libre). Se anota de dónde sale cada recurso.
7. **Comprobar:** `npx hyperframes check` sin errores y capturas de cada escena y de cada transición, fotograma a fotograma.
8. **Renderizar** en máxima calidad: `render --quality delivery --crf 12 -o ../../04_versiones/vNNN.mp4`.
9. **Revisar el vídeo final** (no solo las capturas): `cuadros_sueltos.py`, `saltos.py`, negros, volumen, número de fotogramas, hoja de contactos y transcripción de la mezcla. Si algo falla, se corrige antes de enviarlo.
10. **Enviar solo la versión en máxima resolución**, nunca una ligera.
11. **Guardar:** `NOTAS.md`, `05_revision/NOTAS_vNNN.md`, `HANDOFF.md`, commit y push.
12. **Correcciones:** se cambia solo lo que pide el usuario y se genera una versión nueva. Al aprobarse, se copia a `entregas/`.

## Vídeos y última versión (30-12-2026)

| Cliente | N.º | Vídeo | Última | Duración | Estado |
| --- | --- | --- | --- | --- | --- |
| Prestaclick | 1 | ¿Tienes un negocio y te falta capital? | v008 | 32 s | En revisión |
| Prestaclick | 2 | ¿Necesitas dinero rápido? | v003 | 26 s | En revisión (v002 aprobada) |
| Prestaclick | 3 | Se acerca la fecha de tu pago | v002 | 32 s | En revisión |
| Prestaclick | 4 | ¿Tienes una cuota por pagar? | v003 | 27 s | En revisión |
| Prestaclick | 5 | ¿Necesitas un poco de dinero extra? | v005 | 27 s | En revisión (v001 aprobada) |
| Prestaclick | 6 | Préstamo rápido y con tranquilidad | v003 | 28 s | En revisión |
| Habita | 1 | Tomas a color (`video-005_video01-tomas-color`) | v004 | 60 s | En revisión (v003 aprobada) |
| Habita | 2 | Material V2 (`video-002_material-v2`) | v007 | 46 s | En revisión (v005 aprobada) |
| Habita | 3 | Plan de referidos (`video-003_material-v3`) | v013 | 35 s | En revisión (v011 aprobada) |
| Habita | 4 | Encuentra tu propiedad (`video-004_material-v4`) | v005 | 54 s | En revisión (v002 aprobada) |
| Habita | 5 | Una nueva forma de vender (`video-005_material-v5`) | v001 | 38 s | En revisión |
| Habita | 6 | La nueva forma de comprar y vender (`video-006_material-v6`) | v001 | 45 s | En revisión |
| High Academy | 1 | Primer vídeo | v005 | 31 s | Aprobado |
| High Academy | 2 | Profe Miguel Monroy, historia | v016 | 28 s | En revisión |
| High Academy | 3 | Profe Miguel Ugarte, el zorro de física | v005 | 35 s | En revisión |
| High Academy | 4 | Cómo llegar a High Academy | v002 | 39 s | En revisión |
| High Academy | 5 | Trayectoria comprobada | v010 | 39 s | En revisión |
| High Academy | 6 | Tres modalidades: Ordinario, Primera Opción y Reforzamiento Escolar | v002 | 44 s | En revisión |
| AtuqCode | 1 | Promo de servicios, versión navideña | v002 | 37 s | En revisión |
| AtuqCode | 2 | Promo de lanzamiento, según la referencia | v001 | 44,5 s | En revisión |

De Habita hay además tres proyectos anteriores: `video-002_reel-habita` (v008 aprobada), `video-001_montaje-final` (v010) y `video-001_material-v1` (v005).

## Opción 1 · Desde el móvil (Claude Code en la app de Claude)

1. Abre la app de Claude → pestaña **Code**.
2. Conecta tu cuenta de GitHub **sankarea270** (solo la primera vez) y elige el repositorio `Edicion-videos-`.
3. Pide los cambios en español, por ejemplo:
   - «En la escena 4, cambia el texto "por ti." por "para ti."»
   - «Haz más lenta la entrada del logo en la escena 2»
   - «Revisa con `npx hyperframes check` y haz snapshot del segundo 22»
4. Claude edita las composiciones, ejecuta `npx hyperframes check` y hace commit y push a una rama. Revisa el cambio y únelo (*merge*) desde GitHub.
5. El render también se hace en la nube (entre 5 y 10 minutos por vídeo) y Claude manda el MP4 por el chat.

> Desde el móvil se pueden ver los MP4 de `entregas/` abriéndolos en GitHub.

## Opción 2 · Desde un ordenador

Requisitos: Git, Node.js 22 o superior y FFmpeg.

```bash
git clone https://github.com/sankarea270/Edicion-videos-.git
cd Edicion-videos-/proyectos/<proyecto>/03_escenas/reel
npx hyperframes preview          # vista previa editable en el navegador
npx hyperframes check            # validación (obligatoria antes de renderizar)
npx hyperframes snapshot --at 8,22,38   # fotogramas para revisar
npx hyperframes render --quality delivery --crf 12 -o ../../04_versiones/vNNN.mp4
```

Cuando el vídeo esté aprobado, cópialo a `entregas/` y sube el cambio:

```bash
git pull
git add -A
git commit -m "<Cliente> vídeo N vNNN: <qué cambió>"
git push
```

## Trabajar con otras cuentas

1. Desde la cuenta **sankarea270**, en GitHub: repositorio → **Settings → Collaborators → Add people**, e invita a cada cuenta.
2. La otra persona acepta la invitación (le llega por correo o en github.com/notifications) y ya puede clonar, o conectarlo en Claude Code.
3. Para no pisarse el trabajo:
   - Ejecuta siempre `git pull` antes de empezar.
   - Cada persona trabaja en una rama (`git checkout -b cambio-escena-4`) y abre un *pull request*.
   - No editéis la misma escena (`compositions/sX-...html`) a la vez.

## Reglas que no se rompen

- Los brutos nunca se modifican. Si se necesita una toma nueva, se recorta a `assets/` con FFmpeg desde una copia.
- Cada render es una versión nueva (`v001`, `v002`…): nunca se sobrescribe una anterior.
- `npx hyperframes check` antes de cada render.
- Nada de cifras, logos ni datos inventados (ver CLAUDE.md, regla 9).
- No se sube a GitHub ningún secreto (contraseñas, tokens, `.env`).

## Si falta material pesado

Las grabaciones originales en 4K solo están en el PC de edición. Si otra persona necesita recortar una toma nueva, compártelas aparte (Drive, disco) y que las ponga en `brutos/` en su copia: esa carpeta está ignorada por Git a propósito.
