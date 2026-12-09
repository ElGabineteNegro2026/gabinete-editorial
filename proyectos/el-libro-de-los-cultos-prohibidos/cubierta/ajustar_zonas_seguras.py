from PIL import Image; import numpy as np
Image.MAX_IMAGE_PIXELS=None
src=Image.open('sc-1.png').convert('RGB'); a=np.asarray(src).astype(int); H,W=a.shape[:2]; P=300
clar=a.max(2)>45
zonas={'contra':(0.717,6.390),'lomo':(6.850,8.257),'portada':(8.717,14.390)}; Y0,Y1=0.713,9.697
regiones={'contra':(0.0,6.62),'lomo':(6.62,8.49),'portada':(8.49,15.11)}
M=0.06
fondo=tuple(int(v) for v in np.median(a[1500:1600,5:60].reshape(-1,3),0)); fondo_lomo=tuple(int(v) for v in np.median(a[1500:1600,int(6.70*P):int(6.75*P)].reshape(-1,3),0))
print('fondo',fondo,fondo_lomo)
out=Image.new('RGB',(W,H),fondo)
# franja del lomo (rectángulo oscuro del original) se conserva como fondo
out.paste(src.crop((int(6.787*P),0,int(8.32*P),H)),(int(6.787*P),0))
for n,(r0,r1) in regiones.items():
    x0,x1=int(r0*P),int(r1*P)
    sub=clar[:,x0:x1]
    cols=np.where(sub.sum(0)>15)[0]; rows=np.where(sub.sum(1)>8)[0]
    bx0,bx1,by0,by1=x0+cols.min(),x0+cols.max()+1,rows.min(),rows.max()+1
    z0,z1=zonas[n]
    tw=(z1-z0-2*M)*P; th=(Y1-Y0-2*M)*P
    f=min(1.0,tw/(bx1-bx0),th/(by1-by0))
    pieza=src.crop((bx0,by0,bx1,by1))
    if f<1: pieza=pieza.resize((round(pieza.width*f),round(pieza.height*f)),Image.LANCZOS)
    cx=(z0+z1)/2*P; cy=(Y0+Y1)/2*P
    px,py=round(cx-pieza.width/2),round(cy-pieza.height/2)
    if n!='lomo':
        # limpiar el panel antes de pegar
        Image.Image.paste(out,Image.new('RGB',(x1-x0,H),fondo),(x0,0))
    out.paste(pieza,(px,py))
    print(n,'contenido %.3f-%.3f x %.3f-%.3f in; escala %.3f; queda a %.3f/%.3f in de los lados y %.3f/%.3f arriba/abajo'%(bx0/P,bx1/P,by0/P,by1/P,f,px/P-z0,z1-(px+pieza.width)/P,py/P-Y0,Y1-(py+pieza.height)/P))
out.save('cubierta_corregida.png')
