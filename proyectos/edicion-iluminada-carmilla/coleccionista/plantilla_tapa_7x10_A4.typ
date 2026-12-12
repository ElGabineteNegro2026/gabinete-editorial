// Plantilla de colocación del camafeo (y comprobación de esquineros) sobre la tapa delantera del libro 7 × 10 in.
// Tapa delantera visible según la plantilla de cubierta de KDP (tapa dura 7 × 10): 7,08 × 10 in ≈ 180 × 254 mm,
// con la bisagra en los 10 mm (0,394 in) junto al lomo. Comprobar con la prueba impresa.
#set page(paper: "a4", margin: 0pt)
#set text(font: "Libertinus Serif", size: 7.5pt)
#let gris = luma(120)
#let rojo = rgb("#8E1B24")
#let TX = 13mm   // origen de la tapa en la hoja
#let TY = 18mm
#let TW = 180mm
#let TH = 254mm
// cotas del camafeo, medidas desde el canto delantero (borde derecho) y desde la cabeza (borde superior)
#let CX = 85mm   // centro del panel entre el canto y la bisagra (10 mm desde el lomo)
#let CY = 127mm  // centro de la cara visible (cubierta B, 12-12-2026)
#place(top + left, dx: TX, dy: 6mm, text(size: 9pt)[*Plantilla de colocación · Carmilla, edición de coleccionista (tapa delantera 7 × 10 in)* — imprimir al 100 %.])
// contorno de la tapa: cabeza y canto delantero son los bordes de referencia (línea continua)
#place(top + left, dx: TX, dy: TY, rect(width: TW, height: TH, stroke: (paint: gris, thickness: 0.4pt, dash: "dashed")))
#place(top + left, dx: TX, dy: TY, line(length: TW, stroke: 1.2pt))
#place(top + left, dx: TX + TW, dy: TY, line(angle: 90deg, length: TH, stroke: 1.2pt))
#place(top + left, dx: TX + 2mm, dy: TY + 2mm, text(fill: gris)[lomo / bisagra →])
#place(top + left, dx: TX + TW - 58mm, dy: TY + 2mm, text[CABEZA (alinear con el borde superior)])
#place(top + left, dx: TX + TW - 4mm, dy: TY + 120mm, rotate(90deg, origin: top + left, text[CANTO DELANTERO (alinear)]))
// bisagra aproximada
#place(top + left, dx: TX + 10mm, dy: TY, line(angle: 90deg, length: TH, stroke: (paint: gris, thickness: 0.3pt, dash: "dotted")))
// camafeo: centro, cabujón 30 × 40 y contorno aproximado del engaste
#let cx = TX + TW - CX
#let cy = TY + CY
#place(top + left, dx: cx - 15mm, dy: cy - 20mm, ellipse(width: 30mm, height: 40mm, stroke: 0.8pt + rojo))
#place(top + left, dx: cx - 22.5mm, dy: cy - 28mm, ellipse(width: 45mm, height: 56mm, stroke: (paint: gris, thickness: 0.4pt, dash: "dashed")))
#place(top + left, dx: cx - 30mm, dy: cy, line(length: 60mm, stroke: 0.3pt + rojo))
#place(top + left, dx: cx, dy: cy - 36mm, line(angle: 90deg, length: 72mm, stroke: 0.3pt + rojo))
#place(top + left, dx: cx + 17mm, dy: cy + 18mm, text(fill: rojo)[recortar este óvalo (30 × 40)])
#place(top + left, dx: cx + 21mm, dy: cy - 34mm, text(fill: gris)[engaste: ≈ 45 × 56 mm])
// cotas
#place(top + left, dx: cx, dy: cy - 44mm, line(length: CX, stroke: 0.3pt))
#place(top + left, dx: cx + 30mm, dy: cy - 48mm, text[85 mm hasta el canto delantero])
#place(top + left, dx: cx - 2mm, dy: TY, line(angle: 90deg, length: CY - 20mm, stroke: 0.3pt))
#place(top + left, dx: cx - 44mm, dy: TY + 40mm, text[127 mm desde la cabeza hasta el centro])
// esquineros: zona que cubren (3 × 2,2 cm)
#for (x, y, r) in ((TX + TW, TY, 90deg), (TX + TW, TY + TH, 180deg)) {
  place(top + left, dx: x, dy: y, rotate(r, origin: top + left, polygon(fill: luma(225), stroke: 0.3pt + gris, (0mm, 0mm), (15.5mm, 0mm), (0mm, 15.5mm))))
}
#place(top + left, dx: TX + 30mm, dy: TY + TH - 40mm, box(width: 115mm, text(size: 7.5pt)[
  *Uso.* 1) Medir la tapa real (ancho y alto) y la distancia del lomo a la bisagra; si no coinciden con 180 × 254 mm,
  ajustar las cotas o desplazar la plantilla. 2) Recortar por los dos bordes gruesos y por el óvalo rojo.
  3) Apoyar la plantilla en la tapa alineando cabeza y canto delantero; marcar el óvalo con lápiz blando.
  4) Limpiar con alcohol isopropílico y pegar el engaste con 3M 300LSE centrado en la marca.
  5) Los esquineros (zona gris) cubren unos 15 mm de cada lado: nada importante de la cubierta en esa zona.
]))
