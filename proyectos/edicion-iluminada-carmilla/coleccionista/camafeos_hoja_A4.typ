// Hoja A4 de camafeos (retrato de Mircalla) para engaste oval 30 × 40 mm.
// Cada óvalo se imprime a 31 × 41 mm (1 mm de margen que queda bajo el bisel). Imprimir al 100 % («tamaño real»).
#set page(paper: "a4", margin: 15mm)
#set text(font: "Libertinus Serif", size: 8pt)
#let camafeo = image("camafeo_mircalla_30x40.png", width: 31mm, height: 41mm)
#let celda = box(width: 37mm, height: 47mm, align(center + horizon, {
  camafeo
  place(center + horizon, ellipse(width: 30mm, height: 40mm, stroke: (paint: luma(160), thickness: 0.2pt, dash: "dotted")))
}))
#text(size: 9pt)[*Camafeos de Mircalla · Carmilla, edición de coleccionista* — imprimir al 100 %, sin ajustar a página. Línea de puntos: 30 × 40 mm (medida del cabujón). Comprobar con regla el recuadro de control antes de recortar.]
#v(4mm)
#grid(columns: 4, gutter: 3mm, ..range(16).map(_ => celda))
#v(4mm)
#box(width: 50mm, height: 10mm, stroke: 0.4pt, align(center + horizon)[recuadro de control: 50 × 10 mm])
