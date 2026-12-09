import typst
from PIL import Image; import numpy as np
Image.MAX_IMAGE_PIXELS=None
P=300
# base: cubierta vectorial de 448 págs. (lomo rehecho) rasterizada + texto nuevo de contracubierta
t=Image.open('texto_contra.png'); a=np.asarray(t)[...,3]; ys=np.where(a.max(1)>0)[0]; xs=np.where(a.max(0)>0)[0]
t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
cub=Image.open('c448c-1.png').convert('RGBA')
cub.alpha_composite(t,(int(257.5/72*P-t.width/2),int(152/72*P)))
src=cub.convert('RGB'); W,H=src.size
# portada nueva: marco completo + ilustración dentro del arco
por=Image.open('portada_nueva.png').convert('RGB')
fondo=(12,12,12)
src.paste(Image.new('RGB',(W-int(8.27*P),H),fondo),(int(8.27*P),0))
src.paste(por,(int(11.33*P-por.width/2),int(0.75*P)))
a=np.asarray(src).astype(int); clar=a.max(2)>45
# zonas seguras de la plantilla de KDP (448 págs., 14,884 × 10,417 in)
zonas={'contra':(0.714,6.384),'lomo':(6.838,8.036),'portada':(8.490,14.159)}; Y0,Y1=0.714,9.70
regiones={'contra':(0.0,6.62),'lomo':(6.62,8.27),'portada':(8.27,14.884)}
M=0.06
out=Image.new('RGB',(W,H),fondo)
fl=tuple(int(v) for v in open('fondo_lomo.txt').read().split(','))
out.paste(Image.new('RGB',(int(8.096*P)-int(6.787*P),H),fl),(int(6.787*P),0))   # lomo liso debajo: sin restos desplazados
for n,(r0,r1) in regiones.items():
    x0,x1=int(r0*P),min(W,int(r1*P)); sub=clar[:,x0:x1]
    cols=np.where(sub.sum(0)>15)[0]; rows=np.where(sub.sum(1)>8)[0]
    bx0,bx1,by0,by1=x0+cols.min(),x0+cols.max()+1,rows.min(),rows.max()+1
    z0,z1=zonas[n]; mm=0.03 if n=='lomo' else M
    f=min(1.0,((z1-z0-2*mm)*P)/(bx1-bx0),((Y1-Y0-2*M)*P)/(by1-by0))
    pieza=src.crop((bx0,by0,bx1,by1))
    if f<1: pieza=pieza.resize((round(pieza.width*f),round(pieza.height*f)),Image.LANCZOS)
    px,py=round((z0+z1)/2*P-pieza.width/2),round((Y0+Y1)/2*P-pieza.height/2)
    if n!='lomo': out.paste(Image.new('RGB',(x1-x0,H),fondo),(x0,0))
    out.paste(pieza,(px,py))
    print(n,'escala %.3f; márgenes %.3f/%.3f (lados) %.3f/%.3f (arriba/abajo)'%(f,px/P-z0,z1-(px+pieza.width)/P,py/P-Y0,Y1-(py+pieza.height)/P))
out.save('cubierta_448_final.png')
