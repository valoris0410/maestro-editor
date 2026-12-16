# Maestro Editor

> ### 👉 ¿Venís a instalar el agente de video para ChatGPT (Codex)?
> 1. Arriba de esta página, botón verde **Code → Download ZIP**. Descomprimilo en una carpeta fija (ej. `Documentos\Maestro-Editor`). Se baja todo el repositorio: el agente usa varias de estas carpetas.
> 2. Abrí la carpeta **`codex`**, escribí `powershell` en la barra de direcciones del Explorador y pegá:
>    `powershell -ExecutionPolicy Bypass -File instalar.ps1`
> 3. Cuando diga **TODO LISTO**, abrí la carpeta `codex` en Codex (chatgpt.com/codex).
>
> **Guía completa paso a paso:** [codex/README.md](codex/README.md) · **Video de muestra:** [codex/video-de-muestra.mp4](codex/video-de-muestra.mp4)
>
> No hace falta mirar el resto de las carpetas: el agente las usa solo.

---

Agente de edición de video y diseño gráfico para **Claude Code** (Windows 10/11). Trae estilos de edición y diseño ya probados en reels reales:

- **Subtítulos de 4 capas:** voz palabra por palabra, golpe detrás de la persona, cursiva en neón y reglas de combinación tipográfica.
- **Tipografía audiovisual:** roles, combinaciones y gatillo mental según la tipografía.
- **Animaciones, cámara, zooms y transiciones.**
- **Efectos de sonido y música:** criterio, volúmenes y categorías.
- **Limpieza de audio, b-rolls, carruseles y piezas gráficas.**
- **19 efectos detrás y alrededor de la persona** con el skill `/efectos`.
- **Videos sin persona a cámara:** personaje 3D animado gratis (Gemini + código), motor de reels de historia narrados, escenas gráficas y objetos 3D con Blender.
- **Voz en off con IA, carruseles con slides en video y zona segura para anuncios pagos.**
- **Qué páginas externas usar** (voces, imágenes, video IA, música, sonidos, b-rolls) y con qué licencia.
- **Control de calidad y errores que no se deben repetir.**

## Es tu agente: personalizalo
Viene **sin ninguna marca cargada**: trae la habilidad (editar, diseñar, generar video, saber qué herramientas usar), no los datos de nadie. La primera vez, pedile *"armemos mi perfil"*: te pregunta tu marca, @, colores, tipografías, logo, voz y llamado a la acción, y lo guarda en `perfiles/`. Cada corrección que le hagas la anota ahí y aprende tu estilo.

## Qué hay adentro

| Carpeta o archivo | Qué es |
|---|---|
| `MANUAL-MAESTRO-EDITOR.md` | Todo el conocimiento de edición y diseño, en 20 secciones. **Empezá por acá.** |
| `skill/editor/` | El skill `/editor`. |
| `agente/editor.md` | El subagente `editor`. |
| `perfiles/` | El estilo de cada creador: una plantilla y el perfil de ejemplo, ya calibrado. |
| `herramientas/` | Motor de subtítulos, efectos, tipografía, MCP de CapCut, limpieza de voz, seguimiento de cara, análisis de video, motor de reels narrados y plantillas de Blender. |
| `codex/` | El mismo agente para ChatGPT Codex, más la plantilla del personaje 3D, Whisper y las guías de guion, storytelling y páginas externas. |
| `instalar.ps1` + `configurar.py` | El instalador automático. |
| `INSTALAR.md` | El detalle de qué instala y qué queda a mano. |

## ¿Usás ChatGPT (Codex) en vez de Claude Code?

Abrí la carpeta **[`codex/`](codex/)**: tiene el agente para **Codex**, con instalador propio y su guía. Ahí está todo:
- generar videos desde cero (guion con storytelling, voz, personaje 3D animado, subtítulos y sonido);
- editar videos grabados;
- aprender estilos nuevos;
- las páginas gratis para voz, imágenes y video con IA.

Mirá el [video de muestra](codex/video-de-muestra.mp4) y seguí los pasos de [`codex/README.md`](codex/README.md).

## Instalar (Claude Code)

1. Clonalo en una carpeta fija:
   ```
   git clone https://github.com/valoris0410/maestro-editor.git "$HOME\Documents\Maestro-Editor"
   ```
   Si no tenés Git, usá **Code → Download ZIP** y descomprimí el archivo.
2. Abrí PowerShell en esa carpeta y corré:
   ```
   powershell -ExecutionPolicy Bypass -File instalar.ps1
   ```
3. Cerrá Claude Code por completo y volvé a abrirlo. Después abrí CapCut una vez.
4. En Claude Code escribí `/editor` y pasale un video.

Otra opción: abrí Claude Code en la carpeta y escribile *"Instalá el Maestro Editor siguiendo INSTALAR.md"*.

La instalación tarda entre 10 y 20 minutos la primera vez. Hay cosas que quedan a mano: sonidos de Pixabay, la fuente Sinethar y los skills de Higgsfield, que son opcionales. Para generar imágenes y videos con IA, instalalos desde Higgsfield y corré `higgsfield auth login`. Están detalladas en `INSTALAR.md`.

## Licencias

- **Código y textos propios:** © Valentín Gómez (Value Labs). Se comparte para uso personal y profesional de quien lo recibe.
- **Componentes de terceros:** conservan su licencia original, en el archivo `LICENSE` o `LICENCIA` de cada carpeta.
  - VectCutAPI y efectos-skill: MIT.
  - DeepFilterNet: MIT/Apache.
  - Fuentes de Google Fonts: OFL.
- **Sonidos de Pixabay:** no se incluyen porque no se pueden redistribuir.
