#!/usr/bin/env python3
"""Código de barras EAN-13 (ISBN) en SVG vectorial, barras negras puras. Uso: python3 ean13.py 9798152362671 salida.svg"""
import sys
L = ["0001101","0011001","0010011","0111101","0100011","0110001","0101111","0111011","0110111","0001011"]
G = ["0100111","0110011","0011011","0100001","0011101","0111001","0000101","0010001","0001001","0010111"]
R = ["1110010","1100110","1101100","1000010","1011100","1001110","1010000","1000100","1001000","1110100"]
PAR = ["LLLLLL","LLGLGG","LLGGLG","LLGGGL","LGLLGG","LGGLLG","LGGGLL","LGLGLG","LGLGGL","LGGLGL"]
def control(d12): return (10 - sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(d12)) % 10) % 10
def modulos(cod):
    assert len(cod) == 13 and control(cod[:12]) == int(cod[12]), "dígito de control incorrecto"
    m = "101"
    for c, p in zip(cod[1:7], PAR[int(cod[0])]): m += (L if p == "L" else G)[int(c)]
    m += "01010"
    for c in cod[7:]: m += R[int(c)]
    return m + "101"
cod, out = sys.argv[1], sys.argv[2]
m = modulos(cod); x = 1.0                     # 1 módulo = 1 unidad; 95 módulos + 11 de margen a cada lado
W = 95 + 22; H = 46
guardas = set(list(range(0, 3)) + list(range(45, 50)) + list(range(92, 95)))
rects = []
for i, b in enumerate(m):
    if b == "1":
        h = H - 4 if i in guardas else H - 10
        rects.append(f'<rect x="{11 + i}" y="0" width="1.02" height="{h}" fill="#000"/>')
txt = ""
open(out, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H + 2}">{"".join(rects)}{txt}</svg>')
print("ok", cod, "control", control(cod[:12]))
