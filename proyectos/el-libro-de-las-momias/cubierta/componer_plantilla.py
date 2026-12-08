# Coloca contracubierta, lomo y portada (con su marco) en las zonas seguras de la plantilla de KDP
# (tapa dura, 290 págs., crema: 14,489 × 10,417 in, lomo 0,914 in), a escala 1:1 y 300 ppp.
from PIL import Image; import numpy as np
Image.MAX_IMAGE_PIXELS=None
src=Image.open('responsable_cubierta_completa_marco_reconstruido.jpg').convert('RGB'); W,H=src.size
P=300
seguras={'contra':(0.724,6.368,0.05),'lomo':(6.861,7.628,0.025),'portada':(8.114,13.757,0.05)}; Y0,Y1=0.724,9.693
marco={'contra':(236,240,1908,2890),'lomo':(2082,245,2286,2893),'portada':(2470,240,4130,2890)}
rng=np.random.default_rng(7); base=np.empty((H,W,3))
for c,(m,s) in enumerate([(4.4,2.0),(3.8,2.0),(1.7,1.6)]): base[...,c]=rng.normal(m,s,(H,W))
out=Image.fromarray(np.clip(base,0,255).astype('uint8'))
for n,(sx0,sx1,mm) in seguras.items():
    x0,y0,x1,y1=marco[n]; pieza=src.crop((x0,y0,x1+1,y1+1))
    f=min(1.0,((sx1-sx0)*P-2*mm*P)/pieza.width,((Y1-Y0)*P-2*0.04*P)/pieza.height)
    if f<1: pieza=pieza.resize((round(pieza.width*f),round(pieza.height*f)),Image.LANCZOS)
    px=round((sx0+sx1)/2*P-pieza.width/2); py=round((Y0+Y1)/2*P-pieza.height/2); out.paste(pieza,(px,py))
    print(n,'escala %.3f'%f,'lados %.3f/%.3f in'%(px/P-sx0, sx1-(px+pieza.width)/P),'arriba/abajo %.3f/%.3f in'%(py/P-Y0, Y1-(py+pieza.height)/P))
out.save('el-libro-de-las-momias_cubierta_tapa_dura.jpg',quality=95,dpi=(300,300))
