// Guarda para montar a mano (KDP no imprime guardas). Pliego de 368 × 263 mm en A3 apaisado; imprimir al 100 %.
// Se dobla por la línea central: una mitad se pega a la tapa y la otra queda como primera hoja. Dos pliegos por libro.
#set page(paper: "a3", flipped: true, margin: 0pt)
#let w = 368mm
#let h = 263mm
#let x0 = (420mm - w) / 2
#let y0 = (297mm - h) / 2
#place(top + left, dx: x0, dy: y0, image("guarda_pliego_368x263.jpg", width: w, height: h))
// marcas de corte
#for (x, y) in ((x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)) {
  place(top + left, dx: x - 8mm, dy: y, line(length: 5mm, stroke: 0.3pt))
  place(top + left, dx: x + 3mm, dy: y, line(length: 5mm, stroke: 0.3pt))
  place(top + left, dx: x, dy: y - 8mm, line(angle: 90deg, length: 5mm, stroke: 0.3pt))
  place(top + left, dx: x, dy: y + 3mm, line(angle: 90deg, length: 5mm, stroke: 0.3pt))
}
// marca de pliegue (fuera del pliego)
#place(top + left, dx: x0 + w / 2, dy: y0 - 8mm, line(angle: 90deg, length: 5mm, stroke: (thickness: 0.3pt, dash: "dashed")))
#place(top + left, dx: x0 + w / 2, dy: y0 + h + 3mm, line(angle: 90deg, length: 5mm, stroke: (thickness: 0.3pt, dash: "dashed")))
#place(bottom + left, dx: x0, dy: -4mm, text(font: "Libertinus Serif", size: 7pt)[Guarda · Carmilla (edición iluminada) · pliego 368 × 263 mm · doblar por la marca central · recortar a medida de la tapa antes de pegar.])
