# El libro de los cultos prohibidos — Archivo Arcano II (tapa dura) · reedición revisada

**Fase:** **reedición maquetada y con cubierta** (9-12-2026). Pendiente: plantilla de KDP de 448 págs. para confirmar el lomo.
ISBN 9798163698226 (el mismo de la edición publicada).

## Decisiones del responsable (9-12-2026)
- **EJ-25**: hay licencia para Machen y para Blackwood.
- **EJ-26**: se mantienen las traducciones actuales (con licencia). Los créditos **no** llevan datos de traducción.
- **EJ-27**: el libro queda en **15 relatos**. Se corrige la contracubierta y se quita del apéndice la ficha de «El polvo blanco».
- **EJ-28**: se modifican cubierta e interior.
- Interior con la plantilla de la casa, con «Una petición del Gabinete» y un único sistema de comillas.
- Portada: la imagen central se montaba sobre el marco por la parte interior.

## Hecho (9-12-2026)
### Interior
`interior/…_interior_6x9.pdf`: **448 págs.**, antes 538. Lleva la plantilla de la casa y fuentes incrustadas.
- **Texto**: extraído de la edición publicada con `fuente/extraer.py`, conservando las cursivas.
  - Corregidos:
    - los epígrafes en verso;
    - los títulos de sección (mayúsculas a la inglesa en *Pan* y *Cthulhu*; romanos espaciados en *Dunwich*);
    - la inscripción latina de *Pan*;
    - «STRANGER» → «EL DESCONOCIDO»;
    - «una explicación de sorts» → «una especie de explicación»;
    - «William the Conqueror» y «Suleiman the Magnificent» (traducidos);
    - el título y el «Eight Signs» de Carnacki.
  - En el prólogo, «dieciséis» → «**quince**».
- **Comillas** unificadas con `fuente/comillas.py` en los 15 relatos:
  - « » en primer nivel, “ ” en segundo y ‘ ’ en tercero;
  - comilla de seguir » en las citas de varios párrafos;
  - coma y punto después del cierre.
  - No queda ninguna comilla recta.
- **Estructura**:
  - portadilla;
  - créditos con los 15 relatos (título original, autor y año; incluido Merritt; sin traducción);
  - nota «dominio público o con la licencia correspondiente»;
  - ex libris y blanca;
  - manifiesto de la colección;
  - prólogo firmado;
  - cinco partes ilustradas: la imagen, que ya lleva el título, es la página de parte;
  - relatos;
  - apéndice «Documentos reservados»;
  - página «El Gabinete Negro»;
  - **«Una petición del Gabinete»**;
  - índice.
- **Apéndice**: las páginas diseñadas de la edición anterior, preparadas con `fuente/preparar_apendice.py`:
  - sin la ficha A13 («El polvo blanco»);
  - A14→A13 y A15→A14;
  - «A01–A14»;
  - Testimonios sin A13 ni «cartas médicas»;
  - sin el ex libris repetido;
  - márgenes en espejo según la nueva paridad;
  - folios nuevos (431-444).
- **DOCX y EPUB** (con portada). El apéndice va como imágenes.
- `maquetar.py` y la plantilla admiten ahora:
  - `@lamina` tras una parte;
  - `partes_ilustradas`;
  - `nota_dp`;
  - `apendice_titulo`;
  - `apendice_pdf` / `apendice_imagenes`.
  - Probado: *La mujer alta* y *Momias* salen con las mismas páginas.
- **El texto, el interior y el ebook no van en este repositorio público** (traducciones con licencia): están en
  `gabinete-coordinacion/privado/el-libro-de-los-cultos-prohibidos/`.

### Cubierta
`cubierta/…_cubierta_tapa_dura.pdf`, **14,884 × 10,417 in**, 300 ppp, sin fuentes.
- **Lomo de 1,309 in (PROVISIONAL)**: sale de la fórmula de KDP para tapa dura crema, 0,189 + 0,0025 × páginas. La fórmula
  cuadra exacta con las plantillas de 290, 418 y 548 págs. Hay que confirmarla con la plantilla de KDP de 448 págs.
- **Portada**: la ilustración central se dibuja ahora **debajo** del marco. Ya no tapa el filete interior ni los medallones
  laterales.
- **Contracubierta**:
  - texto recompuesto en Libertinus con «**quince** relatos» y un interlineado holgado (antes, 11,8 pt sobre 10,3 pt);
  - sin recuadro blanco para el código de barras.
- **Lomo** rehecho en vectorial para 1,309 in (filetes, adornos y textos recentrados).
- Cada panel queda dentro de su zona segura con 0,06 in de margen como mínimo.
- Base vectorial: `cubierta/base_vectorial_448.pdf`; texto de la contracubierta: `cubierta/texto_contra.typ`.
- **Portada de ebook**: `cubierta/…_portada_ebook.jpg` (1600 × 2560).

## Pendiente
- Plantilla de KDP de 448 págs. (tapa dura, crema) para confirmar el lomo. Si no coincide, se ajusta en minutos.
- **Lectura de corrección recomendable**. Las traducciones tienen erratas a la vista, por ejemplo en *El gran dios Pan*:
  - «lo que se y he visto»;
  - «No me atrevo a adivina»;
  - «los últimos día»;
  - «tu amigó».
