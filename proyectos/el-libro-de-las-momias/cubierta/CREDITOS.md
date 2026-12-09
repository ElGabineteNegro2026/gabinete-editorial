# Créditos de la cubierta — El libro de las momias

- Diseño completo del responsable, hecho con ChatGPT (OpenAI) a partir de `PROMPT_CHATGPT_CUBIERTA_COMPLETA.md`, sobre la
  plantilla de KDP (tapa dura, 290 páginas, papel crema). Original: `responsable_cubierta_completa_original.pdf`
  (4347 × 3125 px, 300 ppp, 14,489 × 10,417 in). **En KDP, la imagen se declara generada por IA.**
- Retoques del Editor Jefe (1-12-2026), en `responsable_cubierta_completa_reparada.jpg`:
  - contracubierta: ChatGPT había pegado en la zona del código de barras un trozo duplicado («NE… elgabine…», una esquina del
    marco y un recuadro negro). Se rellena con la textura del fondo y se reconstruye la esquina inferior derecha del marco
    (volteo de la esquina superior derecha del propio diseño);
  - lomo: faltaban el filete derecho y el inferior del marco; se completan por simetría.
- PDF solo de imagen (sin la Helvetica sin incrustar del original), a la medida exacta: `el-libro-de-las-momias_cubierta_tapa_dura.pdf`.
- Portada del ebook recortada de la portada: `el-libro-de-las-momias_portada_ebook.jpg` (1600 × 2560 px).
- 8-12-2026: en la vista previa de KDP el marco dorado de portada y contracubierta caía sobre la línea de pliegue (a ≈ 0,05-0,08 in
  del corte) y se cortaba. Corregido: el contenido de cada tapa se reduce al 92 % y se centra sobre el fondo negro (mismo tono y
  grano que la vuelta). Ahora el marco queda a ≥ 0,29 in del pliegue y a ≥ 0,59 in del lomo por el lado de la bisagra; el lomo
  no cambia. Misma medida: 14,489 × 10,417 in, 300 ppp.
- 8-12-2026 (2.ª corrección, con el PNG del diseño original como referencia): también el lomo se reduce al 92 %, para que los tres
  marcos (contracubierta, lomo y portada) queden alineados como en el diseño y ninguno toque el pliegue: a ≥ 0,42 in arriba y
  abajo y a ≥ 0,29 in por los costados.
- 8-12-2026 (3.ª corrección, **definitiva**, con la plantilla de KDP del responsable: 14,489 × 10,417 in, lomo 0,914 in, 290 págs.,
  crema): se descarta la reducción al 92 %. Cada pieza del diseño (contracubierta, lomo y portada, con su marco) se coloca a
  escala 1:1, sacada del original a 300 ppp, centrada en su **zona segura** (área blanca de la plantilla: contracubierta
  0,724-6,368 in; lomo 6,861-7,628 in; portada 8,114-13,757 in; alto 0,724-9,693 in). Los marcos quedan entre 0,04 y 0,09 in
  dentro de la zona segura y fuera de bisagras y vueltas. El resto es fondo negro con el grano del original hasta el borde.
  Comprobado: PDF de 1 página, 14,489 × 10,417 in, imagen 4347 × 3125 px a 300 ppp, sin fuentes, sin bordes blancos.
  Vista sobre la plantilla: `informes/2026-12-07_vistas/el-libro-de-las-momias_cubierta_sobre_plantilla_8-12.jpg`.
- 8-12-2026 (4.ª corrección, **definitiva**): comparada con el PNG del diseño que manda el responsable, el original a 300 ppp tenía
  **truncados el filete exterior derecho e inferior y el adorno de la esquina inferior derecha** de portada y contracubierta (de
  ahí que «se viera mal» en esos márgenes). Reconstruido en alta resolución con `reconstruir_marco.py`: lado derecho = espejo
  del izquierdo, inferior = espejo del superior, y las esquinas superior derecha, inferior izquierda e inferior derecha = el
  adorno de la superior izquierda volteado (sin tocar texto; filetes comprobados píxel a píxel, sin cortes). Resultado:
  `responsable_cubierta_completa_marco_reconstruido.jpg`. Después, `componer_plantilla.py` lo coloca en las zonas seguras de la
  plantilla de KDP y `cubierta_pdf.typ` genera el PDF (14,489 × 10,417 in; imagen 4347 × 3125 px a 300 ppp; sin fuentes).
- 9-12-2026 · Nueva imagen de Archivo Arcano: ilustración generada con la API de OpenAI (`gpt-image-2`, 1 imagen),
  `ilustracion_20261209_1543_1.png`; prompt en `PROMPTS.md`. Marco: `colecciones/recursos/archivo-arcano/marco_bronce_ia.png`.
