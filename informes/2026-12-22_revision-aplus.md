# Revisión del contenido A+ «Las cinco estancias» — 22-12-2026

Revisión del Editor Jefe de la plantilla `plantillas/aplus.md`, del script `scripts/aplus.py` y de su aplicación a
*La guerra de los mundos* (`proyectos/la-guerra-de-los-mundos/aplus/`), contrastadas con las normas de KDP:
- Contenido A+: https://kdp.amazon.com/help/topic/GHL7P99B7AA543CN y su guía de contenido (G4WB7VPPEAREHAAD);
- Ejemplos de módulos (es_ES): https://kdp.amazon.com/es_ES/help/topic/GCKLH8V7ULLD5EXY.

## Lo que cumple
- **Cinco módulos**: es el máximo que permite KDP («hasta cinco módulos por diseño»).
- **Medidas**: 1940 × 600 en la superposición (la recomendada por KDP), 600 × 600 en las tres imágenes (recomendada),
  300 × 600 en la tabla (mínimo 150 × 300) y 1940 × 1200 en los encabezados. RGB, JPG, todos por debajo de 2 MB.
- **Tabla comparativa**: 5 ASIN, todos de nuestra cuenta (el límite es 5). KDP sugiere usar la portada del libro en este
  módulo, así que repetirla aquí no es problema.
- **Prohibiciones**: no hay precios, «nuevo», Navidad, reseñas de clientes, enlaces, ni libros ajenos. Nada en versales.
- **Cita**: es literal (cotejada con `texto/11_libro1_cap01.md`), lleva autor y es una sola (máximo 4).
- **Datos de la tabla**, cotejados con los libros: *Casas encantadas*, 18 relatos y 17 láminas, con Poe, M. R. James,
  Lovecraft y Maupassant; *Licántropos*, de Petronio a Saki, con los documentos de los procesos (Stubbe, 1590); *Momias*,
  con Heródoto, 12 láminas y grabados de la *Description de l'Égypte*; *Drácula*, con el desenlace suprimido y «El huésped de
  Drácula» (descripción de la tienda). Todo correcto.
- **Legibilidad en el móvil** (vista simulada): los rótulos y el gancho se leen bien; la firma de la estancia 2 está en el límite.
- **Diseño**: coherente con la cubierta de Archivo Arcano, sobrio y de la casa.

## Lo que hay que cambiar

1. **Estancia 2 · «La voz» (importante: incumple una norma expresa).** La página de ejemplos de KDP dice, para la
   *Superposición estándar de imagen y texto*: «No incluya texto a la imagen de fondo; añádalo solo al cuadro superpuesto».
   Nuestra estancia 2 hace justo lo contrario: la cita va dibujada en la imagen y el recuadro queda vacío. Riesgo de rechazo.
   Dos soluciones:
   - **A (recomendada)**: generar el fondo sin texto (la lámina teñida, con la zona izquierda oscura) y escribir la cita y
     el autor en el cuadro superpuesto de KDP (cursiva). Se pierde la tipografía de la casa en la cita, pero se cumple la norma.
   - **B**: pasar la cita a un módulo *Encabezado de imagen con texto* (como las estancias 1 y 4), donde KDP no prohíbe
     el texto en la imagen. Inconveniente: tres módulos iguales y menos variedad.
2. **Estancia 3 · primera lámina.** El recorte de «El rayo calórico» deja sobre todo una mancha oscura y el haz; en el móvil
   no se entiende qué es. Ajustar `caja` para centrar el trípode, o elegir otra lámina.
3. **Estancia 4 · texto.** El texto de KDP repite casi palabra por palabra la descripción del libro, y KDP cita la información
   repetida como motivo de rechazo. Propuesta: dejarlo en dos frases sobre la edición (la doble página, el ex libris, el papel)
   y quitar lo que ya dice la descripción. Además, «15,24 x 22,86 cm» → «15,24 × 22,86 cm».
4. **Estancia 1 · firma.** «H. G. Wells, con las ilustraciones originales de Warwick Goble» va bien, pero la ilustración de
   fondo es la de la cubierta, que es la primera imagen de la galería. KDP pide «evitar reutilizar las imágenes de la galería».
   Es un recorte sin título, así que el riesgo es bajo; si KDP lo rechazara, la alternativa es una lámina interior.
5. **Plantilla (`plantillas/aplus.md`)**: añadir la norma de la superposición («sin texto en la imagen de fondo») y la de
   evitar repetir la descripción; y el límite de 3 MB por imagen de la página española, aunque nos quedamos con 2 MB.

## Notas
- La guía en inglés pide mayúscula inicial en cada palabra de los encabezados: es una convención inglesa; en español se
  mantiene la mayúscula solo al principio, como ya hace la plantilla.
- KDP revisa el A+ en un máximo de ocho días hábiles; hay que crearlo por separado en cada mercado.

— Editor Jefe

## Aplicado el 22-12-2026 (aprobación del responsable: «aplica los cambios necesarios»)
- Estancia 2: imagen sin texto; la cita y el autor, en el cuadro superpuesto de KDP (opción A). El script simula el cuadro
  en las vistas previas.
- Estancia 3: «El rayo calórico» sustituida por «El *Thunder Child*» (lámina 11), legible en cuadrado.
- Estancia 4: texto reducido a la edición, sin repetir la descripción; «×» en las medidas.
- Plantilla `plantillas/aplus.md`: normas nuevas y sección «Montaje en KDP».
- Nuevo: el script genera `aplus/KDP_PASOS.md`, la guía de montaje módulo a módulo con los textos de cada campo. Incluye
  borrar el módulo «Logotipo estándar de la empresa» (600:180) que KDP pone por defecto: no es de la plantilla.
