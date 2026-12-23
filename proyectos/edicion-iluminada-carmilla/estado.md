# Carmilla y los casos del doctor Hesselius · Bibliotheca Arcana I (antes «edición iluminada») (7 × 10, tapa dura, color prémium)

**Fase**: maquetado completo (270 págs.); cubierta B negra con las medidas de la plantilla de KDP; ISBN 9798152362671; ficha `kdp.md`; falta el precio (CONSULTA) y la prueba impresa; prueba impresa cuando el diseño sea definitivo. Libro base también para la edición de coleccionista.

## Decisiones del responsable
- 9-12-2026: formato 7 × 10 in; primer volumen *Carmilla y los casos del doctor Hesselius*; estilo de ilustración propio
  con ilustrador alter ego de nombre eslavo; interior trabajado.
- 11-12-2026: materiales de coleccionista elegidos (caja Rajapack BK330N negra, esquineros y engaste de Temu, cabujones
  30 × 40, papel envejecido 20 × 14,5 cm, pegatina dorada con el sello de la casa). Inicio del diseño de cubierta e interior.

- 11-12-2026: aprobadas las traducciones de «El familiar», «El juez Harbottle» y el prólogo de *Carmilla*; las láminas
  interiores (≈ 40-45 imágenes en total) y las normas propias de la línea (sangría sin espacio entre párrafos, titulillos,
  seudónimo Kazimir Vóronov declarado). Pide aplicar todas las mejoras de diseño.

- 12-12-2026: capítulos seguidos dentro de cada relato (270 págs.); propuestas de los revisores aplicadas (le de persona en
  Harbottle, «en verdad», «farolero», notas sobre *Twofold* y la errata *impassability*); prólogo de «El Editor» redactado
  (pendiente de que lo lea el responsable); la prueba impresa se pedirá con el diseño definitivo.

- 12-12-2026 (tarde): elegida la cubierta B; la orla de la A pasa al interior como portada ilustrada (sin camafeo).
  Pide investigar la encuadernación clásica de lujo y aplicarla, y ver también una versión en negro.
  Hecho: `cubierta/cubierta_b.py` (tela + base + dorado tratado como estampación), hierros dorados en
  `cubierta/dorados/` (4 imágenes de OpenAI), versiones granza y negro; plantilla de colocación con el camafeo a 127 mm.

- 12-12-2026: **prólogo aprobado**; **cubierta B negra elegida**. Revisión de calidad: 400 ppp, líneas ≥ 0,75 pt y textos
  ≥ 7 pt, nada en vueltas ni bisagras (márgenes ≥ 0,34 in), halo dorado del camafeo visible fuera del engaste,
  plancha central ampliada. Lomo PROVISIONAL (270 págs.): ajustar con la plantilla de KDP.

- 13-12-2026: **pausa en la generación de imágenes con la API de OpenAI** («no generes más imágenes por ahora»).
  No se genera ninguna imagen nueva hasta que el responsable lo indique.

- 14-12-2026: ISBN de KDP 9798152362671 y plantilla de cubierta (16,397 × 11,417 in, lomo 0,823 in, 270 págs.).
  Cubierta ajustada a la milésima y comprobada sobre la plantilla (0 píxeles de oro en zona no segura):
  `cubierta/carmilla_iluminada_cubierta_tapa_dura_KDP.pdf`. Interior regenerado con el ISBN. Ficha `kdp.md` preparada.

- 15-12-2026: previewer de KDP: «marcas no imprimibles» en págs. 61, 136, 265-267 (enlaces de notas al pie e índice)
  → PDF sin enlaces ni anotaciones. KDP no imprime guardas → retiradas del interior; el responsable las monta a mano
  (`coleccionista/guardas/guarda_A3.pdf`). Cantos pintados a mano con spray granza → retirados el canto impreso y las
  pestañas. Interior: **266 págs.**; cubierta: lomo 0,814 in, 16,388 × 11,417 in (**confirmar con la plantilla de KDP
  de 266 págs.**). Prólogo: quitada la mención al canto. No se regeneran imágenes de promoción (indicación del responsable).

- 16-12-2026: previewer: títulos de capítulo descentrados y pegados al texto; índice con el título del relato
  superpuesto. Corregido: cada capítulo en página nueva (las aperturas de relato conservan la cabecera), títulos
  centrados, índice sin solapes. Interior **286 págs.**; cubierta: lomo 0,861 in, 16,435 × 11,417 in (**confirmar con la
  plantilla de KDP de 286 págs.**).

- 16-12-2026: **nombre de la línea: «BIBLIOTHECA ARCANA. Ediciones de coleccionista»**, lema «Hay libros que merecen ser
  custodiados». Aplicado: pie de la cubierta «BIBLIOTHECA ARCANA · I», lema en la contracubierta, créditos, colofón,
  prólogo («edición ilustrada»), serie en KDP. «De coleccionista» solo para la versión numerada y hecha a mano (web);
  la de Amazon es «Bibliotheca Arcana». Pendiente: comprobar la marca en OEPM/EUIPO. No se tocan las imágenes de promoción.

- 16-12-2026 (tarde): la doble página había caído en impar (se veía partida) y las fichas de expediente y láminas de
  apertura estaban desemparejadas: `salto-a` medía la página anterior. Corregido con una comprobación de paridad sobre el
  PDF (`paridades()` en maquetar_iluminada.py). Las 17 láminas, la doble, los 4 emblemas, las 4 cabeceras y las 16
  capitulares están todas. Interior **292 págs.**; cubierta: lomo 0,875 in, 16,449 × 11,417 in (**confirmar con la
  plantilla de KDP de 292 págs.**).

- 17-12-2026: págs. 10-11 en blanco por partida doble (la plantilla y la comprobación de paridad añadían cada una su
  página): la paridad la decide ya solo el script, corrigiendo siempre la primera infracción. Interior **290 págs.**
  Código de barras propio (EAN-13 del ISBN, verificado leyendo la cubierta) en una etiqueta dentro del marco de la
  contracubierta; en KDP hay que marcar que la cubierta ya lo incluye. Cubierta: lomo 0,871 in, 16,445 × 11,417 in
  (**confirmar con la plantilla de KDP de 290 págs.**).

- 17-12-2026: **nueva cubierta C, ilustrada a todo color de lado a lado** (decisión del responsable; levanta la pausa de
  imágenes). Tapas color marfil con un panel ilustrado en cada cara (2 imágenes de OpenAI, `ilustraciones/cubierta_c/`),
  título tipográfico en la cartela, camafeo de Mircalla en el lugar de la luna, sinopsis, lema y código de barras propio en
  el panel de la contracubierta, lomo con los hierros de la casa en granza. Script `cubierta/cubierta_c.py`. La B queda
  descartada (`cubierta_b.py` ya no escribe el PDF de KDP). Camafeo: 85 mm del canto, 97 mm de la cabeza (plantilla de
  colocación actualizada). Medidas: 16,445 × 11,417 in, lomo 0,871 in (290 págs.; confirmar con la plantilla de KDP).

- 17-12-2026 (tarde): **cubierta D, una sola escena continua de contracubierta a portada** (petición del responsable):
  schloss con Laura en la ventana (contracubierta), gato negro cruzando el lomo sobre un muro, Carmilla en el bosque con la
  capilla de los Karnstein y la luna (portada), donde va el camafeo. 2 ilustraciones + 3 ediciones con máscara (OpenAI),
  `ilustraciones/cubierta_d/`; script `cubierta/cubierta_d.py` (escribe el PDF de KDP; C queda descartada).
  Camafeo: 72 mm del canto, 75 mm de la cabeza (plantilla de colocación actualizada). Textos a ≥ 0,5 in de cortes y
  pliegues. 16,445 × 11,417 in, lomo 0,871 in (290 págs.; confirmar con la plantilla de KDP).

- 18-12-2026: cubierta D corregida: cartela completa con su cresta (bajada 85 px para que no entre en la vuelta), luna en
  la contracubierta, cielo libre en la portada (edición de KDP sin camafeo; el de la edición de coleccionista va en ese
  cielo: 74 mm del canto, 93 mm de la cabeza; plantilla de colocación actualizada), unión del lomo rehecha (sin el doble
  de Carmilla ni el castillo fantasma, el gato cruza el lomo), contracubierta limpia (lema, colección, editorial y código
  de barras), rótulos del lomo discretos sobre un velo translúcido. 4 ediciones con máscara de OpenAI.

- 18-12-2026: KDP no detectaba el código de barras (era de 1,28 in, por debajo del mínimo de 1,4 × 0,8 in). Rehecho según
  la ayuda de KDP: caja blanca de 2 × 1,2 in (tamaño sugerido), barras vectoriales en 100 % negro K, ≥ 0,25 in de bordes;
  lectura verificada. Cartela centrada en la cara de la portada (≈ 0,6 in a cada lado; antes 0,13 in al canto).

- 18-12-2026: **precio aprobado**: 59,95 € · 64,99 $ · 49,99 £ (impresión 25,53 €; regalía ≈ 9 € en .es).

## Hecho (11-12-2026)
- Traducciones de «El familiar» (≈ 15.000 palabras) y «El juez Harbottle» (≈ 13.000) con tres pasadas y revisión
  independiente (skill revision-traduccion): ambas «aptas con correcciones», correcciones aplicadas; informes en
  `notas_traduccion/`. Prólogo de Hesselius a *Carmilla* traducido.
- 30 imágenes de OpenAI (`ilustraciones/libro/`, prompts en PROMPTS.md; versiones de imprenta ampliadas en
  `ilustraciones/imprenta/`): ficha de personajes, 17 láminas (una doble), 4 emblemas, 4 cabeceras, 16 capitulares
  historiadas (4 hojas), guardas y viñeta de contracubierta.
- Interior: capitulares de tres líneas con el texto alrededor, cabecera ilustrada en cada capítulo, «desangrado» del color
  en *Carmilla*, guardas impresas, lista de ilustraciones, apéndice con el grabado de Friston (1872), canto impreso,
  viudas y huérfanas controladas, total par.
- Cubierta: rótulo propio del título, viñeta en la contracubierta, lomo recalculado para 296 págs. (PROVISIONAL).

## Hecho (anterior)
- Interior: `scripts/maquetar_iluminada.py` + `plantillas/iluminada.typ`; *Té verde* y *Carmilla* maquetados (164 págs.
  provisionales), con fichas de expediente, portadillas, capitulares, titulillos, pestañas en el canto e índice.
- Cubierta de tapa dura PROVISIONAL (lomo estimado para 234 págs.): orla de estampa popular y óvalo impreso con el
  retrato de Mircalla donde va el camafeo (centro a 85 mm del canto y 118 mm de la cabeza).
- Coleccionista: camafeos, carta del general, amuletos, plantilla de colocación, sello de la casa vectorizado.

## Pendiente
- Decidir propuestas de las revisiones (le/lo, «en verdad», «corre como un farolero», notas sobre *Twofold* e *impassability*).
- Extensión: 296 págs. (más de lo previsto): coste de impresión ≈ 22-26 €; valorar capítulos seguidos o cuerpo 11,5 pt.
- Prólogo firmado (CONSULTA), láminas interiores (≈ 25-30 imágenes, número a aprobar), recalcular lomo y pedir la
  plantilla de KDP con el número final de páginas, prueba impresa en color.

## 22-12-2026 · Caja propuesta por el responsable: «Caja Bacus» (Publiregalo)
- Ficha (publiregalo.net, ref. 54531): «Caja plegable de cartón de 900 gr forrado. Con cierre magnético»; **8 × 30,7 × 27,2 cm**
  (medidas exteriores, sin las interiores); en blanco y **negro**; 3,69 € con IVA (oferta, antes 7,69 €); pedido mínimo 1;
  admite marcaje (presupuesto aparte); envío gratis desde 199 € + IVA.
- Libro cerrado (7 × 10 in en tapa dura de KDP): ≈ 18,4 × 26,0 cm y ≈ 2,2 cm de grueso (lomo 0,871 in), ≈ 3 cm con el camafeo y
  los esquineros.
- **Encaje**: el largo es justo (≈ 26,8 cm útiles para 26,0: unos 4 mm por lado, bien); sobran ≈ 11-12 cm de ancho y ≈ 4,5 cm de
  alto. La carta (20 × 14,5) y el amuleto (20 × 14) caben planos sobre el libro o en el hueco lateral si se doblan.
- **Conclusión del Editor Jefe**: vale, con un **inserto** (cama de cartón negro o espuma con el hueco del libro y un
  compartimento lateral para la carta, el amuleto y la bolsita) para que el libro no se mueva; la pegatina dorada de 70 mm
  cabe de sobra en la tapa. Antes de comprar en cantidad: pedir **una unidad de muestra** y confirmar las medidas interiores
  y cuál de las tres es la altura (8 cm, por la forma de la caja).


## 23-12-2026 · Contenido A+ de Amazon
- Tapa dura en línea en Amazon con el ASIN **B0HWWL1VSC** (sin ebook). A+ con «Las cinco estancias» en `aplus/`, a todo color
  (paleta `bibliotheca-arcana`). Montado en KDP y enviado a aprobación por Claude el 23-12-2026, a petición del responsable.
