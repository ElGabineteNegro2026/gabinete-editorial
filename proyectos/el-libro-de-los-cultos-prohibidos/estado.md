# El libro de los cultos prohibidos — Archivo Arcano II (tapa dura) · reedición revisada

**Fase:** **reedición lista para KDP** (9-12-2026): interior de **450 págs.** y cubierta de 14,889 in (lomo 1,314 in; confirmar con la plantilla de KDP de 450 págs.).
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
- **Lomo de 1,309 in**, confirmado con la plantilla de KDP de 448 págs. que mandó el responsable (14,884 × 10,417 in).
- **Portada**: la ilustración central se dibuja ahora **debajo** del marco. Ya no tapa el filete interior ni los medallones
  laterales.
- **Contracubierta**:
  - texto recompuesto en Libertinus con «**quince** relatos» y un interlineado holgado (antes, 11,8 pt sobre 10,3 pt);
  - sin recuadro blanco para el código de barras.
- **Lomo** rehecho en vectorial para 1,309 in (filetes, adornos y textos recentrados).
- Cada panel queda dentro de su zona segura con 0,06 in de margen como mínimo.
- Base vectorial: `cubierta/base_vectorial_448.pdf`; texto de la contracubierta: `cubierta/texto_contra.typ`.
- **Portada de ebook**: `cubierta/…_portada_ebook.jpg` (1600 × 2560).

### Cubierta, 2.ª corrección (9-12-2026, con las marcas del responsable)
- **Problema**: la portada tenía un marco incompleto, hecho de tiras: banda superior, laterales estrechos y dos esquinas
  abajo. Le faltaban los arcos interiores y las enjutas, así que arriba quedaba un hueco negro que cortaba el arco y abajo la
  ilustración ocupaba el sitio del marco.
- **Corrección**:
  - la portada lleva ahora el **marco completo de la contracubierta**, el mismo diseño, sin las enredaderas del interior del
    arco (`cubierta/marco_limpio.png`);
  - la ilustración va **dentro del arco**, con el borde difuminado y mezcla «aclarar», así que no tapa ningún filete;
  - el título, el logotipo y «ARCHIVO ARCANO · II» se conservan tal cual (`cubierta/componer_portada.py`).
- **Montaje** sobre las zonas seguras de la plantilla de 448 págs. (`cubierta/montar_448.py`): los tres paneles quedan
  dentro, con 0,06 in de margen como mínimo, y portada y contracubierta al mismo tamaño.

## Pendiente
- **Lectura de corrección recomendable**. Las traducciones tienen erratas a la vista, por ejemplo en *El gran dios Pan*:
  - «lo que se y he visto»;
  - «No me atrevo a adivina»;
  - «los últimos día»;
  - «tu amigó».

### Cubierta, 3.ª corrección (9-12-2026)
- **Lomo**: las dos imágenes del lomo (símbolos arriba, adorno abajo) traían dibujados filetes del lomo antiguo, más ancho, que
  ahora quedaban descolocados, sobre todo abajo. Se han quitado esas líneas (`cubierta/x11_limpio.png`, `x12_limpio.png`) y las
  imágenes van centradas, con fondo negro puro, dentro del doble filete vectorial. Además, el lomo se compone sobre fondo liso,
  sin restos desplazados.
- **Portada, laterales**: las enredaderas y adornos de los laterales, bajo los medallones, son parte del marco y se habían
  quitado con las del centro. Ahora solo se quitan las del centro, donde va la ilustración.
- 9-12-2026: medallón superior del lomo rehecho desde la imagen original: solo se quitan las dos líneas horizontales y la vertical del lomo antiguo; el círculo y los trazos tenues quedan completos.

### Error de KDP en la página 8 (9-12-2026) y nueva medida
- **El error**: «texto fuera de los márgenes» en la pág. 8.
  - Al extraerlo, el prólogo había quedado en un solo párrafo, porque en el original sus párrafos van sin espacio extra.
  - La plantilla no deja partir el último párrafo del prólogo (para que la firma no quede sola) y, al ser tan largo, se salía
    de la página.
- **La corrección**:
  - prólogo rehecho en sus 14 párrafos;
  - quitada su mención a «El polvo blanco», que no está en el libro: «"El gran dios Pan" acerca el lenguaje médico…»;
  - comprobado que en ninguna página el texto sale de la caja.
- **Nueva medida: 450 págs.** (+2, porque el prólogo ocupa una página más y la parte siguiente empieza en impar).
  - Apéndice regenerado: págs. 433-446.
  - Cubierta rehecha para 450 págs. con `cubierta/cubierta_n.py 450`: lomo de 1,314 in y ancho de **14,889 × 10,417 in**,
    calculados con la misma fórmula que cuadró con la plantilla de 448.
  - **Hay que descargar de KDP la plantilla de 450 págs. para confirmarlo.**

## 16-12-2026
- La reedición (450 págs.) sigue **lista pero NO subida** a KDP (confirmado por el responsable). Falta la cubierta con la nueva imagen de Archivo Arcano (EJ-31), que ya se puede generar.
- 16-12-2026: **cubierta con la nueva imagen de Archivo Arcano** (encargo del responsable), aprovechando la ilustración de la
  cubierta anterior (obelisco y altar), sin imágenes nuevas: `cubierta/el-libro-de-los-cultos-prohibidos_cubierta_tapa_dura_nueva.pdf`,
  14,889 × 10,417 in, lomo 1,314 in (450 págs.; la fórmula coincidió con la plantilla de 448). Pendiente de aprobación;
  después, subir interior y cubierta juntos (no consume cupo). La cubierta anterior se conserva sin el sufijo `_nueva`.
- 16-12-2026: **cubierta nueva aprobada** por el responsable. Es ahora `cubierta/el-libro-de-los-cultos-prohibidos_cubierta_tapa_dura.pdf` (y la portada de ebook); la anterior queda como `…_anterior`.

## 30-12-2026 · «El reparador de reputaciones»
- El responsable confirma la licencia de los relatos de Chambers y aprueba corregir el relato en la reedición.
- Recuperada la última línea (la nota final del editor), la numeración de las partes II y III y corregidas las erratas, con el texto revisado de *El Rey de Amarillo*.
  «La máscara» y «En la corte del Dragón» son otras traducciones y no se han tocado.
- El interior sigue en **450 págs.**: la cubierta aprobada vale. En las págs. 111-112 y 174-178 solo cambia el reparto de líneas.
- Reedición **lista, sin subir a KDP**. Archivos en el repositorio privado.
- 30-12-2026: interior corregido y cubierta nueva **cargados en KDP** (tapa dura, B0HNMF5QZP) y guardados como «cambios sin publicar». Vista previa y lomo de 450 págs. comprobados. Falta el «publica» del responsable.
- 30-12-2026: el responsable pide que el título se lea en miniatura y **aprueba la cubierta con el título grande** en tres líneas (misma ilustración, marco, contracubierta y lomo). Sustituye en KDP a la guardada; sin publicar.
- **30-12-2026: reedición ENVIADA a KDP** con el visto bueno del responsable («publícalo»): interior corregido de 450 págs. y cubierta con título grande, mismo ISBN y precio. En revisión (hasta 72 h). Pendiente: portada nueva en la web.
- 30-12-2026: **contenido A+ nuevo** («Las cinco estancias», `aplus/`) enviado a KDP y aprobado, comprobado el 31-12 (Amazon.es, B0HNMF5QZP). Sustituye al antiguo.
