// Cubierta de tapa dura KDP 7 × 10 in · Carmilla y los casos del doctor Hesselius (edición iluminada)
// PROVISIONAL: el lomo depende del número final de páginas. Copiar ancho, alto y lomo de la plantilla de KDP.
// Medidas como en las plantillas de KDP de tapa dura: vuelta + sangrado 0,709 in por los cuatro lados,
// cara visible de cada tapa 7,0785 in (incluida la bisagra de 0,394 in junto al lomo), alto visible 10 in.
#let PAG = 296                          // páginas del interior (11-12-2026); confirmar con la plantilla de KDP
#let LOMO = (0.189 + 0.00235 * PAG) * 1in
#let V = 0.709in                        // vuelta + sangrado
#let TAPA = 7.0785in
#let BIS = 0.394in
#let W = 2 * V + 2 * TAPA + LOMO
#let H = 10in + 2 * V
#let crema = rgb(241, 231, 211)
#let granza = rgb("#8E1B24")
#let tinta = rgb("#1E1416")
#let sepia = rgb("#5B4636")
#let oro = rgb("#A8823A")
#set page(width: W, height: H, margin: 0pt, fill: crema)
#set text(font: "Libertinus Serif", fill: tinta, lang: "es")
#let rombo(c, s: 5pt) = box(baseline: -0.5pt, polygon(fill: c, (0pt, s/2), (s/2, 0pt), (s, s/2), (s/2, s)))
#let floron(c, w: 16mm) = box(grid(columns: 5, column-gutter: 4pt, align: horizon,
  line(length: w, stroke: 0.9pt + c), rombo(c, s: 4.5pt), text(size: 14pt, fill: c)[❦], rombo(c, s: 4.5pt),
  line(length: w, stroke: 0.9pt + c)))

// coordenadas
#let x-lomo = V + TAPA
#let x-frente = x-lomo + LOMO           // borde del lomo en la tapa delantera
#let x-canto = W - V                    // canto delantero
// camafeo: centro a 85 mm del canto delantero y 118 mm de la cabeza (plantilla de colocación)
#let cx = x-canto - 85mm
#let cy = V + 118mm

// ── TAPA DELANTERA ──
// orla (2:3) sobre la cara visible sin la bisagra; la vuelta se rellena con el mismo papel
#place(top + left, dx: x-frente + BIS, dy: V, image("orla_2048.jpg", width: TAPA - BIS, height: 10in, fit: "stretch"))
#let fila-frente(y, cuerpo) = place(top + left, dx: x-frente + BIS, dy: V + y, box(width: TAPA - BIS, align(center, cuerpo)))
#fila-frente(1.56in, text(font: "Cinzel", size: 10.5pt, tracking: 0.32em, fill: sepia)[J. SHERIDAN LE FANU])
// rótulo del título: «C» capital mayor con sombra de oro desplazada y perfil de tinta, como una letra grabada e iluminada
#let rotulo(desp, color, borde) = {
  set text(font: "Cormorant Garamond", weight: "bold", fill: color, stroke: borde, top-edge: "cap-height", bottom-edge: "baseline")
  box(move(dx: desp, dy: desp, [#text(size: 84pt)[C]#text(size: 62pt, tracking: 0.02em)[armilla]]))
}
#fila-frente(1.78in, box({
  place(rotulo(1.6pt, oro, none))
  rotulo(0pt, granza, 0.35pt + tinta)
}))
#fila-frente(2.76in, text(font: "Cormorant Garamond", style: "italic", size: 17.5pt, fill: tinta)[y los casos del doctor Hesselius])
#fila-frente(3.10in, floron(granza))
// óvalo impreso: retrato de Mircalla con marco; en la edición de coleccionista el engaste de bronce va encima
#place(top + left, dx: cx - 22.5mm, dy: cy - 28mm, ellipse(width: 45mm, height: 56mm, fill: crema, stroke: 1.2pt + oro))
#place(top + left, dx: cx - 20.5mm, dy: cy - 26mm, ellipse(width: 41mm, height: 52mm, stroke: 0.5pt + oro))
#place(top + left, dx: cx - 15.5mm, dy: cy - 20.5mm, image("../coleccionista/camafeo_mircalla_30x40.png", width: 31mm, height: 41mm))
#for (dx, dy) in ((0mm, -28mm), (0mm, 28mm), (-22.5mm, 0mm), (22.5mm, 0mm)) {
  place(top + left, dx: cx + dx - 2.5mm, dy: cy + dy - 2.5mm, rombo(granza, s: 5mm))
}

// ── LOMO ──
#place(top + left, dx: x-lomo, dy: 0pt, rect(width: LOMO, height: H, fill: granza))
#place(top + left, dx: x-lomo, dy: V + 0.55in, box(width: LOMO, align(center, text(size: 11pt, fill: crema)[❦])))
#place(top + left, dx: x-lomo, dy: V + 1.0in, box(width: LOMO, height: 6.2in, align(center + horizon,
  rotate(90deg, reflow: true, text(font: "Cinzel", size: 15pt, tracking: 0.12em, fill: crema)[CARMILLA
    #h(10pt)#text(size: 9pt)[·]#h(10pt)#text(size: 9.5pt)[J. SHERIDAN LE FANU]]))))
#place(top + left, dx: x-lomo, dy: V + 8.6in, box(width: LOMO, align(center, {
  text(size: 9pt, fill: crema)[#rombo(crema, s: 4pt)]
  v(1mm)
  text(font: "Cinzel", size: 6.5pt, tracking: 0.1em, fill: crema)[EL GABINETE\ NEGRO]
})))

// ── CONTRACUBIERTA ──
#place(top + left, dx: V + 0.45in, dy: V + 0.45in, rect(width: TAPA - BIS - 0.9in, height: 10in - 0.9in, stroke: 0.9pt + oro))
#place(top + left, dx: V + 0.52in, dy: V + 0.52in, rect(width: TAPA - BIS - 1.04in, height: 10in - 1.04in, stroke: 0.4pt + oro))
#place(top + left, dx: V + 0.9in, dy: V + 1.0in, box(width: TAPA - BIS - 1.8in, {
  set par(justify: true, leading: 0.62em, spacing: 1.0em)
  set text(size: 11.5pt)
  align(center, text(font: "Cinzel", size: 10pt, tracking: 0.22em, fill: granza)[UNA INVITADA LLEGA AL SCHLOSS\ UNA NOCHE DE LUNA])
  v(4mm); align(center, floron(granza, w: 12mm)); v(5mm)
  [En un castillo solitario de Estiria, una muchacha recibe a una invitada que llega una noche de luna tras un
  accidente de carruaje. Es bella, lánguida, imprevisible… y se parece demasiado a un retrato pintado en 1698.
  Publicada en 1872, _Carmilla_ abrió el camino de la novela de vampiros moderna veinticinco años antes que _Drácula_.]
  parbreak()

  [Esta edición iluminada la reúne con los casos del doctor Martin Hesselius, el médico alemán que coleccionaba lo
  inexplicable: un clérigo al que acecha una presencia diminuta, un capitán perseguido por unos pasos que nadie más
  oye y un juez citado ante un tribunal que no es de este mundo.]
  v(7mm)
  align(center, {
    set text(size: 10.5pt, fill: sepia)
    let fila(n, t) = grid(columns: (18mm, 50mm), column-gutter: 3mm, align(right, text(font: "Cinzel", size: 8pt, tracking: 0.15em)[EXP. #n]), align(left, emph(t)))
    stack(spacing: 2.6mm, fila("I", "Té verde"), fila("II", "El familiar"), fila("III", "El juez Harbottle"), fila("V", "Carmilla"))
  })
  v(7mm)
  align(center, text(size: 10pt, style: "italic", fill: sepia)[Traducción y notas de El Gabinete Negro.\ Ilustraciones de Kazimir Vóronov.])
}))
// viñeta de la contracubierta: el amuleto prendido en la almohada
#place(top + left, dx: V, dy: V + 6.05in, box(width: TAPA - BIS, align(center, image("../ilustraciones/imprenta/V1_contracubierta_c.jpg", width: 1.75in))))
// sello de la casa, abajo a la izquierda; la zona del código de barras (2 × 1,2 in abajo a la derecha) queda libre
#place(top + left, dx: V + 0.95in, dy: V + 10in - 0.95in - 1.15in, image("../../../colecciones/recursos/sello-casa/sello_casa_sepia.svg", width: 1.15in))
