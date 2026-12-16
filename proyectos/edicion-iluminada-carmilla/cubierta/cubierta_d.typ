
#set page(width: 16.44500in, height: 11.41700in, margin: 0pt)
#set text(lang: "es")
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let papel = rgb("#F3E7CF")
#place(top + left, image("_d/panorama.jpg", width: 16.44500in, height: 11.41700in))

// ── PORTADA: título en la cartela (interior en blanco ≈ x 1555-2020, y 140-280 px del panorama) ──
#place(top + left, dx: 12.85254in - 1.55in, dy: 2.14209in - 0.36in, box(width: 3.1in, height: 0.72in, align(center + horizon, {
  text(font: "Cinzel", size: 7pt, tracking: 0.3em, fill: sepia)[J. SHERIDAN LE FANU]
  v(-1.2mm)
  box({
    set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
    let r = [#text(size: 44pt)[C]#text(size: 33pt, tracking: 0.02em)[armilla]]
    place(move(dx: 1.1pt, dy: 1.1pt, text(fill: rgb("#C99A3A"), r)))
    text(fill: granza, stroke: 0.3pt + tinta, r)
  })
  v(-0.8mm)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: tinta)[y los casos del doctor Hesselius]
})))

// ── PORTADA: el cielo bajo la cartela queda libre; en la edición de coleccionista allí se pega el camafeo ──

// ── LOMO: rótulos discretos, sin cajas opacas (la ilustración se ve entera) ──
#let xl = 7.78700in
#let lw = 0.87100in
#let V = 0.70850in
#let velo(y, h) = place(top + left, dx: xl + 0.1in, dy: V + y, rect(width: lw - 0.2in, height: h, fill: rgb(30, 26, 28, 95), radius: 1.5mm))
#velo(0.5in, 3.6in)
#place(top + left, dx: xl, dy: V + 0.5in, box(width: lw, height: 3.6in, align(center + horizon,
  rotate(90deg, reflow: true, {
    text(font: "Cinzel", weight: "bold", size: 15pt, tracking: 0.14em, fill: papel)[CARMILLA]
    h(9pt); text(size: 8pt, fill: rgb("#D9B26A"))[◆]; h(9pt)
    text(font: "Cinzel", size: 8pt, tracking: 0.12em, fill: papel)[J. S. LE FANU]
  }))))
#velo(8.75in, 0.85in)
#place(top + left, dx: xl, dy: V + 8.75in, box(width: lw, height: 0.85in, align(center + horizon, {
  set par(leading: 0.3em)
  text(font: "Cinzel", size: 6.3pt, tracking: 0.04em, fill: rgb("#D9B26A"))[BIBLIOTHECA\ ARCANA]
  linebreak()
  text(font: "Cinzel", weight: "bold", size: 11pt, fill: papel)[I]
})))

// ── CONTRACUBIERTA: limpia; solo editorial, colección, lema y código de barras, abajo sobre el agua ──
#let bx = 1.20850in
#let by = 8.55850in
#place(top + left, dx: bx - 0.12in, dy: by + 0.12in, rect(width: 3.15in, height: 0.78in, fill: rgb(30, 26, 28, 90), radius: 1.5mm))
#place(top + left, dx: bx, dy: by + 0.22in, box(width: 3.2in, {
  set par(first-line-indent: 0pt, leading: 0.55em)
  text(font: "Cormorant Garamond", style: "italic", size: 13pt, fill: papel)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 7.2pt, tracking: 0.16em, fill: rgb("#D9B26A"))[BIBLIOTHECA ARCANA · I]
  linebreak()
  text(font: "Cinzel", size: 7.2pt, tracking: 0.16em, fill: papel)[EL GABINETE NEGRO]
}))
#let lw2 = 1.5in
#let lh2 = 0.8in
#let ex = 2.70850in - lw2
#let ey = 10.25850in - lh2
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: rgb("#FBF8F1"), radius: 0.6mm))
#place(top + left, dx: ex, dy: ey + 0.05in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 7pt, fill: black)[ISBN 9798152362671])))
#let bcw = 1.28in
#place(top + left, dx: ex + (lw2 - bcw) / 2, dy: ey + 0.17in, image("isbn_ean13.svg", width: bcw))
#let dig(x, t) = place(top + left, dx: ex + (lw2 - bcw) / 2 + x * bcw / 117 - 0.5in, dy: ey + 0.17in + 41 * bcw / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 7pt, tracking: 0.06em, fill: black, t))))
#dig(6, [9])
#dig(35, [798152])
#dig(72, [362671])
