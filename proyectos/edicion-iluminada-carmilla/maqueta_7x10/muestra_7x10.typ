// Maqueta de muestra · «Carmilla y los casos del doctor Hesselius» · edición iluminada
// 7 × 10 in, KDP tapa dura color prémium (papel blanco). Muestra sin sangrado; la versión de imprenta lleva 0,125 in.
// Sistema: caja 112 × 192 mm, Libertinus 12/15,5, sangría 1 cuadratín, texto en negro puro, color solo en ornamentos.

#let negro   = cmyk(0%, 0%, 0%, 100%)
#let papel   = rgb("#F5EFE3")
#let granza  = rgb("#8E1B24")   // Carmilla
#let luna    = rgb("#7C8FA6")
#let vela    = rgb("#C99A3A")
#let verdin  = rgb("#4F7A6E")   // Té verde
#let sepia   = rgb("#5B4636")   // expediente Hesselius
#let W = 7in
#let H = 10in

#set page(width: W, height: H, fill: white)
#set text(font: "Libertinus Serif", size: 12pt, fill: negro, lang: "es", hyphenate: true, number-type: "old-style")
#set par(justify: true, leading: 0.66em, spacing: 0.66em, first-line-indent: (amount: 1em, all: true))

// márgenes: interior 24 · cabeza 24 · exterior 42 · pie 38 mm
#let m-par   = (left: 42mm, right: 24mm, top: 24mm, bottom: 38mm)
#let m-impar = (left: 24mm, right: 42mm, top: 24mm, bottom: 38mm)

#let rombo(c, s: 5pt) = box(baseline: -0.5pt, polygon(fill: c, (0pt, s/2), (s/2, 0pt), (s, s/2), (s/2, s)))
#let filete(w, c) = align(center, box(width: w, grid(columns: (1fr, auto, 1fr), column-gutter: 5pt, align: horizon,
  line(length: 100%, stroke: 0.75pt + c), rombo(c, s: 6pt), line(length: 100%, stroke: 0.75pt + c))))
// florón: rosa estilizada con espinas (rombos) entre filetes
#let floron(c) = align(center, box(grid(columns: 5, column-gutter: 4pt, align: horizon,
  line(length: 18mm, stroke: 0.75pt + c), rombo(c, s: 4pt), text(font: "Libertinus Serif", size: 13pt, fill: c)[❦], rombo(c, s: 4pt),
  line(length: 18mm, stroke: 0.75pt + c))))

// titulillos y folio
#let cabeza-par = text(size: 8pt, tracking: 0.08em, fill: sepia, smallcaps[Carmilla y los casos del doctor Hesselius])
#let folio(n, c) = text(size: 9pt, fill: negro)[#rombo(c, s: 4.5pt)#h(6pt)#n#h(6pt)#rombo(c, s: 4.5pt)]
// pestaña de canto: banda de color en el borde exterior, a una altura distinta por relato
#let pestana(lado, c, y) = place(top + lado, dy: y, rect(width: 5mm, height: 30mm, fill: c))

#let pagina-texto(paridad, relato, c, y-pest, n, cuerpo) = page(
  margin: if paridad == "par" { m-par } else { m-impar },
  header: align(if paridad == "par" { left } else { right },
    if paridad == "par" { cabeza-par } else { text(size: 8pt, tracking: 0.08em, fill: c, smallcaps(relato)) }),
  header-ascent: 9mm,
  footer: align(center, folio(n, c)), footer-descent: 12mm,
  background: pestana(if paridad == "par" { left } else { right }, c, y-pest),
  cuerpo)

// ───────────── 1 · Frontispicio (par): lámina «pegada» sobre papel ─────────────
#page(margin: 0pt, fill: papel)[
  #place(center + horizon, dy: -6mm, box(stroke: 0.75pt + sepia, inset: 3mm, fill: white,
    image("../ilustraciones/maqueta/01_retrato_mircalla.jpg", width: 118mm)))
  #place(bottom + center, dy: -20mm, box(width: 120mm, align(center, text(size: 9.5pt, style: "italic", fill: sepia)[
    El retrato de Mircalla, condesa Karnstein, fechado en 1698, recién limpiado por el restaurador.])))
]

// ───────────── 2 · Portada (impar) ─────────────
#page(margin: m-impar)[
  #set par(first-line-indent: 0pt)
  #v(14mm)
  #align(center)[
    #text(font: "Cinzel", size: 9pt, tracking: 0.32em, fill: sepia)[J. SHERIDAN LE FANU]
    #v(12mm)
    #text(font: "Cormorant Garamond", size: 54pt, weight: "semibold", fill: granza)[Carmilla]
    #v(-4mm)
    #text(font: "Cormorant Garamond", style: "italic", size: 17pt)[y los casos del doctor Hesselius]
    #v(8mm)
    #floron(granza)
    #v(8mm)
    #v(1fr)
    #text(size: 10pt, style: "italic")[Ilustraciones de]\
    #text(font: "Cinzel", size: 10.5pt, tracking: 0.2em)[KAZIMIR VÓRONOV]
    #v(10mm)
    #text(size: 9pt)[Traducción y notas de la casa]
    #v(12mm)
    #text(font: "Cinzel", size: 9pt, tracking: 0.3em, fill: sepia)[EL GABINETE NEGRO]
    #v(4mm)
  ]
]

// ───────────── 3 · Ficha del expediente (par): documento sobre textura ─────────────
#page(margin: m-par, fill: papel)[
  #set par(first-line-indent: 0pt, justify: false)
  #v(10mm)
  #box(width: 100%, stroke: (top: 0.75pt + sepia, bottom: 0.75pt + sepia), inset: (y: 4mm), {
    set text(font: "Cormorant Garamond", fill: sepia)
    grid(columns: (1fr, auto), align(left, text(size: 8.5pt, tracking: 0.16em)[ARCHIVO DEL DR. MARTIN HESSELIUS]),
      align(right, text(size: 8.5pt, tracking: 0.16em)[EXPEDIENTE N.º V]))
  })
  #v(8mm)
  #set text(fill: sepia)
  #grid(columns: (32mm, 1fr), row-gutter: 5mm,
    text(size: 9pt, tracking: 0.12em)[CASO], text(style: "italic")[Laura, hija de un antiguo oficial austríaco],
    text(size: 9pt, tracking: 0.12em)[LUGAR], [Un _schloss_ en el bosque de Estiria],
    text(size: 9pt, tracking: 0.12em)[FECHA], [Relato escrito unos ocho años después de los hechos],
    text(size: 9pt, tracking: 0.12em)[SÍNTOMAS], [Languidez, sueños de una visitante nocturna, dos punzadas en el pecho],
    text(size: 9pt, tracking: 0.12em)[REFERENCIAS], [Véase el ensayo del doctor sobre «los extraños asuntos que ilumina el manuscrito»],
  )
  #v(10mm)
  #filete(40mm, sepia)
  #v(8mm)
  #text(size: 10.5pt, style: "italic")[Nota del secretario. — Publico la narración tal como la dejó la propia dama, sin añadir una palabra. Ella ignoraba que el doctor la conservaba en su archivo, y murió antes de saberlo.]
  #v(1fr)
  #align(right, text(size: 8pt, style: "italic")[Recreación editorial de El Gabinete Negro.])
]

// ───────────── 4 · Apertura del capítulo I (impar) ─────────────
#page(margin: m-impar, footer: align(center, folio(13, granza)), footer-descent: 12mm,
  background: pestana(right, granza, 40mm))[
  #set par(first-line-indent: 0pt)
  #v(30mm)
  #align(center)[
    #text(size: 9pt, tracking: 0.3em, fill: granza)[CAPÍTULO I]
    #v(3mm)
    #text(font: "Cormorant Garamond", style: "italic", size: 20pt)[El comienzo del horror]
    #v(5mm)
    #floron(granza)
  ]
  #v(12mm)
  // capitular de 4 líneas: letra en granza dentro de un recuadro con esquinas de oro de vela
  #grid(columns: (15.5mm, 1fr), column-gutter: 3mm,
    box(width: 15.5mm, height: 15mm, stroke: 0.75pt + vela, inset: 0pt, {
      place(top + left, dx: 1.2mm, dy: 1.2mm, rect(width: 13.1mm, height: 12.6mm, stroke: 0.4pt + vela))
      place(center + horizon, dy: 0.3mm, text(font: "Cormorant Garamond", size: 42pt, weight: "bold", fill: granza,
        top-edge: "cap-height", bottom-edge: "baseline")[E])
    }),
    par(first-line-indent: 0pt)[#text(tracking: 0.05em, smallcaps[n Estiria, aunque])  no pertenecemos en absoluto a la grandeza, habitamos un castillo, o _schloss_. Una pequeña renta, en esa parte del mundo, da para mucho: ochocientas o novecientas libras anuales hacen #linebreak(justify: true)]
  )
  maravillas. Muy a duras penas nuestros ingresos nos habrían colocado entre los ricos en la patria.

  #set par(first-line-indent: (amount: 1em, all: true))
  #include "p_ap.typ"
]

// ───────────── 5-6 · Doble página: la bestia negra ─────────────
#page(margin: 0pt)[
  #place(top + left, box(width: 2 * W, height: H, clip: true, image("../ilustraciones/maqueta/02_gato_negro.jpg", width: 2 * W, height: H, fit: "cover")))
]
#page(margin: 0pt)[
  #place(top + left, dx: -W, box(width: 2 * W, height: H, clip: true, image("../ilustraciones/maqueta/02_gato_negro.jpg", width: 2 * W, height: H, fit: "cover")))
  #place(bottom + right, dx: -14mm, dy: -14mm, box(fill: white.transparentize(15%), inset: (x: 8pt, y: 5pt),
    text(size: 9.5pt, style: "italic", fill: granza)[«… un animal de un negro fuliginoso parecido a un gato monstruoso.»]))
]

// ───────────── 7 · Página de texto con nota al margen (par) ─────────────
#pagina-texto("par", "Carmilla", granza, 40mm, 18)[
  #place(left + top, dx: -36mm, dy: 108mm, box(width: 28mm, {
    set par(justify: false, first-line-indent: 0pt, leading: 0.5em)
    set text(size: 8.5pt, style: "italic", fill: sepia)
    [Las dos agujas: el síntoma que reaparecerá, años después, en el cuello de Laura y en el de Bertha Rheinfeldt.]
  }))
  #include "p_txt.typ"
]

// ───────────── 8 · Portadilla de «Té verde» (impar): emblema ─────────────
#page(margin: m-impar, fill: rgb(244, 237, 217), background: pestana(right, verdin, 78mm))[
  #set par(first-line-indent: 0pt)
  #v(22mm)
  #align(center)[
    #text(size: 9pt, tracking: 0.3em, fill: verdin)[EXPEDIENTE N.º I]
    #v(5mm)
    #text(font: "Cormorant Garamond", size: 40pt, weight: "semibold", fill: verdin)[Té verde]
    #v(4mm)
    #floron(verdin)
    #v(14mm)
    #box(width: 95mm, image("../ilustraciones/maqueta/03_te_verde.jpg", width: 95mm))
    #v(1fr)
    #text(size: 10.5pt, style: "italic")[El reverendo Jennings no está nunca solo.]
    #v(10mm)
  ]
]
