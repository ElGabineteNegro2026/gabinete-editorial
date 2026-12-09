import pypdf, fitz, re
import numpy as np
from PIL import Image, ImageFilter
from pypdf.generic import DecodedStreamObject, NameObject
Image.MAX_IMAGE_PIXELS=None
P=300; k=P/72
r=pypdf.PdfReader('cubierta_v3.pdf'); w=pypdf.PdfWriter(); w.append(r); p=w.pages[0]
c=p.get_contents().get_data().decode('latin-1').split('\n'); out=[]; i=0
while i<len(c):
    l=c[i]
    if l.startswith('q '):
        j=i
        while c[j].strip()!='Q': j+=1
        m=re.match(r'q ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) cm',l)
        e=float(m.group(5)) if m else 0
        if e>=599 and not any(f'/x{n} Do' in l for n in (4,5,6,7,8,9)): out+=c[i:j+1]
        i=j+1; continue
    out.append(l); i+=1
s=DecodedStreamObject(); s.set_data('\n'.join(out).encode('latin-1')); p[NameObject('/Contents')]=w._add_object(s); w.write('solo_textos_portada.pdf')
d=fitz.open('solo_textos_portada.pdf')
pix=d[0].get_pixmap(dpi=300,alpha=True,clip=fitz.Rect(630.5,49.5,1032.5,704.5)); pix.save('textos_portada.png')
im9=[im for im in r.pages[0].images if im.name.startswith('x9')][0].image.convert('RGB')
marco=Image.open('marco_limpio.png').convert('RGB'); W,H=marco.size
box=(int((673-630.5)*k), int((258-49.5)*k), int((993-630.5)*k), int((658-49.5)*k))
im9=im9.resize((box[2]-box[0], box[3]-box[1]), Image.LANCZOS)
capa=Image.new('RGB',(W,H),(0,0,0)); capa.paste(im9,box[:2])
xl=np.load('arco_xl.npy'); xr=np.load('arco_xr.npy')
g=int(0.10*P); M=np.zeros((H,W),np.uint8)
for y in range(H):
    a0=int(xl[y])+g; a1=int(xr[y])-g
    if a1>a0: M[y,a0:a1]=255
Mi=Image.fromarray(M).filter(ImageFilter.GaussianBlur(18))
capa=Image.composite(capa, Image.new('RGB',(W,H),(0,0,0)), Mi)
base=np.maximum(np.asarray(marco).astype(int), np.asarray(capa).astype(int))
base=Image.fromarray(base.astype('uint8')).convert('RGBA')
t=Image.open('textos_portada.png').convert('RGBA')
if t.size!=(W,H): t=t.resize((W,H))
base.alpha_composite(t)
base.convert('RGB').save('portada_nueva.png')
base.convert('RGB').resize((W//3,H//3)).save('portada_nueva_prev.png')
print(im9.size,(W,H))
