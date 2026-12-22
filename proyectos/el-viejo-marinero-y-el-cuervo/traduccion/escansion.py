#!/usr/bin/env python3
"""Escansión aproximada: recuento mínimo-máximo de sílabas (con/sin sinalefas) y aviso de versos fuera de la medida.
Uso: escansion.py fichero.txt 7,9,11   |   escansion.py cuervo_es.txt 16,8"""
import re, sys, itertools
V="aeiouáéíóúü"; F="aeoáéó"; AC="áéíóú"
def silabas(p):
    p=p.lower().replace("qu","k").replace("gue","ge").replace("gui","gi").replace("gué","gé").replace("guí","gí")
    if p=="y": return ["y"],0
    p=re.sub(r"y(?![aeiouáéíóú])","i",p); p=p.replace("h","")
    nuc=[]
    for g in re.findall(f"[{V}]+",p):
        act=g[0]
        for a,b in zip(g,g[1:]):
            if (a in F and b in F) or (a in "íú" and b in F) or (a in F and b in "íú"): nuc.append(act); act=b
            else: act+=b
        nuc.append(act)
    if not nuc: return [],0
    ac=[i for i,n in enumerate(nuc) if any(c in AC for c in n)]
    if ac: pos=len(nuc)-1-ac[0]
    else: pos=1 if (p[-1] in "aeiouns" and len(nuc)>1) else 0
    return nuc,pos
def mide(l):
    ws=re.findall(r"[a-záéíóúüñA-ZÁÉÍÓÚÜÑ]+",l)
    n=0; sin=0; pos=0
    prev=None
    for w in ws:
        s,q=silabas(w)
        if not s: continue
        n+=len(s); pos=q
        wl=w.lower(); ini=wl.lstrip("h")
        if prev and prev[-1] in V+"y" and (ini[0] in V or wl=="y") and not re.match("hie|hue",wl): sin+=1
        prev=wl
    aj={0:1,1:0,2:-1}.get(pos,0)
    return n-sin+aj, n+aj
if __name__=="__main__":
    obj=[int(x) for x in sys.argv[2].split(",")]; mal=0; tot=0
    for i,l in enumerate(open(sys.argv[1],encoding="utf-8"),1):
        l=l.strip()
        if not l or l[0]=="@" or l.isupper(): continue
        tot+=1; a,b=mide(l)
        if not any(a<=o<=b for o in obj): mal+=1; print(i,(a,b),l)
    print(f"{mal} dudosos de {tot}")
