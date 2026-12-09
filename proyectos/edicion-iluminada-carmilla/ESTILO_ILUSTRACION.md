# Estilo de ilustración de la línea iluminada · «Boj iluminado»

Propuesta del Editor Jefe, 9-12-2026 (pendiente de aprobación). Investigación previa: panorama de Doré, Beardsley,
Harry Clarke, Sime, Kubin, Bilibin, Lynd Ward, Masereel, Wrightson, Gorey, escuela polaca del cartel, Beksiński,
surrealistas checos, Mignola, Santiago Caruso y los artistas de Beehive Books (Valero-O'Connell, McKean, Hollington…).

## La idea
Un **grabado en madera de testa del siglo XIX, iluminado a mano con plantilla**, con alma centroeuropea y eslava.
- Enlaza con los grabados originales de *Carmilla* (Friston y Fitzgerald, *The Dark Blue*, 1872): parece «la edición
  que Le Fanu habría podido ver», pero en color.
- Se aparta de los dos clichés del género: la vampira erótica de cine Hammer y el gótico decadente art nouveau, que es
  donde están las ediciones de Beehive (Valero-O'Connell) y Soleil (Mazzanti).
- Imprime bien en la inyección de tinta de KDP: las tallas rompen los negros (no hay grandes planos oscuros que hagan
  bandas) y el papel respira.
- Es coherente en 30 imágenes porque se describe con pocas variables fijas.

## Los tres registros del libro
1. **Láminas narrativas** (página completa o doble página): boj iluminado. Ej.: el retrato de Mircalla, la bestia negra.
2. **Emblemas** (portadilla de cada relato, viñetas de cierre): una sola metáfora visual sobre mucho papel, a la manera
   del cartel polaco: la taza de la que sale el mono de «Té verde», un cuello que florece en una rosa con dos agujas…
   Es lo que «impacta».
3. **Orlas de *lubok*** (estampa popular rusa) para momentos solemnes (frontispicio, juicio de Harbottle, final de
   Carmilla): rosas con espinas, llaves, sogas, gatos y ojos escondidos en el ornamento. El horror se esconde en la greca.

## Bloque de estilo fijo (igual en todos los prompts; `ilustraciones/generar.py`)
> Fine nineteenth-century end-grain wood engraving (white-line engraving) with crisp parallel hatching and
> cross-hatching; every dark area is broken by engraved lines, never a solid black mass. Hand-coloured afterwards with
> transparent stencil washes (pochoir) limited to madder red #8E1B24, moon grey-blue #7C8FA6, candle gold #D9A441 and
> faded verdigris #4F7A6E, slightly off-register; warm white paper #F5EFE3 shows through generously. Central European
> and Slavic folk-art undertone in costume and ornament. Quiet, uncanny, unsettling rather than gory. No text…

## Reglas
- Paleta cerrada: granza #8E1B24, gris luna #7C8FA6, oro de vela #D9A441, verdín #4F7A6E, tinta #161414, papel #F5EFE3.
  Cada relato puede dominar un color: *Carmilla* granza; «Té verde» verdín; «El familiar» gris luna; «Harbottle» oro.
- Nada de sangre explícita ni colmillos: lo inquietante es el parecido, la quietud, lo que mira desde el ornamento.
- No se citan artistas vivos en los prompts; se describe la técnica.
- Fichas de personaje (Laura, Carmilla, el general, Jennings, Barton, Harbottle) con una imagen de referencia cada una
  para mantener caras y vestuario.
- Posproducción común: mismo grano de papel, mismo ajuste de color, comprobación de que no quedan planos negros.
- Doble página: generar en 1536 × 1024 **pidiendo explícitamente que no haya pliegue central** (la prueba 02 lo dibujó).
- Resolución: las imágenes salen a 1024 × 1536; para lámina a sangre en 7 × 10 in hace falta ampliarlas ×2,2 con
  un reescalado de calidad y revisar a tamaño real (≈ 300 ppp).

## Pruebas (`ilustraciones/pruebas_estilo/`, 4 imágenes de OpenAI)
01 retrato de Mircalla (lámina) · 02 la bestia negra (doble página) · 03 emblema de «Té verde» · 04 el tribunal
fantasma de Harbottle con orla de *lubok*.

# El ilustrador: Kazimir Vóronov

**Propuesta de alter ego** (el nombre viene de *vóron*, «cuervo» en ruso, eco del Gabinete Negro).
Alternativas: *Mirosław Kruk* (polaco, *kruk* = cuervo) o *Ilia Chórnaya*… *Ilia Chorni* (*chorni* = negro).

**Semblanza para el libro** (tono de la casa):
> Kazimir Vóronov firma las ilustraciones de las ediciones iluminadas de El Gabinete Negro. Su oficio es el del
> grabador de boj que coloreaba a mano las estampas populares de la Europa del Este: la talla fina, la plantilla, el
> rojo de granza y el oro de vela. Dibuja lo que los textos callan —un parecido, una espera, algo que mira desde el
> ornamento— y esconde en cada orla un pequeño cuervo.

**Firma**: monograma «KV» dentro de un cuervo pequeño, escondido en cada lámina (un juego para el coleccionista).

**Transparencia (imprescindible)**: Kazimir Vóronov es un **seudónimo de taller**, no una persona. En el colofón:
«Ilustraciones de Kazimir Vóronov, taller gráfico de El Gabinete Negro, creadas con herramientas digitales y de
inteligencia artificial bajo dirección artística de la editorial». Así lo exige KDP (declaración de IA) y así se evita
que un coleccionista se sienta engañado. Nunca se le inventan entrevistas, exposiciones ni premios.

# Diseño interior (sistema propuesto para la línea)

Investigación: Beehive (*Illuminated Editions*, diseño de Maëlle Doliveux; su *Carmilla* de 2025, 144 págs.), Folio
Society (*In a Glass Darkly*, 17 × 25 cm, 336 págs., los cinco casos), Suntup, cánones de Van de Graaf y Tschichold,
Bringhurst, normas de KDP para color prémium. Maqueta: `maqueta_7x10/muestra_7x10.pdf` (8 págs.).

- **Página** 7 × 10 in (PDF de imprenta con sangrado: 7,125 × 10,25 in). Márgenes: interior 24, cabeza 24,
  exterior 42, pie 38 mm. Caja ≈ 112 × 192 mm, 35 líneas, ≈ 64 caracteres por línea, ≈ 360 palabras por página.
- **Texto** Libertinus Serif 12/15,5 (o EB Garamond si se añade), cifras elzevirianas, **sangría de 1 cuadratín sin
  espacio entre párrafos** (cambia la norma de la casa: requiere aprobación), siempre en **negro puro**.
- **Papel blanco en las páginas de texto**: el fondo crema impreso es donde más se notan las bandas de la inyección de
  tinta. El tono de papel antiguo se reserva para frontispicio, documentos y portadillas, siempre con textura.
- **Color por relato** en ornamentos, capitulares, titulillos y folios: *Carmilla* granza; «Té verde» verdín;
  «El familiar» gris luna; «Harbottle» rojo lacre; marco Hesselius y documentos sepia.
- **Titulillos** en versalitas (par: título del libro; impar: relato). La norma actual es «sin titulillos»:
  requiere aprobación.
- **Folio** entre dos rombos del color del relato. **Filetes** de 0,75 pt como mínimo (norma de KDP).
- **Apertura de capítulo**: «CAPÍTULO I» en versalitas espaciadas, título en Cormorant cursiva, florón,
  capitular en recuadro de oro de vela.
- **Ideas de firma**:
  1. *El expediente Hesselius*: cada caso se abre con una ficha del archivo del doctor (recreación declarada).
  2. *Índice en el canto*: una pestaña de color a sangre en el borde exterior, a distinta altura por relato; con el
     libro cerrado, el canto muestra las bandas de colores.
  3. *El desangrado de Laura*: en *Carmilla*, el color de los ornamentos pasa del gris luna a la granza capítulo a
     capítulo.
  4. *Láminas «pegadas»*: frontispicio y láminas enmarcadas sobre papel, como las de Folio.
  5. *El Carmilla de 1872*: apéndice con los grabados originales de Friston en *The Dark Blue*.
- **Ilustraciones** para ≈ 225 págs.: frontispicio, 4 portadillas-emblema, ≈ 16-18 láminas, 2 dobles páginas como
  mucho (la encuadernación encolada se come el centro), una viñeta por capítulo, capitulares y 3-5 documentos.
  Total ≈ 30-35 imágenes de OpenAI (número que aprueba el responsable).
