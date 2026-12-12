// PROPUESTA B · «encuadernación en tela»: tela granza con dorados simulados, camafeo central, lomo con nervios.
// Tapa dura KDP 7 × 10 in, color. PROVISIONAL (lomo para 270 págs.; confirmar con la plantilla de KDP).
#let PAG = 270
#let LOMO = (0.189 + 0.00235 * PAG) * 1in
#let V = 0.709in
#let TAPA = 7.0785in
#let BIS = 0.394in
#let W = 2 * V + 2 * TAPA + LOMO
#let H = 10in + 2 * V
#let tinta = rgb("#1E1416")
#let crema = rgb(241, 231, 211)
// dorado simulado: degradado de ocre claro a bronce, como un estampado en oro sobre tela
#let oro = gradient.linear(rgb("#E9CF8A"), rgb("#C39A4A"), rgb("#8E6A2C"), rgb("#D8B66C"), angle: 60deg)
#let oro-liso = rgb("#C39A4A")
#set page(width: W, height: H, margin: 0pt, background: image("tela_granza.jpg", width: W, height: H))
#set text(font: "Libertinus Serif", lang: "es")
#let rombo(c, s: 5pt) = box(baseline: -0.5pt, polygon(fill: c, (0pt, s/2), (s/2, 0pt), (s, s/2), (s/2, s)))

#let x-lomo = V + TAPA
#let x-frente = x-lomo + LOMO
#let x-canto = W - V
#let cara-x = x-frente + BIS            // cara visible de la tapa, sin la bisagra
#let cara-w = TAPA - BIS
#let cx = x-canto - 85mm
#let cy = V + 127mm   // centro de la cara visible (si se elige esta cubierta, actualizar la plantilla de colocación)

// marco dorado de doble filete con florones en las esquinas
#let marco(x, y, w, h) = {
  place(top + left, dx: x, dy: y, rect(width: w, height: h, stroke: 1.6pt + oro-liso))
  place(top + left, dx: x + 2.6mm, dy: y + 2.6mm, rect(width: w - 5.2mm, height: h - 5.2mm, stroke: 0.6pt + oro-liso))
  for (px, py) in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)) {
    place(top + left, dx: px - 4mm, dy: py - 4mm, box(width: 8mm, height: 8mm, align(center + horizon, text(size: 15pt, fill: oro)[❦])))
  }
}

// ── TAPA DELANTERA ──
#marco(cara-x + 0.42in, V + 0.42in, cara-w - 0.84in, 10in - 0.84in)
#let fila(y, cuerpo) = place(top + left, dx: cara-x, dy: V + y, box(width: cara-w, align(center, cuerpo)))
#fila(1.05in, text(font: "Cinzel", size: 10.5pt, tracking: 0.34em, fill: oro)[J. SHERIDAN LE FANU])
#fila(1.30in, box({
  set text(font: "Cormorant Garamond", weight: "bold", top-edge: "cap-height", bottom-edge: "baseline")
  place(move(dx: 1.2pt, dy: 1.4pt, text(fill: rgb(30, 6, 10))[#text(size: 82pt)[C]#text(size: 60pt, tracking: 0.02em)[armilla]]))
  text(fill: oro)[#text(size: 82pt)[C]#text(size: 60pt, tracking: 0.02em)[armilla]]
}))
#fila(2.30in, text(font: "Cormorant Garamond", style: "italic", size: 17.5pt, fill: oro)[y los casos del doctor Hesselius])
#fila(2.62in, box(grid(columns: 5, column-gutter: 5pt, align: horizon,
  line(length: 22mm, stroke: 0.9pt + oro-liso), rombo(oro-liso, s: 5pt), text(size: 14pt, fill: oro)[❦], rombo(oro-liso, s: 5pt), line(length: 22mm, stroke: 0.9pt + oro-liso))))
// camafeo impreso con marco dorado (en la edición de coleccionista, el engaste de bronce va encima)
#place(top + left, dx: cx - 24mm, dy: cy - 30mm, ellipse(width: 48mm, height: 60mm, stroke: 1.6pt + oro-liso))
#place(top + left, dx: cx - 21.5mm, dy: cy - 27mm, ellipse(width: 43mm, height: 54mm, fill: rgb(40, 10, 14), stroke: 0.6pt + oro-liso))
#place(top + left, dx: cx - 15.5mm, dy: cy - 20.5mm, image("../coleccionista/camafeo_mircalla_30x40.png", width: 31mm, height: 41mm))
#for (dx, dy) in ((0mm, -30mm), (0mm, 30mm), (-24mm, 0mm), (24mm, 0mm)) {
  place(top + left, dx: cx + dx - 2.5mm, dy: cy + dy - 2.5mm, rombo(oro-liso, s: 5mm))
}
// pie: florón con luna y rosas, y la línea
#fila(7.75in, text(size: 22pt, fill: oro)[☙#h(8pt)❦#h(8pt)❧])
#fila(8.3in, text(font: "Cinzel", size: 8.5pt, tracking: 0.3em, fill: oro)[EDICIÓN ILUMINADA])
#fila(8.55in, text(font: "Cormorant Garamond", style: "italic", size: 11pt, fill: oro)[ilustraciones de Kazimir Vóronov])

// ── LOMO: cinco nervios y tejuelo ──
#let nervio(y) = {
  place(top + left, dx: x-lomo, dy: y, rect(width: LOMO, height: 2.2mm, fill: gradient.linear(rgb(40, 8, 12), rgb(120, 34, 44), rgb(40, 8, 12), angle: 90deg)))
  place(top + left, dx: x-lomo, dy: y - 0.8mm, line(length: LOMO, stroke: 0.7pt + oro-liso))
  place(top + left, dx: x-lomo, dy: y + 3.0mm, line(length: LOMO, stroke: 0.7pt + oro-liso))
}
#for y in (V + 0.9in, V + 2.2in, V + 6.9in, V + 8.3in, V + 9.25in) { nervio(y) }
// tejuelo negro con el título en vertical
#place(top + left, dx: x-lomo + 1.4mm, dy: V + 2.5in, rect(width: LOMO - 2.8mm, height: 4.1in, fill: rgb(22, 14, 15), stroke: 0.7pt + oro-liso))
#place(top + left, dx: x-lomo, dy: V + 2.5in, box(width: LOMO, height: 4.1in, align(center + horizon,
  rotate(90deg, reflow: true, text(font: "Cinzel", size: 15pt, tracking: 0.14em, fill: oro)[CARMILLA]))))
#place(top + left, dx: x-lomo, dy: V + 1.35in, box(width: LOMO, align(center, text(font: "Cinzel", size: 7pt, tracking: 0.08em, fill: oro)[LE FANU])))
#place(top + left, dx: x-lomo, dy: V + 7.35in, box(width: LOMO, align(center, text(size: 13pt, fill: oro)[❦])))
#place(top + left, dx: x-lomo, dy: V + 8.6in, box(width: LOMO, align(center, text(font: "Cinzel", size: 5.8pt, tracking: 0.06em, fill: oro)[EL GABINETE\ NEGRO])))

// ── CONTRACUBIERTA: tejuelo de papel con la sinopsis ──
#marco(V + 0.42in, V + 0.42in, cara-w - 0.84in, 10in - 0.84in)
#place(top + left, dx: V + 0.95in, dy: V + 1.05in, rect(width: cara-w - 1.9in, fill: crema, stroke: 1.2pt + oro-liso, inset: 0.32in, {
  set par(justify: true, leading: 0.6em, spacing: 0.9em)
  set text(size: 10.5pt, fill: tinta)
  align(center, text(font: "Cinzel", size: 9.5pt, tracking: 0.2em, fill: rgb("#8E1B24"))[UNA INVITADA LLEGA AL SCHLOSS\ UNA NOCHE DE LUNA])
  v(2mm)
  align(center, text(size: 12pt, fill: rgb("#8E1B24"))[❦])
  v(1mm)
  [En un castillo solitario de Estiria, una muchacha recibe a una invitada que llega una noche de luna tras un
  accidente de carruaje. Es bella, lánguida, imprevisible… y se parece demasiado a un retrato pintado en 1698.
  Publicada en 1872, _Carmilla_ abrió el camino de la novela de vampiros moderna veinticinco años antes que _Drácula_.]
  parbreak()
  [Esta edición iluminada la reúne con los casos del doctor Martin Hesselius, el médico alemán que coleccionaba lo
  inexplicable: un clérigo al que acecha una presencia diminuta, un capitán perseguido por unos pasos que nadie más
  oye y un juez citado ante un tribunal que no es de este mundo.]
  v(2mm)
  align(center, text(size: 9.5pt, style: "italic", fill: rgb("#5B4636"))[Traducción y notas de El Gabinete Negro · Ilustraciones de Kazimir Vóronov])
}))
// sello de la casa en dorado, abajo a la izquierda; zona del código de barras libre abajo a la derecha
#place(top + left, dx: V + 0.95in, dy: V + 10in - 0.95in - 1.1in, box(width: 1.1in, height: 1.1in, {
  image("../../../colecciones/recursos/sello-casa/sello_casa_oro.svg", width: 1.1in)
}))
