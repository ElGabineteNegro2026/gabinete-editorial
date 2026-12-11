// Amuleto del jorobado contra el upiro (Carmilla, cap. IV): «fragmentos oblongos de pergamino, con signos
// cabalísticos y diagramas trazados en ellos». Dos amuletos por hoja de 20 × 14,5 cm (apaisada). Imprimir al 100 %.
#set page(width: 200mm, height: 145mm, margin: 0pt)
#let tinta = rgb("#3A2418")
#let roja = rgb("#7A1F1A")
#set text(font: "Libertinus Serif", fill: tinta)

#let enarco(txt, r, size, desde: 90deg) = {
  let n = txt.clusters().len()
  for (i, ch) in txt.clusters().enumerate() {
    let a = desde - 360deg * i / n
    place(center + horizon, dx: r * calc.cos(a), dy: -r * calc.sin(a),
      rotate(90deg - a, text(size: size, tracking: 0pt, ch)))
  }
}
#let estrella(r, color) = {
  let pts = range(5).map(i => { let a = 90deg + 144deg * i; (r * calc.cos(a), -r * calc.sin(a)) })
  place(center + horizon, dx: 0pt, dy: 0pt, box(width: 0pt, height: 0pt,
    place(top + left, polygon(stroke: 0.6pt + color, ..pts))))
}
#let sello(d, texto, centro, color: tinta) = box(width: d, height: d, {
  place(center + horizon, circle(radius: d / 2, stroke: 0.9pt + color))
  place(center + horizon, circle(radius: d / 2 - 1.6mm, stroke: 0.4pt + color))
  place(center + horizon, circle(radius: d / 2 - 5.2mm, stroke: 0.6pt + color))
  enarco(texto, d / 2 - 3.4mm, 6.2pt)
  centro
})
#let planetas(r) = {
  for (i, p) in "☉☽♂☿♃".clusters().enumerate() {
    let a = 90deg + 72deg * i
    place(center + horizon, dx: r * calc.cos(a), dy: -r * calc.sin(a), text(size: 8pt, fill: roja, p))
  }
}
#let cuadro = table(columns: 3, inset: 1.6mm, stroke: 0.5pt + tinta, align: center,
  ..("4", "9", "2", "3", "5", "7", "8", "1", "6").map(x => text(size: 8pt, x)))

#let amuleto = box(width: 180mm, height: 56mm, stroke: (paint: luma(170), thickness: 0.25pt, dash: "dashed"), {
  // sello izquierdo: pentáculo con los planetas
  place(left + horizon, dx: 5mm, sello(46mm, "✦AGLA✦TETRAGRAMMATON✦ΑΩ✦ADONAI✦", {
    estrella(13.5mm, tinta); planetas(15.2mm)
    place(center + horizon, text(size: 11pt, fill: roja, "א"))
  }))
  // centro: filas de cifras y el cuadrado de Saturno
  place(center + horizon, dx: 1mm, box(width: 74mm, {
    set align(center)
    text(size: 10pt, tracking: 1.6mm, "א ג ל א ✦ ש ד י")
    v(-1mm); line(length: 70mm, stroke: 0.5pt + tinta); v(1mm)
    grid(columns: 3, column-gutter: 6mm, align: horizon,
      text(size: 13pt, fill: roja, "☽"), cuadro, text(size: 13pt, fill: roja, "♄"))
    v(1mm); line(length: 70mm, stroke: 0.5pt + tinta); v(-0.5mm)
    text(size: 9pt, tracking: 1.4mm, "Ι Ε Ο Υ ✦ Ω ✦ Ν Ι Κ Α")
  }))
  // sello derecho
  place(right + horizon, dx: -5mm, sello(40mm, "✦CONTRA✦VPIRVM✦IN✦NOCTE✦", {
    place(center + horizon, line(start: (-8mm, 0mm), end: (8mm, 0mm), stroke: 0.6pt + tinta))
    place(center + horizon, line(start: (0mm, -8mm), end: (0mm, 8mm), stroke: 0.6pt + tinta))
    place(center + horizon, circle(radius: 4.5mm, stroke: 0.6pt + roja))
    for (dx, dy, s) in ((-5.5mm, -5.5mm, "☿"), (5.5mm, -5.5mm, "♀"), (-5.5mm, 5.5mm, "♃"), (5.5mm, 5.5mm, "♂")) {
      place(center + horizon, dx: dx, dy: dy, text(size: 7pt, s))
    }
  }))
  place(bottom + center, dy: -1.2mm, text(size: 4.5pt, fill: luma(130))[Recreación editorial de El Gabinete Negro · _Carmilla_, cap. IV])
})
#place(top + center, dy: 10mm, amuleto)
#place(bottom + center, dy: -10mm, amuleto)
