# Notas de traducción — «La caída de la casa Usher» (Poe)

- **Original**: «The Fall of the House of Usher», *Burton's Gentleman's Magazine*, septiembre de 1839; texto revisado de *Tales* (1845), con la nota al pie sobre Watson, Percival, Spallanzani y el obispo de Llandaff.
- **Fuente**: Project Gutenberg, Etext #932, vía Internet Archive: https://archive.org/stream/thefallofthehous00932gut/usher10.txt (copia en `fuente/01_the-fall-of-the-house-of-usher.txt`).
- **Traducción**: propia y directa del inglés, sin consultar traducciones españolas. 3-12-2026.

## Decisiones
- *tarn* → «laguna» (no «estanque», que sugiere obra humana; ni «lago», demasiado grande).
- *House of Usher* → «Casa Usher», con mayúscula, como nombre que abarca familia y edificio (el texto lo explica).
- *the lady Madeline* → «lady Madeline».
- Tratamiento entre Usher y el narrador: **tú** (camaradas de la infancia).
- Epígrafe de Béranger en francés, con las tildes restituidas (*Sitôt*, *résonne*), que faltan en la copia de Gutenberg.
- Mayúsculas de Poe: *FEAR* → «MIEDO»; *there DID stand* → cursiva en «*estaba*».
- **«El palacio encantado»** (*The Haunted Palace*): versión en verso libre, ocho versos por estrofa como el original, numeración romana de las seis estrofas, buscando ritmo de endecasílabo/eneasílabo sin forzar rima. Se conservan la anáfora «fluía, fluía, fluía», el «(¡porfirogéneta!)» y el último verso «y ríe…, pero ya no sonríe».
- El *Mad Trist* se deja con su título inglés (libro ficticio); sus pasajes, en un castellano levemente arcaizante («de tal guisa», «presto»). La leyenda del escudo, en pareado con rima consonante (*-ido*), como el original.
- Lista de libros: *Ververt et Chartreuse* (Poe funde dos poemas de Gresset) → «el *Vert-Vert* y la *Chartreuse* de Gresset»; *Robert Flud* → «Robert Fludd»; *Eymeric de Gironne* → «Eymeric de Gerona»; *OEgipans* → «egipanes».
- La nota de Poe se marca con «¹» en «otros hombres¹» y va al final tras un separador, con «(*Nota del autor.*)». `maquetar.py` no tiene notas al pie: si se prefiere, el Editor puede integrarla de otro modo.
- Erratas de la copia Gutenberg corregidas tácitamente (*supersition*, *conquerer*).

## Aviso técnico
- `scripts/maquetar.py` une en un solo párrafo las líneas consecutivas de un bloque `> ` (las junta con espacios): los versos del poema y del escudo saldrán seguidos, no verso a verso. Se ha respetado el formato pedido en ENCARGO.md (un verso por línea, estrofas separadas por línea en blanco); habría que adaptar el script para conservar los saltos de línea en las citas.
