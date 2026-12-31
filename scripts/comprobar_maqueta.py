#!/usr/bin/env python3
"""Comprueba que todos los párrafos de texto/ están en el PDF de imprenta. Uso: python3 scripts/comprobar_maqueta.py proyectos/<slug>

Detecta el fallo de «# PARTE» seguido de «## RELATO» sin subtítulo: el relato se toma como subtítulo y su texto se pierde (31-12-2026)."""
import sys,re,subprocess,glob,unicodedata
# comprueba que cada párrafo del texto está en el PDF (primeras palabras)
P=sys.argv[1]
pdf=glob.glob(P+'/interior/*.pdf')[0]
t=subprocess.run(['pdftotext','-raw',pdf,'-'],capture_output=True,text=True).stdout
n=lambda s:re.sub(r'[^a-záéíóúüñ]','',unicodedata.normalize('NFC',s.lower().replace('\u00ad','')))
T=n(t);miss=0;tot=0
for f in sorted(glob.glob(P+'/texto/*.md')):
    for l in open(f):
        l=l.strip()
        if len(l)<60 or l[0] in '#%@!' : continue
        l=re.sub(r'\^\[.*?\]','',l);k=n(l)[-28:];k2=n(l)[:28];tot+=1
        if k2 not in T and k not in T: miss+=1;print(f[-22:],l[:80])
print('párrafos',tot,'faltan',miss)
