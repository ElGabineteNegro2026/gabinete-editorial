# El huésped de Drácula y otros relatos sobrenaturales — Bram Stoker · Cámara Sellada

**Fase:** **listo para KDP salvo ISBN** (30-11-2026); envío la semana del 20 al 26 de diciembre.

## Decisiones del responsable
- 30-11-2026: entrega el manuscrito en Word (`fuente/El_huesped_de_Dracula_6x9.doc`, no se sube al repositorio) y lo
  programa para la semana del 20 al 26 de diciembre. Cubierta: con la API de OpenAI (ChatGPT).

## Hecho (30-11-2026)
- Texto pasado a `texto/` (6 relatos, ≈ 33.600 palabras), en el orden del manuscrito.
  - Puntos suspensivos normalizados («....» → «…»); 4 guiones de diálogo → raya; una raya de cierre que faltaba.
  - «La squaw», primer párrafo: frase incompleta («conocida y frecude nuestros días. Esta antigua ciudad no mucho para
    los viajeros…») → «conocida y frecuentada de nuestros días. Esta antigua ciudad no significaba mucho para los viajeros…».
  - «Bram Stocker» (portadilla del manuscrito) → «Bram Stoker».
- El manuscrito traía el prólogo solo con la lista de relatos y el apéndice vacío: **prólogo** (`texto/00_prologo.md`,
  borrador, CONSULTA) y **apéndice** (cronología, notas sobre los relatos, sobre esta edición) redactados.
- Interior: `interior/el-huesped-de-dracula_interior_6x9.pdf`, **104 páginas**; fuentes incrustadas; revisados portadilla,
  créditos, prólogo con firma, aperturas, apéndice e índice. DOCX y EPUB generados.

## Pendiente
- CONSULTAS: número de volumen en Cámara Sellada; confirmar que la traducción es de la casa; aprobar el prólogo; precio
  (propuesta 12,99 € tapa blanda / 2,99 € ebook); cubierta definitiva.
- Lectura de corrección completa (el manuscrito tenía al menos una frase rota) y ficha `kdp.md`.

## Calendario (30-11-2026)
- **Envío a KDP: semana del 20 al 26 de diciembre de 2026.** Ver `informes/2026-11-30_calendario.md`.

## Cubierta (30-11-2026)
- 2 ilustraciones generadas con la API de OpenAI (2 imágenes de pago), ampliadas ×2 en local. Créditos en `cubierta/CREDITOS.md`.
- Compuestas en el estilo de Cámara Sellada con `scripts/cubierta.py`: **12,510 × 9,250 in** (104 páginas, crema, lomo 6,60 mm).
  - Propuesta 1 (viajero con farol ante la tumba, la mujer dormida sobre ella, el lobo entre los pinos):
    `cubierta/el-huesped-de-dracula_cubierta_kdp.pdf` y `…_portada_ebook.jpg`.
  - Propuesta 2 (cementerio del pueblo abandonado con campanario, la luna, el lobo en la ladera):
    `cubierta/el-huesped-de-dracula_cubierta_kdp_p1.pdf` y `…_portada_ebook_p1.jpg`.
- El volumen aparece como «X» hasta que el responsable fije el número. CONSULTA: elegir propuesta.

## Decisiones del responsable (30-11-2026)
- **Traducción de la casa** → créditos «Traducción: El Gabinete Negro».
- **Volumen XVII** de Cámara Sellada.
- **Prólogo aprobado.**
- **Precio**: 12,99 € tapa blanda y 2,99 € ebook.
- **Cubierta definitiva: propuesta 2** (cementerio del pueblo abandonado). La 1 queda como `_p1`, descartada.

## Hecho tras las decisiones (30-11-2026)
- Interior regenerado con «Volumen XVII»: 104 páginas, fuentes incrustadas. DOCX y EPUB (con portada) regenerados.
- Cubierta definitiva: `cubierta/el-huesped-de-dracula_cubierta_kdp.pdf` (12,510 × 9,250 in, «VOL.XVII») y
  `cubierta/el-huesped-de-dracula_portada_ebook.jpg`.
- Ficha KDP: `kdp.md`. Entrada en `novedades/para-redes.md`.
- **Fase: listo para KDP salvo ISBN** (y lectura de corrección recomendable: el manuscrito tenía al menos una frase rota).
