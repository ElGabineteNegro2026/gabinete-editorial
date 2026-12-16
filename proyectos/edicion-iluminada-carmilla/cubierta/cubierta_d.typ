
#set page(width: 16.44500in, height: 11.41700in, margin: 0pt)
#set text(lang: "es")
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let papel = rgb("#F3E7CF")
#place(top + left, image("_d/panorama.jpg", width: 16.44500in, height: 11.41700in))

// ── PORTADA: título en la cartela (interior en blanco ≈ x 1555-2020, y 140-280 px del panorama) ──
#place(top + left, dx: 13.29137in - 1.55in, dy: 1.57682in - 0.36in, box(width: 3.1in, height: 0.72in, align(center + horizon, {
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

// ── PORTADA: camafeo en el lugar de la luna ──
#let mx = 12.89716in
#let my = 3.65940in
#place(top + left, dx: mx - 27.5mm, dy: my - 33mm, ellipse(width: 55mm, height: 66mm, fill: rgb(214, 206, 186), stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 24mm, dy: my - 30mm, ellipse(width: 48mm, height: 60mm, fill: rgb(40, 14, 18), stroke: 1.2pt + rgb("#A8823A")))
#place(top + left, dx: mx - 21.5mm, dy: my - 27mm, ellipse(width: 43mm, height: 54mm, stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 15.5mm, dy: my - 20.5mm, image("_d/camafeo.png", width: 31mm, height: 41mm))

// ── LOMO: tejuelos de papel con filete granza (el gato queda a la vista entre ellos) ──
#let xl = 7.78700in
#let lw = 0.87100in
#let V = 0.70850in
#let tejuelo(y, h, cuerpo) = {
  place(top + left, dx: xl + 0.08in, dy: V + y, rect(width: lw - 0.16in, height: h, fill: papel, stroke: 0.9pt + granza, radius: 0.5mm))
  place(top + left, dx: xl + 0.115in, dy: V + y + 0.035in, rect(width: lw - 0.23in, height: h - 0.07in, stroke: 0.4pt + granza))
  place(top + left, dx: xl, dy: V + y, box(width: lw, height: h, align(center + horizon, cuerpo)))
}
#tejuelo(0.55in, 4.1in, rotate(90deg, reflow: true, {
  text(font: "Cinzel", weight: "bold", size: 16pt, tracking: 0.12em, fill: granza)[CARMILLA]
  h(9pt); text(size: 9pt, fill: sepia)[·]; h(9pt)
  text(font: "Cinzel", size: 8.5pt, tracking: 0.1em, fill: tinta)[J. S. LE FANU]
}))
#tejuelo(8.55in, 0.95in, {
  set par(leading: 0.35em)
  text(font: "Cinzel", size: 6.6pt, tracking: 0.04em, fill: granza)[BIBLIOTHECA\ ARCANA]
  linebreak()
  text(font: "Cinzel", weight: "bold", size: 12pt, fill: granza)[I]
})

// ── CONTRACUBIERTA: etiqueta de papel sobre la pradera, con sinopsis y código de barras ──
#let bx = 1.60075in
#let by = 8.05850in
#let bw = 4.9in
#let bh = 2.15in
#place(top + left, dx: bx, dy: by, rect(width: bw, height: bh, fill: rgb(243, 231, 207, 235), stroke: 1.1pt + granza, radius: 0.8mm))
#place(top + left, dx: bx + 0.06in, dy: by + 0.06in, rect(width: bw - 0.12in, height: bh - 0.12in, stroke: 0.45pt + granza))
#place(top + left, dx: bx + 0.22in, dy: by + 0.2in, box(width: bw - 0.44in, {
  set par(justify: true, leading: 0.5em, spacing: 0.6em, first-line-indent: 0pt)
  set text(font: "Libertinus Serif", size: 9pt, fill: tinta, hyphenate: true)
  align(center, text(font: "Cinzel", size: 7.4pt, tracking: 0.14em, fill: granza)[UNA INVITADA LLEGA AL SCHLOSS UNA NOCHE DE LUNA])
  [En un castillo de Estiria, una muchacha recibe a una invitada que llega tras un accidente de carruaje: bella, lánguida,
  imprevisible… y demasiado parecida a un retrato pintado en 1698. _Carmilla_ (1872), veinticinco años antes que _Drácula_,
  junto a los casos del doctor Hesselius, en traducción de la casa y con ilustraciones de Kazimir Vóronov.]
}))
#place(top + left, dx: bx + 0.22in, dy: by + bh - 0.6in, box(width: bw - 2.0in, {
  set par(first-line-indent: 0pt, leading: 0.5em)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: granza)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 6.8pt, tracking: 0.12em, fill: sepia)[BIBLIOTHECA ARCANA · I · EL GABINETE NEGRO]
}))
// código de barras propio (EAN-13 del ISBN)
#let lw2 = 1.5in
#let lh2 = 0.8in
#let ex = bx + bw - lw2 - 0.18in
#let ey = by + bh - lh2 - 0.16in
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: rgb("#FBF8F1"), stroke: 0.5pt + sepia, radius: 0.5mm))
#place(top + left, dx: ex, dy: ey + 0.05in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 7pt, fill: black)[ISBN 9798152362671])))
#let bcw = 1.28in
#place(top + left, dx: ex + (lw2 - bcw) / 2, dy: ey + 0.17in, image("isbn_ean13.svg", width: bcw))
#let dig(x, t) = place(top + left, dx: ex + (lw2 - bcw) / 2 + x * bcw / 117 - 0.5in, dy: ey + 0.17in + 41 * bcw / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 7pt, tracking: 0.06em, fill: black, t))))
#dig(6, [9])
#dig(35, [798152])
#dig(72, [362671])
