# Blender: 3D por código (opcional)

Escenas 3D con materiales, luz y cámara reales, armadas con un script de Python (sin abrir la ventana de Blender). Así la escena queda escrita en texto y se puede repetir.

**Veredicto después de probarlo:** sirve para **objetos sueltos** (un celular sobre la mesa, un producto, un vaso con luz). Para **personas y ambientes completos se ve como un videojuego viejo** (poses rígidas, colisiones): ahí conviene video de stock real o el estilo personaje IA. Es lento: usalo solo en planos cortos protagonistas.

## Instalar
Blender es gratis: descargalo de **blender.org** (versión 4.5 LTS; sirve la portátil en ZIP). No hace falta nada más para las plantillas.
Personas (opcional): extensión **MPFB** (MakeHuman) desde extensions.blender.org + el paquete de assets CC0 de MakeHuman; `instalar_pack.py` carga el paquete: `blender -b -P instalar_pack.py -- <ruta al zip de assets>`.

## Uso
```
blender -b -P plantillas\escena_celular.py -- <salida_sin_extension> still   # un cuadro PNG para revisar
blender -b -P plantillas\escena_celular.py -- <carpeta\cuadro_> anim         # todos los cuadros (JPG) -> ffmpeg
```
`plantillas\lib3d.py` tiene utilidades: `nueva_escena`, `mundo`, materiales, cajas, luces, cámara con keyframes y, con MPFB, `humano(...)` y `pose(...)`.

## Rendimiento (CPU, sin placa de video)
- EEVEE, 1080×1920, 64 muestras: ~65 s por cuadro. Un plano de 3 s = 90 cuadros ≈ 1,5 h.
- Para reels: 540×960, 15 fps y 16 muestras (~2-13 s por cuadro), y escalar después. Renderizar en segundo plano y por tramos.

## Lecciones
- Trabajar en metros reales (un celular mide 0,075 × 0,158 m) y alejar la cámara: con 50 mm a 0,4 m todo queda gigante.
- Parentar piezas **antes** de rotar el objeto padre, o quedan flotando.
- El vidrio necesita fondo o luz detrás; con un mundo oscuro queda negro.
- AgX + "Medium High Contrast" da look de cine; cuidar la exposición (las superficies claras se queman).
- `transform_apply(scale=True)` en 4.5 también aplica la ubicación: usar `location=False, rotation=False, scale=True`.
- MPFB: agregar el esqueleto ANTES de la ropa y el pelo, o la ropa no sigue al cuerpo al posar.
- En vertical (9:16) el campo horizontal es angosto: para dos personas en una mesa, cámara sobre el eje que las alinea o lente de 22-26 mm.
