# Notas de traducción: M. R. James (relatos 03, 04, 05 y 14)

Traducción propia y directa del inglés (3-12-2026). No se ha consultado ninguna traducción española.

**Fuente**: en.wikisource, *Ghost Stories of an Antiquary* (Edward Arnold, 1904), páginas validadas contra el
facsímil. Originales en `fuente/03_count-magnus_en.txt`, `04_oh-whistle_en.txt`,
`05_the-treasure-of-abbot-thomas_en.txt` y `14_the-ash-tree_en.txt`, con su URL en la primera línea.

| N.º | Fichero | Palabras (original → traducción, aprox.) |
|---|---|---|
| 03 | `texto/03_el-conde-magnus.md` | 5 250 → 5 300 |
| 04 | `texto/04_silba-y-acudire.md` | 7 900 → 7 850 |
| 05 | `texto/05_el-tesoro-del-abad-thomas.md` | 7 350 → 7 300 |
| 14 | `texto/14_el-fresno.md` | 5 300 → 5 400 |

He cotejado los relatos párrafo a párrafo con el original: no falta ninguno.

## Criterios generales

- **Nombres** en su lengua original: Wraxall, Magnus, Sophia Albertina, Ulrica Leonora, Anders Bjornsen, Hans
  Thorbjorn, Parkins, Rogers, Thomas, William Brown, Matthew, Richard, Mrs. Chiddock (como «señora Chiddock»). «Mr.» va
  como «el señor»; «Sir» y «Lady» se mantienen («sir Matthew», «lady Mary Hervey»). Se usan los exónimos españoles de
  lugares (Coblenza, Amberes, Estocolmo, Västergötland, Corozaín, Tívoli); los pueblos ingleses y suecos se dejan
  como están (Belchamp St. Paul, Nykjoping, Skara).
- **Habla popular**: el mozo, la criada y el niño de «Silba y acudiré», el criado Brown de «El tesoro…» y los
  lugareños de «El conde Magnus» hablan con rasgos coloquiales moderados («usté», «alante», «p'arriba», «na»), sin
  imitar el *cockney* letra a letra. La carta de Brown lleva faltas de ortografía y mayúsculas caprichosas en
  español («Mui honrrado», «Ansiedá», «Carruage»), como en el original.
- **Textos de época** (cronista de 1690 y notas del vicario Crome en «El fresno»): sustantivos en mayúscula y grafías
  arcaicas suaves («avía», «huviera», «qual», «Mugeres», «exercicio»), para reproducir el inglés de finales del XVII
  sin hacerlo ilegible.
- **Citas bíblicas**: traducidas por mí del inglés de James (Versión del Rey Jacobo) y en cursiva; no se ha
  copiado ninguna Biblia española.

## 03 · El conde Magnus

- El original dice «He found the key of the manor-house where he had expected…» en un pasaje donde Wraxall va a
  copiar epitafios al mausoleo; en otras ediciones se lee «mausoleum». He traducido «la llave del mausoleo», que es
  lo que exige el sentido.
- «Have not not yet seen his face» (errata del original) → «Todavía no le he visto la cara».
- La incongruencia de fechas (llega «una noche de agosto»; el pueblo recuerda que vino «una tarde de julio») es de
  James y se conserva.
- Latín: *Liber nigrae peregrinationis* y *Quaere reliqua…* se dejan en latín con la traducción que da el propio texto.

## 04 · Silba y acudiré, muchacho

- **Título**: «Silba y acudiré, muchacho». Es el estribillo de la canción de Burns («O whistle an' I'll come to ye,
  my lad»); se suprime la interjección y las comillas simples del título original para que funcione en el índice.
  Alternativa más literal: «¡Oh, silba y acudiré a ti, muchacho!».
- **Inscripción del silbato**: en latín, sin traducir (Parkins no la entiende, y el lector tampoco debe tenerla
  resuelta). En la edición de 1904 aparece en grabado, en forma de cruz:

  ```
      FLA
  FUR BIS
      FLE
  ```

  que se lee *fur, flabis, flebis* («ladrón, soplarás, llorarás»). En el texto la he puesto en tres líneas
  centradas (`->FLA<-`, `->FUR BIS<-`, `->FLE<-`) porque `maquetar.py` quita los espacios iniciales de las líneas
  centradas; así FLA y FLE quedan sobre el hueco y no exactamente sobre BIS. **Para el Editor Jefe**: si se quiere la
  cruz exacta, conviene componerla como imagen pequeña (`![](laminas/…)`) o con un bloque Typst propio. El reverso,
  *QUIS EST ISTE QUI VENIT*, se traduce en el propio texto («¿Quién es este que viene?»).
- **Nota al pie del autor** (Dr. Blimber, *Dombey e hijo*, cap. XII): la plantilla no admite notas al pie; la he
  marcado con «¹» y la he puesto al final del relato tras un separador, como bloque citado.
- *Experto crede* y *ferae naturae* quedan en latín con glosa breve en el texto («créase a quien lo ha probado»,
  «de naturaleza salvaje»). La cita de *El progreso del peregrino* de Bunyan es traducción mía («Cristiano»).

## 05 · El tesoro del abad Thomas

- **Pasaje latino del *Sertum*** (inicial): se mantiene íntegro en latín, en cursiva; la traducción es la que hace
  el propio anticuario en el párrafo siguiente, traducida al español. He normalizado los diptongos (æ → ae) y
  corregido «Dominiæ» en «Dominicae» (errata de la transcripción). He suprimido los volados ordinales («lxxii^do^»,
  «mdxxix^o^») porque la plantilla no tiene superíndices; si se quieren, pueden añadirse en Typst.
- **El criptograma funciona igual que en el original**, porque se ha dejado **en latín** (y el remate en francés,
  *Gare à qui la touche*): no hay nada que adaptar a la lengua de llegada. Solo se traducen las glosas que da
  Somerton. Lo he comprobado por programa:
  1. Se juntan las tres líneas (Job, san Juan, Zacarías), sin los puntos, y se toman letras saltando 1, 2, 3, 1, 2,
     3… (los dedos de Job, Juan y Zacarías): sale *DECEMMILLIAAVRIREPOSITASVNTINPVTEOINAT* = *decem millia auri
     reposita sunt in puteo in at[rio]*.
  2. Con las letras sobrantes (la «tira de papel» del texto, idéntica a la del original) se toma una sí y otra no:
     *RIODOMVSABBATIALISDESTEINFELDAMETHOMAQ* y, en la segunda pasada, *VIPOSVICVSTODEMSVPEREAGAREAQVILATOVCH[E]* =
     *…rio domus abbatialis de Steinfeld a me, Thoma, qui posui custodem super ea. Gare à qui la touche*.
  - En la edición de 1904 las letras que forman palabras van **subrayadas**; Markdown no tiene subrayado y las he
    puesto en **negrita** (el texto dice «He marcado las letras…»). Si se prefiere subrayado, cambiarlo en Typst.
  - Las líneas del cifrado van centradas y sin espacios (38-42 versales). La tira de 80 letras la he partido en dos
    líneas. **Comprobar en el PDF que la línea de Zacarías (42 caracteres con los puntos) cabe en la caja**; si no,
    reducir el cuerpo de esos párrafos.
- Las inscripciones de las filacterias (*Auro est locus…*, *Habent in vestimentis…*, *Super lapidem unum…*),
  *Oculos habent, et non videbunt* y *Depositum custodi* quedan en latín; el texto da su traducción o la dan las
  notas del autor.
- **Notas al pie del autor** (cinco): marcadas con ¹-⁵ y reunidas al final del relato, tras un separador.
- James escribe «Joachim Trithemius» (era Johannes) y «Selenius» (Gustavus Selenus); se respeta, porque es lo que
  dice Somerton.
- «Turk's head broom» → «cepillo redondo de mango largo». «Rector of Parsbury» → «párroco de Parsbury».
- Los apartados I, II y III van como líneas centradas (`->I<-`), no como `##`, para que la plantilla no los tome por
  capítulos.

## 14 · El fresno

- No hay pasajes en latín más allá del término *Sortes Biblicae* (en cursiva); las tres *sortes* y la cuarta de sir
  Richard están en inglés en el original (Lucas 13, 7; Isaías 13, 20; Job 39, 30; Job 7, 21) y las he traducido del
  inglés de James: *Córtalo*; *Nunca más será habitada*; *También sus polluelos chupan sangre*; *Me buscarás por la
  mañana, y ya no estaré*. «Cut it down» va en masculino («Córtalo», no el «córtala» de la higuera evangélica) para
  que sir Richard pueda aplicarlo al fresno; «habitada» apunta a la casa.
- Título del sermón de Crome traducido (*El camino inescrutable, o el peligro de Inglaterra…*).
- «Deputy-Sheriff» → «teniente de *sheriff*»; «coroner» → «juez de instrucción»; «my lord» (al obispo) →
  «ilustrísima».

## Dudas para el Editor Jefe

1. Título del 04: «Silba y acudiré, muchacho» (propuesto) o la forma larga con «¡Oh…!».
2. Disposición en cruz de la inscripción del silbato y ajuste de las líneas del cifrado (ver arriba).
3. Las notas del autor de 04 y 05 van al final de cada relato; si la plantilla llega a admitir notas al pie, pasarlas.
