# Cubierta de «El libro de los cultos prohibidos» para N páginas (tapa dura KDP, crema): lomo = 0,189 + 0,0025·N in
import sys, re, pypdf, subprocess
import numpy as np
from PIL import Image
from pypdf.generic import DecodedStreamObject, NameObject, RectangleObject
Image.MAX_IMAGE_PIXELS=None
N=int(sys.argv[1]); LOMO=round(0.189+0.0025*N,3); ANCHO=round(13.575+LOMO,3)
P=300; k=P/72
L0=488.6929; OLD=110.44632; NEW=LOMO*72; D=OLD-NEW; HALF=D/2
r=pypdf.PdfReader('cubierta_v3.pdf'); w=pypdf.PdfWriter(); w.append(r); p=w.pages[0]
c=p.get_contents().get_data().decode('latin-1').split('\n')
num=r'(-?[\d.]+(?:e-?\d+)?)'
def fmt(x):
    s=('%.6f'%x).rstrip('0').rstrip('.'); return '0' if s in ('-0','') else s
out=[]; i=0
while i<len(c):
    l=c[i]
    if l.startswith('q ') and ('/x11 Do' in l or '/x12 Do' in l):   # imágenes del lomo: se ponen limpias después
        j=i
        while c[j].strip()!='Q': j+=1
        i=j+1; continue
    m=re.match(r'^q '+' '.join([num]*6)+r' cm(.*)$', l)
    if m:
        a,b,cc,dd,e,f=[float(x) for x in m.groups()[:6]]; rest=m.group(7)
        if abs(e-L0)<0.01 and 'scn 0 0 m 110.44632 0 l 110.44632 750 l' in rest: rest=rest.replace('110.44632',f'{NEW:.5f}')
        elif 495<e<506 and re.search(r' 0 0 m (90|82) 0 l', rest):
            wd=float(re.search(r' 0 0 m (\d+) 0 l',rest).group(1)); nw=wd-D
            rest=re.sub(r'0 0 m %d 0 l %d (\d+) l'%(wd,wd), lambda mm:f'0 0 m {nw:.4f} 0 l {nw:.4f} {mm.group(1)} l', rest)
        elif L0<e<L0+OLD: e-=HALF
        elif e>=L0+OLD-0.5: e-=D
        l='q '+' '.join(fmt(x) for x in (a,b,cc,dd,e,f))+' cm'+rest
    out.append(l); i+=1
s=DecodedStreamObject(); s.set_data('\n'.join(out).encode('latin-1')); p[NameObject('/Contents')]=w._add_object(s)
p.mediabox=RectangleObject([0,0,ANCHO*72,750]); p.cropbox=RectangleObject([0,0,ANCHO*72,750])
w.write(f'cubierta_{N}b.pdf')
subprocess.run(['pdftoppm','-r','300','-png',f'cubierta_{N}b.pdf',f'c{N}b'],check=True)
A=np.asarray(Image.open(f'c{N}b-1.png').convert('RGB')).astype(int)
for name,(wpt,hpt,x,y) in (('x11',(61,197.11372,513.416-HALF,487.8863)),('x12',(61,23.921568,513.416-HALF,50.07843))):
    a=np.asarray(Image.open(name+'_limpio.png').convert('RGB').resize((round(wpt*k),round(hpt*k)),Image.LANCZOS)).astype(int)
    a=np.clip((a-12)*255/243,0,255)
    x0=round(x*k); y0=round((750-y-hpt)*k)
    A[y0:y0+a.shape[0], x0:x0+a.shape[1]]=np.maximum(A[y0:y0+a.shape[0], x0:x0+a.shape[1]], a)
Image.fromarray(A.astype('uint8')).save('c448c-1.png')
# zonas seguras: las de la plantilla de 448 págs., desplazadas con el lomo
dl=LOMO-1.309
s=open('montar_448.py').read()
s=s.replace("zonas={'contra':(0.714,6.384),'lomo':(6.838,8.036),'portada':(8.490,14.159)}",
            f"zonas={{'contra':(0.714,6.384),'lomo':(6.838,{8.036+dl:.3f}),'portada':({8.490+dl:.3f},{14.159+dl:.3f})}}")
s=s.replace("regiones={'contra':(0.0,6.62),'lomo':(6.62,8.27),'portada':(8.27,14.884)}", f"regiones={{'contra':(0.0,6.62),'lomo':(6.62,8.27),'portada':(8.27,{ANCHO})}}")
s=s.replace("out.paste(Image.new('RGB',(int(8.096*P)-int(6.787*P),H),fl),(int(6.787*P),0))", f"out.paste(Image.new('RGB',(int({6.787+LOMO:.3f}*P)-int(6.787*P),H),fl),(int(6.787*P),0))")
s=s.replace("src.paste(por,(int(11.33*P-por.width/2),int(0.75*P)))", f"src.paste(por,(int({11.33+dl:.3f}*P-por.width/2),int(0.75*P)))")
exec(compile(s,'montar','exec'))
print('N',N,'lomo',LOMO,'ancho',ANCHO)
