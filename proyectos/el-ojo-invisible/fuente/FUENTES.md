# Fuentes del texto francés

Descargadas de fr.wikisource por la API (`action=parse`, User-Agent `GabineteEditorialBot/1.0`). Los `.html`/`.json` y `.txt` no se suben al repositorio (`.gitignore`), como en los demás proyectos. Cada traductor añade su sección; no sobrescribir.

## Ficheros 08-13 (traductor B, 14-12-2026)

Edición de base: *Contes et romans populaires*, Hetzel, 1867, ilustraciones de Léon Benett y otros (texto validado en
fr.wikisource, índice `Erckmann-Chatrian - Contes et romans populaires, 1867.djvu`). Por cada relato hay un `.html`
(HTML devuelto por la API) y un `.txt` limpio con la URL y la revisión en la cabecera. En los `.txt` quedan los pies de
las ilustraciones («… (Page 47.)») intercalados, a veces en mitad de un párrafo: no son texto del relato y no se traducen.

| Fichero | Texto en español | URL de origen | Revisión |
|---|---|---|---|
| `08_juif_polonais.txt` | `texto/08_el-judio-polaco.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Juif_polonais | 9697187 |
| `09_cabaliste_weinland.txt` | `texto/09_el-cabalista-hans-weinland.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Cabaliste_Hans_Weinland | 9722297 |
| `10_bourgmestre_bouteille.txt` | `texto/10_el-burgomaestre-embotellado.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Bourgmestre_en_bouteille | 9764129 |
| `11_oncle_christian.txt` | `texto/11_la-herencia-de-mi-tio-christian.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/L%E2%80%99h%C3%A9ritage_de_l%E2%80%99oncle_Christian | 9684092 |
| `12_blanc_noir.txt` | `texto/12_el-blanco-y-el-negro.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Blanc_et_le_noir | 9720683 |
| `13_messire_tempus.txt` | `texto/13_maese-tempus.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Messire_Tempus | 9742890 |

## Ficheros 01-07 (traductor A, 14-12-2026)

Tres cuentos de fr.wikisource (*Contes et romans populaires*, Hetzel, 1867, texto validado), descargados por la API
(`action=parse`, con esperas por los 429): por cada uno hay un `.json` (respuesta de la API) y un `.txt` limpio con la URL
y la revisión en la cabecera.

Los otros cuatro **no están en fr.wikisource** (búsqueda por título el 14-12-2026, sin resultados) y **Gallica no responde**
desde este entorno (Cloudflare, 403). Se han tomado del OCR de Internet Archive de *Contes fantastiques*, 2.ª ed., Hachette,
1868 (la colección de 1860, mismo texto), y se han cotejado en los pasajes dudosos con el OCR de la 3.ª ed. (Hachette,
1873; ejemplar de la BnF, `bpt6k65669461`, subido a Internet Archive). Los `.txt` de estos cuatro son OCR limpiado a
máquina (sin cabeceras ni guiones de fin de línea), **no** texto revisado: conservan errores de OCR. Hay que leerlos con el
OCR completo al lado (`contes-fantastiques_1868_ia-ocr.txt` y `contes-fantastiques_1873_bnf-ia-ocr.txt`).

| Fichero | Texto en español | Fuente | Revisión / páginas |
|---|---|---|---|
| `01_oeil_invisible.txt` | `texto/01_el-ojo-invisible.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/L%E2%80%99%C5%92il_invisible_ou_l%E2%80%99Auberge_des_trois-pendus | rev. 9764284 |
| `02_araignee_crabe.txt` | `texto/02_la-arana-cangrejo.md` | https://archive.org/details/contesfantastiq02chatgoog (Hachette, 1868) | pp. 337-361 |
| `03_esquisse_mysterieuse.txt` | `texto/03_el-boceto-misterioso.md` | https://archive.org/details/contesfantastiq02chatgoog (Hachette, 1868) | pp. 1-30 |
| `04_requiem_corbeau.txt` | `texto/04_el-requiem-del-cuervo.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Requiem_du_corbeau | rev. 9724016 |
| `05_violon_pendu.txt` | `texto/05_el-violin-del-ahorcado.md` | https://fr.wikisource.org/wiki/Contes_et_romans_populaires/Le_Violon_du_pendu | rev. 9668297 |
| `06_trois_ames.txt` | `texto/06_las-tres-almas.md` | https://archive.org/details/contesfantastiq02chatgoog (Hachette, 1868) | pp. 231-259 |
| `07_reve_cousin_elof.txt` | `texto/07_el-sueno-del-primo-elof.md` | https://archive.org/details/contesfantastiq02chatgoog (Hachette, 1868) | pp. 93-117 |
| `contes-fantastiques_1868_ia-ocr.txt` | (OCR completo, testigo principal) | https://archive.org/download/contesfantastiq02chatgoog/contesfantastiq02chatgoog_djvu.txt | — |
| `contes-fantastiques_1873_bnf-ia-ocr.txt` | (OCR completo, testigo de cotejo) | https://archive.org/details/bnf-bpt6k65669461 | — |

Pendiente: cuando Gallica responda, cotejar los cuatro cuentos de Hachette con el ejemplar de la BnF de 1860.
