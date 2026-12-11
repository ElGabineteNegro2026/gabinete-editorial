#!/usr/bin/env python3
"""Plan de ilustraciones del volumen (EJ-44, aprobado 11-12-2026). Ejecuta las que falten, 5 en paralelo."""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
REF = "libro/00_fichas_personajes.png"
REFTXT = ("Use the attached character sheet ONLY as reference for the faces, hair and costumes of Laura (fair chestnut "
          "hair, grey-blue dress) and Carmilla (very long dark wavy hair, ivory dress, madder-red shawl); new composition. ")
P = [
 # Carmilla (con ficha de personajes)
 ("C1_visita_infancia", "vertical", True, "Scene from Carmilla: a night nursery in a Styrian castle; a six-year-old fair-haired girl (Laura as a child) lies awake in her small bed, and a beautiful young lady with long dark hair (Carmilla) kneels beside the bed, her hands under the coverlet, smiling; a dim night-light, toys and a tall window."),
 ("C2_accidente", "vertical", True, "Scene from Carmilla: moonlight on a forest road beside a Gothic bridge in Styria; an overturned travelling carriage with four horses rearing, a tall stately lady in black velvet bending over a fainting young girl with long dark hair (Carmilla) lifted from the carriage; Laura and her father watch in the distance."),
 ("C3_jorobado", "vertical", True, "Scene from Carmilla: on the castle lawn a grotesque hunchbacked itinerant peddler with a magic-lantern box, a fiddle and two lean dogs offers oblong slips of parchment covered with cabalistic signs (amulets against the vampire) to two young women, Laura and Carmilla, who look down from a stone terrace."),
 ("C4_bestia_doble", "horizontal", True, "Wide double-page scene from Carmilla: night in Laura's bedroom in a Styrian schloss; at the foot of the canopy bed a huge sooty-black cat-like beast, long as a carpet, paces to and fro; a single candle; Laura half-raised in bed, rigid with terror. One continuous image with NO fold or line in the middle; keep faces and the beast away from the exact centre."),
 ("C5_figura_pie_cama", "vertical", True, "Scene from Carmilla: dim bedroom at night; a female figure (Carmilla) in a long ivory nightdress stands perfectly still at the foot of Laura's bed, her front stained deep madder red from chin to feet, her face pale and calm; Laura stares from the pillows."),
 ("C6_baile_mascaras", "vertical", True, "Scene from Carmilla: a magnificent masked ball in the illuminated gardens of a Styrian schloss at night, fireworks and lanterns; among masked guests in 18th-century costume a mysterious masked lady in black velvet and a dark-haired girl (Carmilla) approach an old general in Austrian uniform and his young niece."),
 ("C7_capilla_karnstein", "vertical", False, "Scene from Carmilla: the roofless ruined Gothic chapel of the extinct Karnstein family in a dark forest, ivy-covered tombs and broken monuments; an elderly Austrian general holding a woodman's axe, a woodman, and a thin old scholar in black with spectacles (Baron Vordenburg) studying a map of the tombs."),
 ("C8_tumba", "vertical", True, "Scene from Carmilla: inside the Karnstein chapel, an open leaden coffin on the floor among commission officials in 1840s coats holding lanterns; within lies the countess Mircalla (Carmilla), beautiful, eyes open, perfectly preserved, the coffin filled with red; restrained, solemn, no gore, no stake shown."),
 ("C9_emblema", "cuadrado", False, "Single surreal emblem for Carmilla: a young woman's pale slender neck rising like a stem from which a dark madder-red rose blooms, two thin silver needles crossing through its petals, a crescent moon behind. Centred, emblematic, lots of empty paper around, like a title-page vignette."),
 # Té verde
 ("T1_omnibus", "vertical", False, "Scene from Le Fanu's Green Tea: inside a dim horse-drawn omnibus at night on a London road, a gentle clergyman in black (Mr Jennings) stares in horror at two small glowing red eyes in the dark corner opposite: a small black monkey sitting on the seat."),
 ("T2_biblioteca", "vertical", False, "Scene from Green Tea: a quiet book-lined library in a Richmond house, an elderly German doctor with spectacles (Dr Hesselius) reads by lamplight the volumes of Swedenborg's Arcana Caelestia, where pencilled notes mark a passage; a faint monkey-shaped shadow on the curtains."),
 ("T3_pulpito", "vertical", False, "Scene from Green Tea: a clergyman (Mr Jennings) in a carved country-church pulpit, frozen with an open Bible, while a small black monkey squats on the open page staring up at him; the congregation below unaware, Gothic windows."),
 # El familiar
 ("F0_emblema", "cuadrado", False, "Single surreal emblem for Le Fanu's story The Familiar: an old brass keyhole on a dark door, through which two small malignant eyes look out; a burnt-out street lamp beside it. Centred emblem with lots of empty paper around."),
 ("F1_calle", "vertical", False, "Scene from Le Fanu's The Familiar: Dublin about 1794, a deserted lamp-lit street at midnight, a naval officer in a dark cloak (Captain Barton) walking home alone, glancing back over his shoulder; behind him, footsteps and no one visible except long shadows on the wet cobbles."),
 ("F2_vigilante", "vertical", False, "Scene from The Familiar: under a flickering street lamp in old Dublin a small, short man in a tight dark coat with a malignant, fixed pale face watches a frightened naval officer across the street; the small figure stands too still."),
 ("F3_lecho", "vertical", False, "Scene from The Familiar: a curtained four-poster bed in a dim Georgian bedroom at night, an aged frightened gentleman (Captain Barton) sitting up clutching the bedclothes, staring at a pair of small eyes glinting in the dark gap between the bed curtains; a guttering candle."),
 # El juez Harbottle
 ("H0_emblema", "cuadrado", False, "Single surreal emblem for Le Fanu's Mr Justice Harbottle: a judge's full-bottomed white wig whose long curls end in a hangman's noose, resting on a closed law book with a seal. Centred emblem with lots of empty paper around."),
 ("H1_ahorcado", "vertical", False, "Scene from Mr Justice Harbottle: at night in a narrow 18th-century London street an old, coarse, heavy judge in a carriage looks out of the window in terror at a pale man with a rope round his neck standing by the kerb (the ghost of the hanged forger Pyneweck)."),
 ("H2_escalera", "vertical", False, "Scene from Mr Justice Harbottle: dawn light on the great oak staircase of an old Westminster house; servants with candles look up in horror at a long shadow cast across the panelled wall from the banister above; restrained, nothing explicit shown."),
 # cabeceras (se recorta una franja central)
 ("K1_cabecera_te", "horizontal", False, "Wide horizontal decorative headpiece vignette, a long narrow band (about 3:1) in the vertical centre of the image, empty paper above and below: a row of tea leaves, teacups, Swedenborg's books and a small black monkey hidden among ornamental foliage."),
 ("K2_cabecera_familiar", "horizontal", False, "Wide horizontal decorative headpiece vignette, a long narrow band (about 3:1) in the vertical centre, empty paper above and below: Dublin roofs and street lamps at night, a ship's anchor, footsteps on cobbles and two small eyes hidden in the foliage."),
 ("K3_cabecera_harbottle", "horizontal", False, "Wide horizontal decorative headpiece vignette, a long narrow band (about 3:1) in the vertical centre, empty paper above and below: scales of justice, a gavel, a coiled rope, quill and law books among thorny ornamental foliage."),
 ("K4_cabecera_carmilla", "horizontal", False, "Wide horizontal decorative headpiece vignette, a long narrow band (about 3:1) in the vertical centre, empty paper above and below: thorny roses, moths, a crescent moon, a small black cat and two crossed needles in symmetrical folk ornament."),
 # capitulares historiadas de Carmilla: 4 hojas de 2 × 2 viñetas (se recortan)
 ("Q1_capitulares", "cuadrado", False, "Four separate small square vignettes arranged in a precise 2x2 grid with wide plain paper gutters, each a self-contained miniature scene inside a thin square frame, with a lighter empty centre: (1) a Styrian castle with a moat and swans, (2) a carriage on a moonlit forest road, (3) two girls' hands clasped, (4) a hunchback with a fiddle and two dogs."),
 ("Q2_capitulares", "cuadrado", False, "Four separate small square vignettes arranged in a precise 2x2 grid with wide plain paper gutters, each a self-contained miniature scene inside a thin square frame, with a lighter empty centre: (1) an old oil portrait on an easel, (2) a candle beside a canopy bed, (3) a black cat on a rug, (4) a doctor's bag and a pocket watch."),
 ("Q3_capitulares", "cuadrado", False, "Four separate small square vignettes arranged in a precise 2x2 grid with wide plain paper gutters, each a self-contained miniature scene inside a thin square frame, with a lighter empty centre: (1) an open letter with a black seal, (2) a ruined Gothic chapel, (3) a masked lady's black velvet mask, (4) an old general's sword and cocked hat."),
 ("Q4_capitulares", "cuadrado", False, "Four separate small square vignettes arranged in a precise 2x2 grid with wide plain paper gutters, each a self-contained miniature scene inside a thin square frame, with a lighter empty centre: (1) a woodman's axe on a log, (2) a coffin lid in a crypt, (3) a wooden stake and a lantern, (4) a single rose on a grave."),
 # guardas y contracubierta
 ("G1_guardas", "cuadrado", False, "Seamless repeating wallpaper pattern for book endpapers, in the manner of a printed folk textile: small thorny madder-red roses, pale moths, tiny crescent moons and keys on warm paper, evenly spaced, low contrast, no focal point, edges tile seamlessly."),
 ("V1_contracubierta", "cuadrado", False, "Small emblematic vignette for a book's back cover: an oblong strip of parchment with cabalistic diagrams pinned to a pillow with a pin, a crescent moon and a single thorny rose beside it. Centred, lots of empty paper around."),
]
def corre(t):
    n, fmt, ref, esc = t
    if Path(f"libro/{n}.png").exists(): return f"{n} ya existe"
    cmd = ["python3", "generar.py", n, (REFTXT if ref else "") + esc, fmt, "--dir", "libro"] + (["--ref", REF] if ref else [])
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1200)
    return (r.stdout + r.stderr).strip()[-300:]
with ThreadPoolExecutor(5) as ex:
    for res in ex.map(corre, P): print(res, flush=True)
