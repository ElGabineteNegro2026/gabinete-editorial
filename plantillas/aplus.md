# Contenido A+: «Las cinco estancias»

Estilo de la casa para el contenido A+ de Amazon (aprobado por el responsable el 22-12-2026).
Es la plantilla de todos los libros: no se cambia sin consultarlo.
Se genera con `python3 scripts/aplus.py proyectos/<slug>` a partir de `proyectos/<slug>/aplus/aplus.toml`
(ejemplo: `proyectos/la-guerra-de-los-mundos/aplus/`).

| Estancia | Módulo de KDP | Imagen | Qué lleva |
|---|---|---|---|
| 1. El umbral | Encabezado de imagen con texto | 1940 × 1200 | La ilustración de la cubierta, sin el título, y la frase gancho |
| 2. La voz | Superposición de texto e imagen (recuadro vacío) | 1940 × 600 | Una cita literal del libro, con su autor, sobre una lámina |
| 3. Las láminas | Tres imágenes y texto | 600 × 600 (×3) | Tres imágenes del interior, sin texto; título y pie en los campos de KDP |
| 4. La pieza | Encabezado de imagen con texto | 1940 × 1200 | El libro cerrado y una doble página real del interior |
| 5. La colección | Tabla comparativa | 300 × 600 (hasta 5) | El libro y otros cuatro de la colección, con enlace |

## Reglas
- **Color**: ilustraciones teñidas con la paleta de la colección (`PALETAS` en el script). El color de acento, solo en el rombo.
- **Letra**: Playfair Display en los titulares y Cormorant Garamond en rótulos, citas y firmas. Nada en versales: KDP pide evitarlas.
- **Tamaño mínimo**: 64 px sobre 1940 de ancho (unos 13 px en un móvil). El script se detiene si algo baja de ahí.
- **Una idea por imagen**: el gancho, en tres líneas; la cita, en tres. La información va en los campos de texto.
- **La cita es literal**, cotejada con `texto/`. La doble página sale del PDF de imprenta: se enseña el libro que se vende.
- **Insinuar, no destripar**: ni sangre ni finales.
- Sin láminas interiores: en la estancia 3, tres detalles de la cubierta o grabados de dominio público de la edición.

## Prohibido por KDP
Precios, descuentos, «compra ya»; reseñas de clientes; «nuevo», «última», fechas señaladas o Navidad; enlaces, QR y
contacto; otras editoriales o libros ajenos; «el mejor», «n.º 1»; más de cuatro citas, o citas sin autor; repetir una
imagen de la galería de la ficha. JPG o PNG en RGB, menos de 2 MB. Cinco módulos como máximo.
