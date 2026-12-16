
#let W = 16.44500in
#let H = 11.41700in
#set page(width: W, height: H, margin: 0pt, background: image("_c/papel.jpg", width: W, height: H))
#set text(lang: "es")
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let s = 0.00604in
// ── paneles ilustrados ──
#place(top + left, dx: 0.95850in, dy: 1.07012in, image("_c/C_contra.png", width: 6.18450in))
#place(top + left, dx: 9.30200in, dy: 1.07012in, image("_c/C_portada.png", width: 6.18450in))

// ── PORTADA: título en la cartela (interior ≈ 270-730 × 140-265 px; centro 500, 203) ──
#let cx = 9.30200in + 500 * s
#let cy = 1.07012in + 214 * s
#place(top + left, dx: cx - 1.6in, dy: cy - 0.33in, box(width: 3.2in, height: 0.66in, align(center + horizon, {
  text(font: "Cinzel", size: 7pt, tracking: 0.3em, fill: sepia)[J. SHERIDAN LE FANU]
  v(-1.2mm)
  box({
    set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
    let r = [#text(size: 42pt)[C]#text(size: 32pt, tracking: 0.02em)[armilla]]
    place(move(dx: 1.1pt, dy: 1.1pt, text(fill: rgb("#C99A3A"), r)))
    text(fill: granza, stroke: 0.3pt + tinta, r)
  })
  v(-0.8mm)
  text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: tinta)[y los casos del doctor Hesselius]
})))

// ── PORTADA: camafeo en el lugar de la luna (centro 512, 574 px) ──
#let mx = 9.30200in + 512 * s
#let my = 1.07012in + 574 * s
#place(top + left, dx: mx - 24mm, dy: my - 30mm, ellipse(width: 48mm, height: 60mm, fill: rgb(40, 14, 18), stroke: 1.2pt + rgb("#A8823A")))
#place(top + left, dx: mx - 21.5mm, dy: my - 27mm, ellipse(width: 43mm, height: 54mm, stroke: 0.8pt + rgb("#A8823A")))
#place(top + left, dx: mx - 15.5mm, dy: my - 20.5mm, image("_c/camafeo.png", width: 31mm, height: 41mm))

// ── CONTRACUBIERTA: panel vacío (interior seguro ≈ 165-845 × 1118-1392 px) ──
#let bx = 0.95850in + 172 * s
#let by = 1.07012in + 1122 * s
#let bw = 666 * s
#let bh = 266 * s
#place(top + left, dx: bx, dy: by, box(width: bw, {
  set par(justify: true, leading: 0.48em, spacing: 0.55em, first-line-indent: 0pt)
  set text(font: "Libertinus Serif", size: 8.8pt, fill: tinta, hyphenate: true)
  align(center, text(font: "Cinzel", size: 7.2pt, tracking: 0.14em, fill: granza)[UNA INVITADA LLEGA AL SCHLOSS UNA NOCHE DE LUNA])
  [En un castillo de Estiria, una muchacha recibe a una invitada que llega tras un accidente de carruaje: bella, lánguida,
  imprevisible… y demasiado parecida a un retrato pintado en 1698. _Carmilla_ (1872), veinticinco años antes que
  _Drácula_, junto a los casos del doctor Hesselius. Ilustraciones de Kazimir Vóronov.]
}))
#place(top + left, dx: bx, dy: by + bh - 0.42in, box(width: bw - 1.55in, {
  set par(first-line-indent: 0pt, leading: 0.5em)
  text(font: "Cormorant Garamond", style: "italic", size: 10.5pt, fill: granza)[Hay libros que merecen ser custodiados.]
  linebreak()
  text(font: "Cinzel", size: 6.8pt, tracking: 0.12em, fill: sepia)[BIBLIOTHECA ARCANA · I]
}))
// código de barras propio (EAN-13 del ISBN) en una etiqueta clara, abajo a la derecha del panel
#let lw2 = 1.45in
#let lh2 = 0.78in
#let ex = bx + bw - lw2
#let ey = by + bh - lh2
#place(top + left, dx: ex, dy: ey, rect(width: lw2, height: lh2, fill: rgb("#FBF8F1"), stroke: 0.6pt + sepia, radius: 0.6mm))
#place(top + left, dx: ex, dy: ey + 0.05in, box(width: lw2, align(center, text(font: "Libertinus Serif", size: 7pt, fill: black)[ISBN 9798152362671])))
#let bcw = 1.25in
#place(top + left, dx: ex + (lw2 - bcw) / 2, dy: ey + 0.17in, image("isbn_ean13.svg", width: bcw))
#let dig(x, t) = place(top + left, dx: ex + (lw2 - bcw) / 2 + x * bcw / 117 - 0.5in, dy: ey + 0.17in + 41 * bcw / 117, box(width: 1in, align(center, text(font: "Libertinus Serif", size: 7pt, tracking: 0.06em, fill: black, t))))
#dig(6, [9])
#dig(35, [798152])
#dig(72, [362671])

// ── LOMO ──
#let xl = 7.78700in
#let lw = 0.87100in
#let V = 0.70850in
#let c(y, cuerpo) = place(top + left, dx: xl, dy: V + y, box(width: lw, align(center, cuerpo)))
#for y in (0.28in, 9.72in) {
  place(top + left, dx: xl + 0.07in, dy: V + y, line(length: lw - 0.14in, stroke: 1.2pt + granza))
  place(top + left, dx: xl + 0.07in, dy: V + y + 1.6mm, line(length: lw - 0.14in, stroke: 0.6pt + granza))
}
#c(0.45in, image("_c/m_luna_granza.png", width: lw * 0.5))
#place(top + left, dx: xl + 0.12in, dy: V + 1.2in, rect(width: lw - 0.24in, height: 4.6in, stroke: 0.9pt + granza))
#place(top + left, dx: xl + 0.155in, dy: V + 1.235in, rect(width: lw - 0.31in, height: 4.53in, stroke: 0.5pt + granza))
#place(top + left, dx: xl, dy: V + 1.2in, box(width: lw, height: 4.6in, align(center + horizon,
  rotate(90deg, reflow: true, {
    text(font: "Cinzel", weight: "bold", size: 17pt, tracking: 0.12em, fill: granza)[CARMILLA]
    h(10pt); text(size: 9pt, fill: sepia)[·]; h(10pt)
    text(font: "Cinzel", size: 9pt, tracking: 0.1em, fill: tinta)[J. S. LE FANU]
  }))))
#c(6.05in, image("_c/m_llave_granza.png", width: lw * 0.36))
#c(6.75in, image("_c/m_polilla_granza.png", width: lw * 0.5))
#c(7.85in, text(font: "Cinzel", size: 7pt, tracking: 0.05em, fill: granza)[BIBLIOTHECA\ ARCANA])
#c(8.2in, text(font: "Cinzel", weight: "bold", size: 12pt, fill: granza)[I])
#c(8.62in, image("_c/sello_granza.svg", width: lw * 0.72))
