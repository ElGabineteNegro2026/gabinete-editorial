// Plantilla del interior de la línea iluminada (color prémium de KDP, tapa dura 7 × 10 in, papel blanco).
// La usa scripts/maquetar_iluminada.py, que genera build/libro.typ con `#import "iluminada.typ": *`.
// Sistema (ESTILO_ILUSTRACION.md): caja ≈ 112 × 192 mm, Libertinus 12/15,5, sangría de 1 cuadratín sin espacio entre
// párrafos, texto en negro puro, color solo en ornamentos; un color por relato; pestaña de color en el canto.

#let negro  = cmyk(0%, 0%, 0%, 100%)
#let papel  = rgb("#F5EFE3")
#let sepia  = rgb("#5B4636")
#let vela   = rgb("#C99A3A")
#let SANG = 0.125in   // sangrado (se pone a 0 sin láminas a sangre)

#let rombo(c, s: 5pt) = box(baseline: -0.5pt, polygon(fill: c, (0pt, s/2), (s/2, 0pt), (s, s/2), (s/2, s)))
#let filete(w, c) = align(center, box(width: w, grid(columns: (1fr, auto, 1fr), column-gutter: 5pt, align: horizon,
  line(length: 100%, stroke: 0.75pt + c), rombo(c, s: 6pt), line(length: 100%, stroke: 0.75pt + c))))
#let floron(c, w: 18mm) = align(center, box(grid(columns: 5, column-gutter: 4pt, align: horizon,
  line(length: w, stroke: 0.75pt + c), rombo(c, s: 4pt), text(size: 13pt, fill: c)[❦], rombo(c, s: 4pt),
  line(length: w, stroke: 0.75pt + c))))

// estado del relato en curso: (titulo, color, pestaña en mm) o none
#let relato-actual = state("relato", none)
// páginas sin titulillo ni pestaña (aperturas, láminas, preliminares)
#let marca-sin-cabeza = metadata("sin-cabeza")
#let sin-cabeza() = [#marca-sin-cabeza <sin-cabeza>]
#let marca-sin-folio = metadata("sin-folio")
#let sin-folio() = [#marca-sin-folio <sin-folio>]
#let en-esta(etiqueta) = query(etiqueta).any(m => m.location().page() == here().page())

#let CANTO = state("canto", none)
// banda de color a sangre en el canto exterior de TODAS las páginas: con el libro cerrado, el canto se ve teñido
#let banda-canto(s) = context {
  let c = CANTO.get()
  if c == none { return }
  let par = calc.even(here().page())
  place(top + (if par { left } else { right }), rect(width: c.ancho * 1mm + s, height: 100%, fill: rgb(c.color)))
}
#let libro(titulo: "", sangrado: true, canto: none, cuerpo) = {
  let s = if sangrado { SANG } else { 0pt }
  CANTO.update(canto)
  set document(title: titulo)
  set page(width: 7in + s, height: 10in + 2 * s,
    margin: (inside: 24mm, outside: 42mm + s, top: 24mm + s, bottom: 38mm + s),
    header-ascent: 9mm, footer-descent: 12mm,
    header: context {
      let r = relato-actual.get()
      if r == none or en-esta(<sin-cabeza>) { return }
      let par = calc.even(here().page())
      if par { align(left, text(size: 8pt, tracking: 0.08em, fill: sepia, smallcaps[Carmilla y los casos del doctor Hesselius])) }
      else { align(right, text(size: 8pt, tracking: 0.08em, fill: rgb(r.color), smallcaps(r.titulo))) }
    },
    footer: context {
      if en-esta(<sin-folio>) { return }
      let r = relato-actual.get()
      let c = if r == none { sepia } else { rgb(r.color) }
      align(center, text(size: 9pt, fill: negro)[#rombo(c, s: 4.5pt)#h(6pt)#counter(page).display()#h(6pt)#rombo(c, s: 4.5pt)])
    },
    background: context {
      banda-canto(s)
      let r = relato-actual.get()
      if r == none { return }
      let par = calc.even(here().page())
      // pestaña de 30 mm a sangre en el canto exterior; entra 6 mm en la página para absorber la tolerancia de corte
      place(top + (if par { left } else { right }), dy: s + r.pestana * 1mm, rect(width: 6mm + s, height: 30mm, fill: rgb(r.color)))
    })
  set text(font: "Libertinus Serif", size: 12pt, fill: negro, lang: "es", region: "ES", hyphenate: true, number-type: "old-style")
  set par(justify: true, leading: 0.66em, spacing: 0.66em, first-line-indent: (amount: 1em, all: true))
  show heading: it => it.body
  cuerpo
}

// ── elementos del texto ──
#let separador(c: sepia) = { v(0.66em); align(center, text(size: 10pt, fill: c)[#rombo(c, s: 4pt)#h(8pt)❦#h(8pt)#rombo(c, s: 4pt)]); v(0.66em) }
#let cita(cuerpo) = pad(x: 1em, { set text(size: 11pt); set par(first-line-indent: 0pt, spacing: 0.9em); cuerpo })
#let centrado(cuerpo) = align(center, par(first-line-indent: 0pt, cuerpo))
#let derecha(cuerpo) = align(right, par(first-line-indent: 0pt, cuerpo))
// inicial elevada (raised cap) del color del relato
#let inicial(letra, resto, c) = par(first-line-indent: 0pt)[#text(font: "Cormorant Garamond", weight: "bold", size: 31pt, fill: c, top-edge: "cap-height")[#letra]#resto]

// ── láminas ──
#let lamina-sangre(ruta, pie: none, c: sepia) = page(margin: 0pt, header: none, footer: none, background: none)[
  #sin-folio()#sin-cabeza()
  #image(ruta, width: 100%, height: 100%, fit: "cover")
  #banda-canto(SANG)
  #if pie != none {
    place(bottom + left, dx: 18mm, dy: -18mm, box(fill: white.transparentize(12%), inset: (x: 8pt, y: 5pt),
      text(size: 9.5pt, style: "italic", fill: c, pie)))
  }
]
#let lamina-pegada(ruta, pie: none, ancho: 118mm) = page(fill: papel, margin: 0pt, header: none, footer: none, background: banda-canto(SANG))[
  #sin-folio()#sin-cabeza()
  #place(center + horizon, dy: -6mm, box(stroke: 0.75pt + sepia, inset: 3mm, fill: white, image(ruta, width: ancho)))
  #if pie != none { place(bottom + center, dy: -22mm, box(width: 120mm, align(center, text(size: 9.5pt, style: "italic", fill: sepia, pie)))) }
]
#let hueco-lamina(descripcion, c: sepia) = page(header: none, footer: none, background: banda-canto(SANG))[
  #sin-folio()#sin-cabeza()
  #align(center + horizon, box(width: 100%, height: 80%, stroke: (paint: c, thickness: 0.75pt, dash: "dashed"), inset: 10mm,
    align(center + horizon, text(size: 10pt, style: "italic", fill: c)[Lámina pendiente: #descripcion])))
]
#let vineta(ruta, pie: none, ancho: 70mm) = {
  v(0.66em); align(center, image(ruta, width: ancho))
  if pie != none { align(center, text(size: 9pt, style: "italic", fill: sepia, pie)) }
  v(0.66em)
}

// ── aperturas ──
#let ficha-expediente(r) = page(fill: papel)[
  #sin-cabeza()#sin-folio()
  #set par(first-line-indent: 0pt, justify: false)
  #v(14mm)
  #box(width: 100%, stroke: (top: 0.75pt + sepia, bottom: 0.75pt + sepia), inset: (y: 4mm), {
    set text(font: "Cormorant Garamond", fill: sepia)
    grid(columns: (1fr, auto), align(left, text(size: 8.5pt, tracking: 0.16em)[ARCHIVO DEL DR. MARTIN HESSELIUS]),
      align(right, text(size: 8.5pt, tracking: 0.16em)[EXPEDIENTE N.º #r.expediente]))
  })
  #v(8mm)
  #set text(fill: sepia)
  #grid(columns: (32mm, 1fr), row-gutter: 5mm,
    text(size: 9pt, tracking: 0.12em)[CASO], text(style: "italic", r.caso),
    text(size: 9pt, tracking: 0.12em)[LUGAR], r.lugar,
    text(size: 9pt, tracking: 0.12em)[SÍNTOMAS], r.sintomas,
    text(size: 9pt, tracking: 0.12em)[ORIGINAL], text(style: "italic", r.original),
  )
  #v(10mm)
  #filete(40mm, sepia)
  #v(1fr)
  #align(right, text(size: 8pt, style: "italic")[Ficha de archivo: recreación editorial de El Gabinete Negro.])
]
#let portadilla-relato(r) = page(header: none)[
  #sin-cabeza()#sin-folio()
  #set par(first-line-indent: 0pt)
  #let c = rgb(r.color)
  #v(22mm)
  #align(center)[
    #text(size: 9pt, tracking: 0.3em, fill: c)[EXPEDIENTE N.º #r.expediente]
    #v(5mm)
    #heading(level: 2, text(font: "Cormorant Garamond", size: 40pt, weight: "semibold", fill: c, r.titulo))
    #v(4mm)
    #floron(c)
    #v(12mm)
    #if r.emblema != none { box(width: 92mm, image(r.emblema, width: 92mm)) }
    #v(1fr)
    #text(size: 10.5pt, style: "italic", r.lema)
    #v(10mm)
  ]
]
#let capitulo(num, titulo, c) = {
  pagebreak(weak: true)
  sin-cabeza()
  v(28mm)
  align(center)[
    #if num != "" { text(size: 9pt, tracking: 0.3em, fill: c)[CAPÍTULO #num] } else { text(size: 9pt, tracking: 0.3em, fill: c)[PRÓLOGO] }
    #v(3mm)
    #heading(level: 3, outlined: true, text(font: "Cormorant Garamond", style: "italic", weight: "regular", size: 19pt, fill: negro, titulo))
    #v(5mm)
    #floron(c)
  ]
  v(12mm)
}

// saltos a página par/impar: la página en blanco que se intercala no lleva folio ni titulillo
#let salto-a(paridad) = {
  pagebreak(weak: true)
  context {
    let p = here().page()
    if (paridad == "par" and calc.odd(p)) or (paridad == "impar" and calc.even(p)) {
      sin-folio(); sin-cabeza(); pagebreak()
    }
  }
}
// índice
#let indice() = {
  show outline.entry.where(level: 2): it => { v(6mm); text(font: "Cormorant Garamond", size: 15pt, weight: "semibold", link(it.element.location(), it.body())); h(1fr); text(size: 10pt, it.page()) }
  show outline.entry.where(level: 3): it => pad(left: 6mm, block(spacing: 2.4mm, { link(it.element.location(), text(size: 10pt, style: "italic", it.body())); box(width: 1fr, repeat[#h(2pt).#h(2pt)]); text(size: 10pt, it.page()) }))
  outline(title: none, depth: 3)
}
