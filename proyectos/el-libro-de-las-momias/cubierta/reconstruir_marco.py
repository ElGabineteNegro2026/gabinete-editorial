# Reconstruye el marco doble de contracubierta y portada de «El libro de las momias»:
# en el original, los filetes exteriores derecho e inferior y la esquina inferior derecha quedaron truncados.
# Lado derecho = espejo del izquierdo; lado inferior = espejo del superior; esquina inferior derecha = la superior
# izquierda girada 180°; en las esquinas superior derecha e inferior izquierda solo se completa el filete exterior.
from PIL import Image; import numpy as np
from scipy import ndimage
Image.MAX_IMAGE_PIXELS=None
src=np.asarray(Image.open('responsable_cubierta_completa_reparada.jpg').convert('RGB')).copy()
def claro(a): return a.astype(int).max(2)>60          # sobre fondo negro, todo lo claro es marco, adorno o texto
rng=np.random.default_rng(3)
def negro(h,w):
    b=np.empty((h,w,3))
    for c,(m,s) in enumerate([(4.4,2.0),(3.8,2.0),(1.7,1.6)]): b[...,c]=rng.normal(m,s,(h,w))
    return np.clip(b,0,255).astype('uint8')
S=400; BAND=42
out=src.copy()
paneles={'contra':(238,242,1906,2888),'portada':(2472,242,4128,2888)}   # filete exterior: izq., sup., der., inf.
yy,xx=np.mgrid[0:S,0:S]
for n,(L,T,R,B) in paneles.items():
    out[T+S-8:B-S+9, R-BAND+1:R+3]=src[T+S-8:B-S+9, L-2:L+BAND][:, ::-1]      # lado derecho
    out[B-BAND+1:B+3, L+S-8:R-S+9]=src[T-2:T+BAND, L+S-8:R-S+9][::-1]          # lado inferior
    tl=src[T-2:T-2+S, L-2:L-2+S]
    zona=((xx+yy)<300)|(xx<BAND+2)|(yy<BAND+2)     # adorno (llega a x+y ≈ 290; el texto más cercano, ≈ 320) y filetes
    for esq,(pat,x0,y0,z) in {'TR':(tl[:, ::-1],R+3-S,T-2,zona[:, ::-1]),
                             'BL':(tl[::-1],L-2,B+3-S,zona[::-1]),
                             'BR':(tl[::-1, ::-1],R+3-S,B+3-S,zona[::-1, ::-1])}.items():
        reg=out[y0:y0+S, x0:x0+S].copy()
        borra=ndimage.binary_dilation(claro(reg),iterations=2)&z
        reg[borra]=negro(S,S)[borra]
        pon=ndimage.binary_dilation(claro(pat),iterations=1)&z
        reg[pon]=pat[pon]
        out[y0:y0+S, x0:x0+S]=reg
    # restos claros fuera del filete exterior (bajo el inferior y a la derecha del derecho)
    for (ya,yb,xa,xb) in ((B+3,B+30,L-10,R+30),(T-10,B+30,R+3,R+30)):
        reg=out[ya:yb,xa:xb]; m=claro(reg); reg[m]=negro(*reg.shape[:2])[m]
Image.fromarray(out).save('responsable_cubierta_completa_marco_reconstruido.jpg',quality=95,dpi=(300,300))
