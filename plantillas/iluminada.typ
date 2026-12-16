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
      if r == none or CANTO.get() == none { return }   // sin canto impreso tampoco hay pestañas
      let par = calc.even(here().page())
      // pestaña de 30 mm a sangre en el canto exterior; entra 6 mm en la página para absorber la tolerancia de corte
      place(top + (if par { left } else { right }), dy: s + r.pestana * 1mm, rect(width: 6mm + s, height: 30mm, fill: rgb(r.at("tab", default: r.color))))
    })
  set text(font: "Libertinus Serif", size: 12pt, fill: negro, lang: "es", region: "ES", hyphenate: true, number-type: "old-style")
  set par(justify: true, leading: 0.66em, spacing: 0.66em, first-line-indent: (amount: 1em, all: true))
  set text(costs: (widow: 400%, orphan: 400%, runt: 150%, hyphenation: 120%))
  show heading: it => it.body
  show footnote.entry: set text(size: 8.5pt)
  set footnote.entry(separator: line(length: 25%, stroke: 0.5pt + sepia), gap: 0.6em)
  cuerpo
}

// ── elementos del texto ──
#let separador(c: sepia) = { v(0.66em); align(center, text(size: 10pt, fill: c)[#rombo(c, s: 4pt)#h(8pt)❦#h(8pt)#rombo(c, s: 4pt)]); v(0.66em) }
#let cita(cuerpo) = pad(x: 1em, { set text(size: 11pt); set par(first-line-indent: 0pt, spacing: 0.9em); cuerpo })
#let verso(cuerpo) = pad(left: 2.2em, par(first-line-indent: 0pt, justify: false, text(style: "italic", cuerpo)))
#let centrado(cuerpo) = align(center, par(first-line-indent: 0pt, cuerpo))
#let derecha(cuerpo) = align(right, par(first-line-indent: 0pt, cuerpo))
// inicial elevada (raised cap) del color del relato
#let inicial(letra, resto, c) = par(first-line-indent: 0pt)[#text(font: "Cormorant Garamond", weight: "bold", size: 31pt, fill: c, top-edge: "cap-height")[#letra]#resto]

// ── láminas ──
#let lamina-sangre(ruta, pie: none, c: sepia) = page(margin: 0pt, header: none, footer: none, background: none)[
  #sin-folio()#sin-cabeza()
  #if pie != none [#metadata(pie) <ilus>]
  #image(ruta, width: 100%, height: 100%, fit: "cover")
  #banda-canto(SANG)
  #if pie != none {
    place(bottom + left, dx: 18mm, dy: -18mm, box(fill: white.transparentize(12%), inset: (x: 8pt, y: 5pt),
      text(size: 9.5pt, style: "italic", fill: c, pie)))
  }
]
#let lamina-pegada(ruta, pie: none, ancho: 118mm) = page(fill: papel, margin: 0pt, header: none, footer: none, background: banda-canto(SANG))[
  #sin-folio()#sin-cabeza()
  #if pie != none [#metadata(pie) <ilus>]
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
  #relato-actual.update(r)   // dentro de la página: un update suelto entre páginas crea una página vacía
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
    #place(hide(heading(level: 2, text(fill: c, r.titulo))))
    #text(font: "Cormorant Garamond", size: 40pt, weight: "semibold", fill: c, r.titulo)
    #v(4mm)
    #floron(c)
    #v(12mm)
    #if r.emblema != none { box(width: 92mm, image(r.emblema, width: 92mm)) }
    #v(1fr)
    #text(size: 10.5pt, style: "italic", r.lema)
    #v(10mm)
  ]
]
#let capitulo(num, titulo, c, cab: none, nueva: true) = {
  if nueva {
    pagebreak(weak: true)
    sin-cabeza()
    if cab != none { v(2mm); image(cab, width: 100%); v(6mm) } else { v(28mm) }
  } else { v(9mm, weak: true) }
  block(sticky: true, breakable: false, width: 100%, align(center)[
    #if num != "" { text(size: 9pt, tracking: 0.3em, fill: c)[CAPÍTULO #num] }
    #v(if nueva { 3mm } else { 2mm })
    #place(hide(heading(level: 3, outlined: true, titulo)))
    #align(center, text(font: "Cormorant Garamond", style: "italic", weight: "regular", size: if nueva { 19pt } else { 16pt }, fill: negro, titulo))
    #v(if nueva { 5mm } else { 3mm })
    #floron(c)
    #v(if nueva { 12mm } else { 6mm })
  ])
}

// saltos a página par/impar: la página en blanco que se intercala no lleva folio ni titulillo
// La paridad la ajusta scripts/maquetar_iluminada.py sobre el PDF (paridades()): aquí solo se cambia de página.
#let salto-a(paridad) = pagebreak(weak: true)
// índice
#let indice() = {
  show outline.entry.where(level: 2): it => block(above: 7mm, below: 3mm, width: 100%, { text(font: "Cormorant Garamond", size: 15pt, weight: "semibold", it.body()); h(1fr); text(size: 10pt, it.page()) })
  show outline.entry.where(level: 3): it => pad(left: 6mm, block(spacing: 2.4mm, { text(size: 10pt, style: "italic", it.body()); box(width: 1fr, repeat[#h(2pt).#h(2pt)]); text(size: 10pt, it.page()) }))
  outline(title: none, depth: 3)
}

// ── capitular de tres líneas con el texto alrededor ──
// `palabras`: el primer párrafo partido en palabras (sin la letra inicial). Se busca cuántas caben en tres líneas junto
// a la capitular; el resto sigue como párrafo sin sangría. `fondo`: imagen historiada opcional bajo la letra.
#let capitular(letra, palabras, c, fondo: none) = layout(size => {
  let tres = measure(block(width: size.width, par(first-line-indent: 0pt)[X#linebreak()X#linebreak()X])).height
  let lado = tres + 0.5mm
  let gap = 3.2mm
  let w = size.width - lado - gap
  let une(a) = a.join([ ])
  let cabe(n) = measure(block(width: w, par(justify: true, first-line-indent: 0pt, une(palabras.slice(0, n))))).height <= tres + 1pt
  let k = 1
  while k < palabras.len() and cabe(k + 1) { k += 1 }
  let caja = box(width: lado, height: lado, {
    if fondo != none { place(image(fondo, width: lado, height: lado, fit: "cover")) }
    else { place(rect(width: lado, height: lado, fill: c.lighten(88%))) }
    place(rect(width: lado, height: lado, stroke: 0.75pt + c))
    place(dx: 1.1mm, dy: 1.1mm, rect(width: lado - 2.2mm, height: lado - 2.2mm, stroke: 0.4pt + vela))
    for (x, y) in ((0pt, 0pt), (lado, 0pt), (0pt, lado), (lado, lado)) { place(dx: x - 1.6mm, dy: y - 1.6mm, rombo(c, s: 3.2mm)) }
    place(center + horizon, dy: 0.4mm, text(font: "Cormorant Garamond", weight: "bold", size: lado * 0.86, fill: c,
      top-edge: "cap-height", bottom-edge: "baseline", if fondo != none { box(fill: white.transparentize(15%), inset: 0.6mm, letra) } else { letra }))
  })
  grid(columns: (lado, 1fr), column-gutter: gap, caja,
    par(justify: true, first-line-indent: 0pt, une(palabras.slice(0, k)) + if k < palabras.len() { linebreak(justify: true) }))
  if k < palabras.len() { par(first-line-indent: 0pt, une(palabras.slice(k))) }
})

// ── guardas impresas: patrón de rombos y hojas sobre papel ──
#let guarda(c) = page(margin: 0pt, header: none, footer: none, background: none,
  fill: tiling(size: (16mm, 16mm), {
    place(rect(width: 16mm, height: 16mm, fill: papel))
    place(dx: 8mm - 1.5mm, dy: 8mm - 1.5mm, rombo(c, s: 3mm))
    place(dx: 0mm, dy: 0mm, text(size: 9pt, fill: c.lighten(25%))[❦])
  }))[#sin-folio()#sin-cabeza()]

// ── lista de ilustraciones ──
#let indice-ilustraciones() = context {
  let l = query(<ilus>)
  set par(first-line-indent: 0pt, justify: false)
  for m in l {
    block(spacing: 2.2mm, { text(size: 9.5pt, style: "italic", m.value); box(width: 1fr, repeat[#h(2pt).#h(2pt)]); text(size: 9.5pt, str(counter(page).at(m.location()).first())) })
  }
}

// ── doble página: la imagen se reparte entre una par y la impar siguiente ──
#let lamina-doble(ruta, pie: none, c: sepia) = {
  salto-a("par")
  let W = 7in + SANG
  let H = 10in + 2 * SANG
  page(margin: 0pt, header: none, footer: none, background: none)[
    #sin-folio()#sin-cabeza()
    #if pie != none [#metadata(pie) <ilus>]
    #place(top + left, box(width: W, height: H, clip: true, place(top + left, image(ruta, width: 2 * W, height: H, fit: "cover"))))
    #banda-canto(SANG)
  ]
  page(margin: 0pt, header: none, footer: none, background: none)[
    #sin-folio()#sin-cabeza()
    #place(top + left, box(width: W, height: H, clip: true, place(top + left, dx: -W, image(ruta, width: 2 * W, height: H, fit: "cover"))))
    #banda-canto(SANG)
    #if pie != none { place(bottom + right, dx: -20mm, dy: -18mm, box(fill: white.transparentize(12%), inset: (x: 8pt, y: 5pt), text(size: 9.5pt, style: "italic", fill: c, pie))) }
  ]
}
#let guarda-imagen(ruta) = page(margin: 0pt, header: none, footer: none, background: none)[
  #sin-folio()#sin-cabeza()
  #image(ruta, width: 100%, height: 100%, fit: "cover")
]

// ── portada ilustrada: la orla de estampa popular a sangre, con el título en el centro ──
#let portada-orla(ruta, autor, titulo, subtitulo, ilustrador) = page(margin: 0pt, header: none, footer: none, background: none)[
  #sin-folio()#sin-cabeza()
  #image(ruta, width: 100%, height: 100%, fit: "cover")
  #banda-canto(SANG)
  #let granza = rgb("#8E1B24")
  #let oro = rgb("#A8823A")
  #let fila(y, cuerpo) = place(top + left, dy: SANG + y, box(width: 100%, align(center, cuerpo)))
  #fila(1.62in, text(font: "Cinzel", size: 10pt, tracking: 0.32em, fill: sepia, autor))
  #fila(1.86in, box({
    set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
    let r = [#text(size: 80pt)[#titulo.first()]#text(size: 60pt, tracking: 0.02em)[#titulo.slice(1)]]
    place(move(dx: 1.5pt, dy: 1.5pt, text(fill: oro, r)))
    text(fill: granza, stroke: 0.35pt + negro, r)
  }))
  #fila(2.78in, text(font: "Cormorant Garamond", style: "italic", size: 17pt, fill: negro, subtitulo))
  #fila(3.12in, floron(granza))
  #fila(4.05in, text(size: 10pt, style: "italic", fill: negro)[Ilustraciones de])
  #fila(4.27in, text(font: "Cinzel", size: 10.5pt, tracking: 0.22em, fill: negro, ilustrador))
  #fila(4.72in, text(size: 9pt, fill: negro)[Traducción y notas de El Gabinete Negro])
  #fila(5.12in, text(font: "Cinzel", size: 8.5pt, tracking: 0.3em, fill: sepia)[EL GABINETE NEGRO])
]
