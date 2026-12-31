# El fantasma de la Ópera (edición ilustrada) · Archivo Arcano (tapa dura ilustrada), vol. VIII propuesto

**Fase:** **enviado a KDP** (tapa dura ASIN **B0HX8XWMMF**, ISBN 9798155640530; 348 págs.). Antes: texto (17-12-2026), aprobado (2-12-2026)

## Decisiones del responsable
- 2-12-2026: aprueba el título en Archivo Arcano (orden: primero *La guerra de los mundos*, después *El fantasma de la Ópera*; *Pactos* en febrero).

## Pendiente (CONSULTA)
- Envío: 17-23 de enero de 2027 (propuesta: solo tapa dura). Numeración del volumen y precio: 27,95 € tapa dura, CONSULTA.
- Traducción propia del francés (fr.wikisource), ≈ 85.000 palabras; láminas de Castaigne (en grises).

## Decisiones del responsable (2-12-2026, 2.ª)
- **Archivo Arcano, vol. VIII** (aprobado).
- **Formato: solo tapa dura, sin ebook** (aprobado).
- **Precio: 27,95 € tapa dura** (aprobado).

## 16-12-2026 · Envío adelantado
- **Decisión del responsable: envío a KDP adelantado a la semana del 27 de diciembre al 2 de enero** (hueco libre). Solo tapa dura, vol. VIII, 27,95 €.
- Producción desde la noche del 16-12 (`informes/produccion-nocturna.md`, tarea 1): traducción del francés (fr.wikisource, 1910), láminas de André Castaigne, prólogo, apéndice, maqueta y cubierta (API de OpenAI, 1 imagen). Después: ISBN y plantilla de KDP.

## 16/17-12-2026 · Producción nocturna, primera noche (bloqueada)
- **No se ha podido empezar la traducción**: la red del entorno de la rutina nocturna no permite descargar el original
  (fr.wikisource, Gutenberg, Internet Archive) ni las láminas de Castaigne (Wikimedia Commons), y tampoco llega a la API
  de OpenAI (cubierta). Detalle en `fuente/FUENTE.md`.
- Preparado: glosario común (`notas_traduccion/glosario.md`: personajes, tratamientos, términos del teatro, plan de
  ficheros) para lanzar los agentes en cuanto haya original.
- **Riesgo de calendario**: envío previsto el 27 dic.-2 ene. Con ≈ 85.000 palabras hacen falta 2-3 noches de traducción
  más maqueta, láminas y cubierta; cada noche sin red retrasa el envío.
- CONSULTA (al maquetar): notas del autor a pie de página → al apéndice con llamada (*), salvo otra indicación.

## 17-12-2026 · Producción nocturna, segunda noche
- **Traducción completa** del francés: prólogo del autor, capítulos I-XXVII y epílogo (`texto/01` a `texto/29`, ≈ 101.000
  palabras), 5 láminas en color de André Castaigne (Bobbs-Merrill, 1911; `laminas/CREDITOS.md`), **borrador de prólogo**
  de «El Editor» (`texto/00_prologo.md`, CONSULTA) y propuesta de cubierta con la API de OpenAI (1 imagen; lomo provisional,
  340 págs.).

## 21-12-2026 · Revisión semanal
- Pendiente, por orden: apéndice (`texto/99_apendice.md`), maqueta (ojo: con ≈ 101.000 palabras saldrán ≈ 360-380 págs., no 340),
  cubierta con la medida real, `kdp.md`, ISBN y plantilla de KDP (CONSULTA al responsable) y aprobación del prólogo y la cubierta.
- Envío previsto: **27 dic.-2 ene.** Se hace en la producción nocturna (decisión del 16-12).

## 21-12-2026 · Decisiones del responsable
- **Prólogo firmado aprobado** (`texto/00_prologo.md`; quitar la marca de borrador al maquetar).
- **Cubierta aprobada**, con una petición: algún detalle en rojo en la ilustración, a juego con el subtítulo. **Hecho**: edición
  de la imagen aprobada con la API de OpenAI (1 imagen, `cubierta/ilustracion_20261221_1019_rojo.png`): forro de la capa,
  cristal del farol y reflejos en el agua en carmesí; el eco de la contracubierta hereda los reflejos rojos. Cubierta
  recompuesta (lomo aún provisional, 340 págs.). Vista: `informes/2026-12-21_vistas/el-fantasma-de-la-opera_cubierta_rojo.jpg`.
- **Notas del autor: a criterio del Editor Jefe.** Criterio: **a pie de página**, con llamada numerada, como en la edición de
  1910. Son una docena y forman parte del juego documental de Leroux (el narrador investiga un caso «verídico»): llevarlas al
  apéndice lo rompería. Encabezadas «(N. del A.)» para distinguirlas. En el DOCX y el EPUB, notas al final del capítulo.
  Hay que añadir notas al pie a `scripts/maquetar.py` (Typst `#footnote`), en la producción nocturna.

## 21-12-2026 · Envío adelantado a esta semana
- **Decisión del responsable**: El fantasma de la Ópera ocupa el **segundo hueco de tapa dura de la semana del 20 al 26 de
  diciembre** (el primero, *El gran dios Pan* en tapa dura). Queda libre el hueco de tapa dura del 27 dic.-2 ene.
- Pendiente: ISBN y plantilla de KDP (las da el responsable al crear el título), apéndice, notas al pie, maqueta, cubierta a
  medida, `kdp.md`.
- 22-12-2026, 9:40: la producción nocturna del 21/22-12 **no se ejecutó** (no hay commits).

## 22-12-2026 · Maqueta (de día, por excepción autorizada por el responsable)
- El responsable autoriza maquetar de día, como excepción a la producción nocturna (la rutina nocturna no se ejecutaba porque
  estaba superado el límite semanal de uso).
- **Notas del autor a pie de página**: `maquetar.py` admite notas en línea `palabra^[texto]` (Typst `#footnote` en el PDF;
  en DOCX y EPUB, al final de cada capítulo) y `libro.typ` les da estilo (9 pt, filete corto). Las 13 notas de Leroux,
  incrustadas en su lugar y marcadas «(N. del A.)», salvo la del prólogo del autor, firmada «— G. L.».
- **Prólogo**: una frase corregida para que coincida con la decisión sobre las notas («se mantienen, como en el original, a pie
  de página», antes «van al final del volumen»). El resto, tal como se aprobó.
- **Apéndice** (`texto/99_apendice.md`): cronología de Leroux, el palacio Garnier y sus sótanos, las óperas de la novela,
  personajes, lugares y palabras, y sobre esta edición.
- **Láminas**: ubicadas y retocadas (costura del pliegue de 2-5; ver `laminas/CREDITOS.md`).
- **Interior**: `interior/el-fantasma-de-la-opera_interior_6x9.pdf`, **348 págs.**, fuentes incrustadas, sin avisos; revisados
  portadilla, créditos, ex libris, manifiesto, prólogo, aperturas con lámina, páginas con notas, apéndice, reseña e índice.
- **Cubierta** recompuesta a 348 págs.: 14,634 × 10,417 in, lomo 1,059 in **provisional** (falta la plantilla de KDP).
- **Ficha KDP**: `kdp.md` (precios en $ y £ propuestos como los de *La guerra de los mundos*: CONSULTA).
- Pendiente: ISBN (créditos dicen «En trámite») y plantilla de KDP.

## 22-12-2026 · Decisiones del responsable
- Contracubierta: se quita «en color» («las cinco láminas que André Castaigne pintó para la edición de 1911»), porque el
  interior se imprime en blanco y negro. Cubierta recompuesta y revisada.
- **Precios aprobados**: 27,95 € · 29,99 $ · 24,99 £ · resto de mercados en euros, 27,95 €.
- Pendiente: ISBN y plantilla de KDP.

## 22-12-2026 · ISBN
- ISBN de KDP de la tapa dura: **9798155640530**. Interior regenerado: 348 págs. (sin cambios), fuentes incrustadas, créditos revisados. La cubierta vale salvo que la plantilla de KDP dé otra medida (14,634 × 10,417 in, lomo 1,059 in).

## Enviado a KDP
- ASIN de la tapa dura dado por el responsable: **B0HX8XWMMF**. Contenido A+ preparado el 23-12-2026 (`aplus/`).

## 28-12-2026 · Láminas 2-5 corregidas (interior nuevo, pendiente de resubir a KDP)
- Encargo de Benjamín (`gabinete-coordinacion/traspasos/web-a-editor.md`): Christine salía sin cabeza en la lámina 5 (pág. 280).
- Localizadas copias completas de las cuatro láminas dobles y restituida la franja que ocultaba el pliegue (`laminas/CREDITOS.md`).
  También faltaba dibujo en la 2, la 3 y la 4 (págs. 28, 150 y 242).
- Apéndice, «Sobre esta edición»: corregida la frase sobre el pliegue.
- **Interior: 348 páginas, sin cambios; la cubierta sigue valiendo.** Índice con los mismos números. Por la plantilla actual, los
  títulos largos ya no se parten con guion y el apéndice reparte algo distinto las págs. 342-344.
- Solo tapa dura: no hay DOCX ni EPUB que corregir. El contenido A+ no usa la lámina 5; las vistas de la 3 y la 4 se hicieron con
  las láminas anteriores.
- **Interior corregido publicado en KDP**, confirmado por el responsable el 29-12-2026. Nada pendiente. En la próxima revisión, cerrar el
  traspaso del 28-12 en `gabinete-coordinacion/traspasos/web-a-editor.md`, que aún dice «falta la resubida».

## 31-12-2026 · Cubierta con el título grande
- **Aprobada** por el responsable para la web y Amazon («Publícalas, tanto en la web como en Amazon»). Misma ilustración, ninguna imagen nueva. Archivos `cubierta/…_titulo_grande.*`; `libro.toml` ya la genera.
- Web: publicada el 31-12-2026. KDP: tapa dura enviada el 31-12-2026, en revisión (hasta 72 h); declaración de IA «Sí», aprobada por el responsable.
