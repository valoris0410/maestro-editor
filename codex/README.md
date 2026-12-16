# Agente de video para Codex (ChatGPT)

Un agente que **genera y edita videos verticales para redes** (reels, TikTok, anuncios) desde **Codex**, el agente de programación de ChatGPT. Escribe el guion con técnicas de storytelling, genera la voz, anima las escenas, pone subtítulos y efectos de sonido, y entrega el MP4 listo para publicar.

Método probado en reels reales.

▶ **Mirá qué puede hacer:** [`video-de-muestra.mp4`](video-de-muestra.mp4). Lo hizo gratis: imágenes de Gemini + animación por código + voz + subtítulos + sonido.

---

## Qué sabe hacer
- **Contar una historia** que engancha a partir de cualquier cosa: una anécdota, un caso, un dato (12 estructuras para redes).
- **Videos con un personaje 3D animado** que vive el antes y el después, sin grabar nada.
- **Editar videos grabados**: cortar silencios, limpiar la voz, subtítulos con estilo, gráficos, b-rolls y sonido.
- **Aprender estilos nuevos**: le pasás un video de referencia, lo analiza y lo convierte en una plantilla para repetirlo.

---

## Qué necesitás
- Una PC con **Windows 10 u 11** (8 GB de RAM alcanzan) y unos **5 GB libres**.
- Internet.
- Una cuenta de **ChatGPT con Codex** (Codex viene incluido en los planes pagos de ChatGPT; revisá tu plan en chatgpt.com/codex).
- Una cuenta de **Google** (para Gemini, AI Studio y Flow, que se usan gratis).

---

## Instalación (una sola vez, 15–30 minutos)

### 1. Descargar el repositorio
- Entrá a **https://github.com/valoris0410/maestro-editor**
- Tocá el botón verde **Code → Download ZIP**.
- Descomprimí el ZIP en una carpeta fija, por ejemplo `Documentos\Maestro-Editor`. (No lo dejes en Descargas: si se mueve, hay que reinstalar.)

### 2. Correr el instalador
1. Abrí la carpeta `Maestro-Editor\codex`.
2. Hacé clic en la barra de direcciones del Explorador, escribí `powershell` y apretá Enter (se abre PowerShell en esa carpeta).
3. Pegá esto y apretá Enter:
   ```
   powershell -ExecutionPolicy Bypass -File instalar.ps1
   ```
4. Esperá a que diga **TODO LISTO**. Instala Node.js, ffmpeg, Python, Google Chrome (si faltan), los scripts y Whisper (baja un modelo de ~1,6 GB).

Si algo falla, el instalador te dice qué; se puede correr de nuevo y saltea lo que ya está.

### 3. Instalar y abrir Codex
1. Bajá la **app de Codex** desde chatgpt.com/codex (o, si preferís la terminal: `npm install -g @openai/codex` y después `codex`).
2. Iniciá sesión con tu cuenta de ChatGPT.
3. **Abrí la carpeta `Maestro-Editor\codex`** como proyecto. Codex lee solo el archivo `AGENTS.md` y las skills de `.agents\skills\`.
4. Dale permiso para **ejecutar comandos y escribir archivos** en esa carpeta (modo de acceso completo o "auto"), porque tiene que correr los programas que arman el video.

### 4. Probar que funciona
Escribile a Codex:
> Hacé una prueba del estilo personaje IA con el ejemplo que viene en la carpeta.

Tiene que generar `estilos\personaje-ia\ejemplo\salida\` con un video.

---

## Personalizalo con tu marca (la primera vez)
El agente viene sin ninguna marca cargada. Escribile:
> Armemos mi perfil.

Te va a preguntar tu marca, tu @, colores, tipografías, logo, la voz que querés y tu llamado a la acción, y lo guarda en `perfiles\<tu nombre>.md`. Desde ahí, cada video sale con tu marca. Cada vez que le corrijas o apruebes algo, lo anota en tu perfil y aprende tu estilo.
También podés pasarle 2 o 3 videos que te gusten sin decir nada: los toma como referencia de estilo.

## Cómo pedirle cosas (ejemplos)
- *"Armame un reel de 25 segundos con el personaje 3D para mi marca [nombre], sobre [tema]. Mis colores son [colores]."*
- *"Con la skill historia, convertí esta anécdota en un guion de reel de 40 segundos: …"*
- *"Editá este video: C:\…\mi-video.mp4. Cortá los silencios, poné subtítulos y efectos."*
- *"Te paso esta referencia: C:\…\referencia.mp4. Aprendé el estilo y hacé una demo."*

El agente te va a decir qué parte te toca a vos (por ejemplo, generar las imágenes en Gemini). Los proyectos quedan en `codex\proyectos\`.

---

## Lo que hacés vos (y dónde)
El agente no maneja tu navegador. Hay tres cosas que hacés vos con tu cuenta de Google, siguiendo las instrucciones que te da:

| Qué | Dónde | Detalle |
|---|---|---|
| **Imágenes del personaje** | gemini.google.com | Pegás los prompts que te da el agente, **todos en el mismo chat**, y guardás cada imagen en la carpeta que te indica. |
| **Voz más natural** (opcional) | aistudio.google.com → Generate speech | Si la voz automática te suena robótica. Descargás el `.wav` y lo ponés donde te dice. |
| **Personaje en movimiento** (opcional) | labs.google/flow | 50 créditos gratis por día para animar una imagen. |

La lista completa de páginas (voces, imágenes, video IA, música, efectos de sonido, b-rolls) con cómo usar cada una está en **[`docs/02-paginas-y-recursos.md`](docs/02-paginas-y-recursos.md)**.

---

## Qué hay en esta carpeta
| Archivo | Qué es |
|---|---|
| `AGENTS.md` | Las instrucciones del agente (Codex las lee solo). |
| `.agents\skills\` | Skills: `historia` (storytelling), `video-personaje-ia`, `editar-reel`, `aprender-estilo`. |
| `docs\01-como-genera-video-una-ia.md` | Cómo una IA genera y edita video, de punta a punta. |
| `docs\02-paginas-y-recursos.md` | Páginas para voz, imágenes, video IA, música, sonidos y b-rolls. |
| `docs\03-guiones-hooks-y-copy.md` | Estructuras de guion, hooks y copy. |
| `docs\04-gatillos-psicologicos.md` | Gatillos psicológicos para guiones. |
| `docs\05-secuencias-y-formatos.md` | Secuencias de historias de Instagram y formatos de reel. |
| `estilos\` | Plantillas de animación (por ahora: `personaje-ia`). |
| `herramientas\whisper\` | Transcripción con tiempo por palabra. |
| `instalar.ps1` | El instalador. |
| `video-de-muestra.mp4` | Un video hecho con el kit. |

También usa cosas de la carpeta de arriba (`..\`): el **manual de edición completo** (`MANUAL-MAESTRO-EDITOR.md`), los perfiles de estilo y las herramientas de sonido, análisis y limpieza de voz.

---

## Límites (para que no te sorprendan)
- El agente **no escucha**: mide el volumen, pero el sonido lo validás vos.
- En el estilo personaje IA, **el personaje no se mueve** (se mueven la cámara y los efectos). Para movimiento real: Google Flow.
- Los efectos de sonido que vienen son sintéticos; para sonidos reales, seguí los pasos de Pixabay en `docs\02-paginas-y-recursos.md`.
- Revisá la licencia de cada herramienta antes de usar algo en anuncios de clientes.

## Licencia
Código y textos: © Valentín Gómez (Value Labs). Se comparte para uso personal y profesional de quien lo recibe. Componentes de terceros con su licencia original (puppeteer-core: Apache-2.0; msedge-tts: MIT; faster-whisper: MIT; fuentes de Google Fonts: OFL).
