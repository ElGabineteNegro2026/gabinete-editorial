# Contenido A+: «Las cinco estancias»

Estilo de la casa para el contenido A+ de Amazon (aprobado por el responsable el 22-12-2026).
Es la plantilla de todos los libros: no se cambia sin consultarlo.
Se genera con `python3 scripts/aplus.py proyectos/<slug>` a partir de `proyectos/<slug>/aplus/aplus.toml`
(ejemplo: `proyectos/la-guerra-de-los-mundos/aplus/`).

| Estancia | Módulo de KDP | Imagen | Qué lleva |
|---|---|---|---|
| 1. El umbral | Encabezado de imagen con texto | 1940 × 1200 | La ilustración de la cubierta, sin el título, y la frase gancho |
| 2. La voz | Superposición estándar de imagen y texto | 1940 × 600 | Una lámina **sin texto**; la cita literal y su autor van en el **cuadro superpuesto** de KDP (oscuro, siempre a la derecha) |
| 3. Las láminas | Tres imágenes y texto | 600 × 600 (×3) | Tres imágenes del interior, sin texto; título y pie en los campos de KDP |
| 4. La pieza | Encabezado de imagen con texto | 1940 × 1200 | El libro cerrado y una doble página real del interior |
| 5. La colección | Tabla comparativa | 300 × 600 (hasta 5) | El libro y otros cuatro de la colección, con enlace |

## Reglas
- **Color**: ilustraciones teñidas con la paleta de la colección (`PALETAS` en el script). El color de acento, solo en el rombo.
  En los libros impresos a todo color, `color = true` en `aplus.toml` deja las láminas en su color; `paleta` elige una paleta
  distinta de la de `libro.toml`, y en `[pieza]`, `papel = "blanco"` y `sangrado` ajustan la doble página (ejemplo: Carmilla iluminada).
- **Letra**: Playfair Display en los titulares y Cormorant Garamond en rótulos, citas y firmas. Nada en versales: KDP pide evitarlas.
- **Tamaño mínimo**: 64 px sobre 1940 de ancho (unos 13 px en un móvil). El script se detiene si algo baja de ahí.
- **Una idea por imagen**: el gancho, en tres líneas; la cita, en tres. La información va en los campos de texto.
- **La cita es literal**, cotejada con `texto/`. La doble página sale del PDF de imprenta: se enseña el libro que se vende.
- **Insinuar, no destripar**: ni sangre ni finales.
- Sin láminas interiores: en la estancia 3, tres detalles de la cubierta o grabados de dominio público de la edición.

## Montaje en KDP
- El script deja `aplus/KDP_PASOS.md` con el orden de los módulos, la imagen de cada uno y el texto de cada campo.
- KDP abre cada diseño con un módulo **«Logotipo estándar de la empresa» (600:180)**: se **borra**. No lo usamos y ocuparía
  uno de los cinco módulos permitidos.
- Nombres de los módulos en el KDP en español: *Encabezado de imagen con texto estándar* (estancias 1 y 4),
  *Superposición estándar de imagen y texto* (2), *Tres imágenes y texto estándar* (3), *Tabla comparativa estándar* (5).

## Revisión del 22-12-2026 (normas de KDP)
- **Superposición**: «No incluya texto a la imagen de fondo; añádalo solo al cuadro superpuesto» (página de ejemplos de KDP).
  Por eso la cita ya no se dibuja en la imagen.
- **Cuadro a la derecha** (editor de KDP, 23-12-2026): no se puede mover, así que la ilustración va a la izquierda.
- **Texto alternativo**: máximo 100 caracteres por imagen.
- **Palabras que KDP rechaza al enviar** (comprobado el 23-12-2026): la raya «—» en cualquier texto y «sale», que el filtro toma por la palabra inglesa de rebajas. La firma de la cita va sin raya.
- **Tres imágenes**: KDP desaconseja el texto en estas imágenes; elegir láminas que se entiendan en un cuadrado pequeño.
- **No repetir la descripción**: KDP rechaza la información repetida. El texto de la estancia 4 habla de la edición
  (cómo se ve el libro), no del argumento ni de lo que ya cuenta la descripción.
- **Imágenes de la galería**: KDP pide no repetirlas. La estancia 1 usa la ilustración de la cubierta recortada y sin título;
  si KDP la rechazara, se sustituye por una lámina interior. En la tabla comparativa, KDP sí propone usar las portadas.
- Fuentes: https://kdp.amazon.com/help/topic/GHL7P99B7AA543CN y https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY

## Prohibido por KDP
Precios, descuentos, «compra ya»; reseñas de clientes; «nuevo», «última», fechas señaladas o Navidad; enlaces, QR y
contacto; otras editoriales o libros ajenos; «el mejor», «n.º 1»; más de cuatro citas, o citas sin autor; repetir una
imagen de la galería de la ficha. JPG o PNG en RGB, menos de 2 MB (la página española admite 3 MB; nos quedamos con 2). Cinco módulos como máximo.
