# Páginas y recursos para hacer los videos

Actualizado el 16-12-2026. Los planes gratis cambian seguido: antes de usar algo para un cliente, revisá en la página si el plan gratis permite **uso comercial**.

## Voz en off
| Página | Gratis | Cómo se usa |
|---|---|---|
| **Google AI Studio** — aistudio.google.com → *Generate speech* | Sí (en la página, con cuenta de Google) | La voz más natural de las gratis. Elegí una voz fija (ej. Kore, Puck, Charon), pegá el guion en bloques de 4–6 y escribí el estilo de cada bloque en inglés: *"Rioplatense Argentine Spanish accent, warm, confident, brisk pace"*. Usá la misma voz en *Speaker 1* y *Speaker 2*. Descargá el `.wav` y guardalo como `proyectos\<nombre>\voz\voz.wav`. El filtro de idioma y *New voice* piden clave paga: no hacen falta. |
| **Edge TTS** (ya viene en el kit) | Sí | El agente la genera solo desde `guion.txt`. Rápida pero algo robótica: buena para pruebas. Voces: `es-AR-TomasNeural`, `es-AR-ElenaNeural`, `es-MX-JorgeNeural`, `es-ES-AlvaroNeural`. |
| **ElevenLabs** — elevenlabs.io | Cupo chico; uso comercial desde el plan Starter | La mejor para clonar tu propia voz. |
| **Higgsfield** — higgsfield.ai (voces ElevenLabs y Minimax) | Pago (créditos) | Muchas voces de catálogo; Minimax tiene buenas voces femeninas en español latino. |
| **Azure Speech** — azure.microsoft.com | Gratis con cuota (oficial) | Alternativa estable a Edge. |
| **Tu voz** | — | Grabala con el celular en un lugar sin eco, a 20 cm, y guardala como `voz\voz.wav`. El agente la limpia. |

Escribí números y teléfonos en palabras ("once", no "11") para que se lean bien. Las voces de Edge suenan robóticas en narraciones emocionales: para publicar, mejor AI Studio.

## Imágenes (personajes y escenas)
| Página | Gratis | Cómo se usa |
|---|---|---|
| **Gemini** — gemini.google.com (Nano Banana) | Sí | Todas las imágenes de un video **en el mismo chat** para que el personaje no cambie. El agente te da los prompts. Guardá cada una con el botón de descarga o "Copiar imagen" como `imagenes\escena-1.png`, `escena-2.png`... |
| **Whisk / ImageFX** — labs.google | Sí | Alternativas de Google; Whisk sirve para mezclar un personaje con un escenario. |
| **Ideogram** — ideogram.ai | Cupo diario | Bueno cuando la imagen necesita texto. |
| Midjourney, GPT Image (ChatGPT) | Pago / cupo del plan | Más control de estilo. |

## Video generado con IA (que el personaje se mueva)
| Página | Gratis | Cómo se usa |
|---|---|---|
| **Google Flow** — labs.google/flow (Veo 3.1) | 50 créditos por día (unos pocos clips cortos de 4–8 s, 720p) | Subí la imagen de la escena (*imagen → video*) y describí una sola acción: *"El personaje levanta la vista y sonríe; cámara que se acerca lento; sin texto"*. |
| **Kling** — klingai.com | Cupo chico, con marca de agua, uso personal | Muy buena calidad de imagen. |
| **Dreamina** — dreamina.capcut.com | Cupo chico | Animar una ilustración. |
| **Runway** — runwayml.com | 125 créditos de una vez; permite uso comercial | Control de cámara. |
| **Higgsfield** — higgsfield.ai | Pago | Junta varios modelos (Seedance, Kling) y voces. |

Reglas: imagen → video mejor que texto → video; una acción por clip; nunca pedir texto dentro del video.

## Música
| Página | Licencia |
|---|---|
| **Pixabay Music** — pixabay.com/music | Gratis, uso comercial, sin atribución obligatoria |
| **YouTube Audio Library** — studio.youtube.com | Gratis (algunas piden atribución) |
| **Mixkit** — mixkit.co/free-stock-music | Gratis con licencia Mixkit |
| Artlist, Epidemic Sound | Pago, licencia amplia |

La música va 20–25 dB por debajo de la voz.

## Efectos de sonido (whoosh, pop, impacto...)
El kit trae efectos **sintéticos** de respaldo. Para que suenen naturales, bajá sonidos reales:
1. Entrá a **pixabay.com/sound-effects** y buscá cada categoría: *whoosh*, *swoosh*, *pop*, *click*, *typewriter* (tap), *impact*, *riser*, *shine/sparkle*, *camera shutter*, *zoom*.
2. Guardá los `.mp3` en `herramientas\Efectos de sonido\biblioteca-real\` (en la raíz del repositorio), con el nombre **categoría-número-1.mp3**: `whoosh-1-1.mp3`, `whoosh-2-1.mp3`, `pop-1-1.mp3`, `impacto-1-1.mp3`, `riser-1-1.mp3`, `shine-1-1.mp3`, `flash-obturador-1-1.mp3`, `wosh-suave-1-1.mp3`, `zoom-in-1-1.mp3`, `tap-1-1.mp3`, `click-1-1.mp3`.
3. En esa carpeta corré `node preparar-biblioteca.mjs` (los corta en clips listos). La lista de los sonidos originales está en `biblioteca-real\lista.txt`.
Otra fuente: **Mixkit** (mixkit.co/free-sound-effects).

## B-rolls y fotos reales
| Página | Licencia |
|---|---|
| **Pexels** — pexels.com | Gratis, uso comercial |
| **Pixabay** — pixabay.com/videos | Gratis, uso comercial |
| **Unsplash** — unsplash.com (fotos) | Gratis, uso comercial |
| **Coverr** — coverr.co | Gratis |
| Storyblocks, Envato | Pago |

Anotá de dónde salió cada clip.

## 3D (opcional)
| Página | Licencia |
|---|---|
| **Blender** — blender.org | Gratis (GPL). Escenas 3D por script: solo para objetos sueltos (ver `..\herramientas\Blender\LEEME.md`). |
| **MPFB / MakeHuman** — extensions.blender.org | Gratis (GPL + assets CC0). Personas 3D: se ven artificiales, usar con cuidado. |

## Edición a mano (opcional)
- **CapCut** (capcut.com): para retoques finales a mano.
- **Codex** (chatgpt.com/codex): donde corre este agente. Necesita un plan de ChatGPT que incluya Codex.
