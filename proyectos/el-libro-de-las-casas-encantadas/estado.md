# El libro de las casas encantadas — reedición revisada · Archivo Arcano I (tapa dura)

**Fase:** texto (traducciones en curso), 3-12-2026.

## Decisión del responsable (3-12-2026)
- Tras la revisión del 3-12-2026 (`gabinete-coordinacion/revisiones/2026-12-03_casas-encantadas-y-noche-de-difuntos.md`):
  **rehacer el libro con traducciones propias**, créditos correctos, interior con la plantilla de la casa y cubierta
  ajustada.

## Plan
- 18 textos (tabla en `notas_traduccion/ENCARGO.md`). Sale «La llamada de la esfinge» de Oliver Onions (†1961, protegido
  en España) y entra **W. W. Jacobs, «La casa del portazgo»** (1907; Jacobs ya figuraba en la contracubierta).
- **Blackwood** («La casa vacía», †1951): se traduce, pero solo entra si la licencia cubre la obra en España (CONSULTA).
- Prólogo: el de la primera edición, con retoques ortotipográficos mínimos («H. P.», «M. R.», título en cursiva).
- Apéndice: el de la primera edición con los títulos nuevos, una nota para Jacobs y una nota «Sobre esta edición».
- Láminas: las 17 ilustraciones de la primera edición, una por relato (`laminas/`); se quitan las tres viñetas con texto
  en inglés (periódico, carta, plano). Jacobs no tiene lámina (CONSULTA: generar 1 con la API).
- Cubierta: `cubierta/ajustar_cubierta.py` sobre el diseño original de Canva (`cubierta/original_responsable_canva.png`).
  - Arte de portada y contracubierta al 88 %: el marco queda ≥ 0,3 in dentro del corte y fuera de las bisagras.
  - Logotipo «El Gabinete Negro» agrandado.
  - Lomo rehecho al ancho de la reedición.
  - La zona del código de barras queda sin texto; el recuadro de KDP tapará la esquina inferior del marco.
  - Pendiente: medidas exactas de la calculadora de KDP con las páginas finales.

## Pendiente / CONSULTAS
- ISBN: ¿el mismo (9798199035477, revisión del título publicado) o uno nuevo (nueva edición)?
- Papel: la edición publicada, ¿en blanco o en crema? KDP no deja cambiar el papel de un título publicado.
- Licencia de Blackwood; lámina para Jacobs; créditos de las ilustraciones de la primera edición (¿generadas con IA?).
