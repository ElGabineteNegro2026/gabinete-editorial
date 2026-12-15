# Adaptado de el-libro-de-los-cultos-prohibidos/fuente/comillas.py para «El libro de los objetos malditos» (15-12-2026):
# antes de unificar las comillas, normaliza de forma mecánica (función `previo`):
#   - raya de diálogo: guion (-) o semirraya (–) al principio de párrafo → —;
#   - semirraya (–) de diálogo e inciso → — (salvo entre cifras: 1840–1850);
#   - guion (-) de inciso (« -dijo-, ») → — (salvo «978.-» y los compuestos: bric-à-brac);
#   - comillas simples rectas de primer nivel ('atrio') → comillas rectas dobles, que luego reciben su nivel;
#   - apóstrofo recto dentro de palabra (Robin's, D'Urbervilles, Sempr' ab) → ’;
#   - «—»black jacks»» → «—«black jacks»» (comilla de apertura invertida tras una raya).
# Unifica las comillas: « » (1.er nivel), “ ” (2.º), ‘ ’ (3.º); comilla de seguir » en párrafos que continúan una cita;
# coma y punto tras la comilla de cierre (norma de la RAE).
import sys, re, glob
NIV = [("«", "»"), ("“", "”"), ("‘", "’")]
def previo(t):
    t = re.sub(r"^(>\s*)?[-–] *(?=[^->\s])", lambda m: (m.group(1) or "") + "—", t, flags=re.M)
    t = re.sub(r"(?<!\d)–|–(?!\d)", "—", t)
    t = re.sub(r"(?<=[\s(])-(?=[^\s\d>-])", "—", t)                          # apertura de inciso: « -dijo»
    t = re.sub(r"(?<=[^\W\d])-(?=[\s.,;:!?…»”)])", "—", t)     # cierre de inciso: «dijo-,» (no «978.-»)
    t = re.sub(r"(?<=\D[.,;:!?…])-(?=[\s.,;:!?…»”)])", "—", t)
    t = re.sub(r"(?<![\w'])'([^'\n]{1,60}?)'(?![\w'])", r'"\1"', t)
    t = re.sub(r"(?<=\w)'(?=\w|\s)", "’", t)
    t = re.sub(r"—»(?=\w)", "—«", t)
    return t

def procesa(texto):
    texto = previo(texto)
    out_lineas = []; arrastre = 0; avisos = []; pila_prev = []; prev_pre = ''
    for linea in texto.split("\n"):
        if not linea.strip() or linea.startswith(("#", "@")):
            if linea.startswith(("#", "@")): arrastre = 0; pila_prev = []
            prev_pre = ''; out_lineas.append(linea); continue
        pila = []
        # Párrafo que continúa una cita abierta: la comilla de apertura inicial pasa a ser «de seguir»
        cuerpo = linea
        pref = ""
        m = re.match(r'^(>\s*|-->|->)?(\*?)', cuerpo); pre = (m.group(1) or "") + (m.group(2) or "")
        resto = cuerpo[len(pre):]
        bloque = (pre.startswith(("-->", "->", "|")) and prev_pre.startswith(("-->", "->", "|")))
        if bloque and arrastre:
            pila = list(pila_prev)                      # epígrafe o verso de varias líneas: la cita sigue abierta
        elif resto[:1] == "»":
            resto = resto[1:]; pref = "»"; pila = [1] * max(arrastre, 1)
        elif arrastre and resto[:1] in ('“', '"', '«'):
            resto = resto[1:]; pref = "»"; pila = [1] * arrastre
        else:
            pila = []   # el párrafo no continúa la cita
        s = []
        for ch in resto:
            if ch in '«“':
                pila.append(1); s.append(NIV[min(len(pila), 3) - 1][0])
            elif ch in '»”':
                if pila: s.append(NIV[min(len(pila), 3) - 1][1]); pila.pop()
                else: s.append(ch); avisos.append(linea[:80])
            elif ch == '"':
                # recta: cierra si la cita abierta más interna se abrió con recta; si no, abre
                if pila and pila[-1] == 2: s.append(NIV[min(len(pila), 3) - 1][1]); pila.pop()
                else: pila.append(2); s.append(NIV[min(len(pila), 3) - 1][0])
            else:
                s.append(ch)
        nueva = pre + pref + "".join(s)
        arrastre = len(pila); pila_prev = list(pila); prev_pre = pre
        out_lineas.append(nueva)
    t = "\n".join(out_lineas)
    # puntuación tras la comilla de cierre (no tras puntos suspensivos)
    t = re.sub(r'(?<![.…])([,.;:])([»”’])', r'\2\1', t)
    t = re.sub(r'([»”’])\1?\.\.', r'\1.', t)
    t = re.sub(r'\b(etc)([»”’])\.', r'\1.\2.', t)             # la abreviatura conserva su punto: «etc.».
    return t, avisos
def ajuste_poe(t):
    """«El retrato oval»: la cita del volumen (párrafos «Era una joven…» a «¡Estaba muerta!») solo traía la comilla de
    cierre final; se ponen las comillas de seguir y la exclamación del pintor pasa a segundo nivel."""
    a = t.find("«Era una joven"); b = t.find("¡Estaba muerta!«")
    if a < 0 or b < 0: return t
    paras = t[a:b].split("\n\n")
    seg = [paras[0]] + [("»" + x.replace("«¡En verdad, esta es la vida misma!»", "“¡En verdad, esta es la vida misma!”"))
                        if x.strip() else x for x in paras[1:]]
    return t[:a] + "\n\n".join(seg) + "»¡Estaba muerta!»" + t[b + len("¡Estaba muerta!«"):]

if __name__ == "__main__":
    for f in sorted(glob.glob(sys.argv[1] + "/*.md")):
        s = open(f).read(); t, av = procesa(s)
        if f.endswith("03_el-retrato-oval.md"): t = ajuste_poe(t)
        open(f, "w").write(t)
        print(f.split("/")[-1], "| sin pareja:", len(av), av[:2])
