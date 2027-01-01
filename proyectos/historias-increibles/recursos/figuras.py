"""Dibuja las dos figuras de «El clavo», que faltan en la transcripción de Gutenberg, según las describe el texto."""
import math, random, glob
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parents[1]/'laminas'; random.seed(5)
def fuente(pat,t): return ImageFont.truetype(sorted(glob.glob(str(R/'fuentes'/'**'/pat),recursive=True))[0],t)
def trazo(d,pts,a=7,b=None,tem=2.2):
    b=a if b is None else b; P=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(2,int(math.hypot(x1-x0,y1-y0)/3))
        P+=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n) for i in range(n)]
    P.append(pts[-1]); f=random.random()*6
    for i,(x,y) in enumerate(P):
        r=(a+(b-a)*i/len(P))/2; x+=tem*math.sin(i/9+f); y+=tem*math.cos(i/11+f); d.ellipse((x-r,y-r,x+r,y+r),fill=25)
# 1. garabato
W,H=1500,1150; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im)
borde=[(40,60),(1455,35),(1380,300),(1300,470),(1235,640),(1120,800),(1040,960),(905,1110),(60,1100)]
trazo(d,borde+[borde[0]],3,tem=5)
t=Image.new('L',(620,210),0); ImageDraw.Draw(t).text((20,10),'Lambert',font=fuente('Cormorant*Italic*.ttf',165),fill=225); t=t.rotate(4,expand=True,resample=Image.BICUBIC); im.paste(25,(140,75),t)
trazo(d,[(185,305),(420,290),(655,268)],6,3)
trazo(d,[(215,385),(300,380)],13); trazo(d,[(258,382),(262,545)],11,3)                       # clavo de cabeza plana
trazo(d,[(440,640),(436,372),(640,362)],8); trazo(d,[(440,440),(508,370)],6); trazo(d,[(632,364),(634,470)],5)   # horca
trazo(d,[(392,642),(492,638)],7)
def ave(x,y,s,a): trazo(d,[(x,y),(x+35*s,y+14*s),(x+70*s,y+52*s),(x+108*s,y+10*s),(x+150*s,y-6*s)],a)
ave(760,330,1,5); ave(890,420,1.25,13)
x0,y0,x1,y1=200,710,500,990                                                                    # jaula
for i in range(9): x=x0+(x1-x0)*i/8; trazo(d,[(x,y0),(x+4,y1)],5,tem=3)
for i in range(6): y=y0+(y1-y0)*i/5; trazo(d,[(x0-8,y),(x1+10,y-4)],5,tem=3)
for i in range(16): a=i*17; trazo(d,[(x0+a,y0+4),(x0+max(0,a-120),min(y1,y0+4+min(a,120)*1.9))],3,tem=2)
def espiral(x,y,h,v):
    trazo(d,[(x+26*math.sin(k/14*v)+k*.03,y+h*k/220+9*math.cos(k/14*v)) for k in range(221)],8,3,tem=1)
espiral(620,560,390,4.2); espiral(715,540,360,4.8)
trazo(d,[(805,560),(800,900)],15,2); trazo(d,[(875,550),(866,860)],14,2)
for i in range(15):                                                                            # destrucción
    a=random.random()*3.14; cx,cy=1010+random.randint(-28,28),700+random.randint(-28,28); l=random.randint(70,125)
    trazo(d,[(cx-l*math.cos(a),cy-l*math.sin(a)),(cx+l*math.cos(a),cy+l*math.sin(a))],random.randint(5,10),4,tem=4)
im.filter(ImageFilter.GaussianBlur(.8)).save(D/'02_garabato-de-lambert.png')
# 2. corte de la pared
W,H=1200,900; im=Image.new('L',(W,H),255); d=ImageDraw.Draw(im); F=fuente('Cormorant*Italic*.ttf',92)
X,sup,inf,fondo=640,400,500,250       # cara de la pared, agujero
pared=[(90,70),(X,70),(X,sup),(fondo,sup),(fondo,inf),(X,inf),(X,830),(90,830)]
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon(pared,fill=255); ray=Image.new('L',(W,H),255); rd=ImageDraw.Draw(ray)
for k in range(-H,W,26): rd.line((k,H,k+H,0),fill=150,width=3)
im.paste(ray,(0,0),mask); d=ImageDraw.Draw(im); d.line(pared+[pared[0]],fill=25,width=7)
d.line([(90,70),(90,830)],fill=255,width=12)
# clavo inclinado: D arriba en el agujero, apoyado en el canto inferior, gancho hacia arriba
clavo=[(330,sup+12),(X+2,inf-16),(880,560)]; d.line(clavo,fill=25,width=24,joint='curve'); d.polygon([(290,sup+2),(345,sup+2),(338,sup+28)],fill=25)
d.line([(872,560),(930,440)],fill=25,width=24); d.ellipse((866,546,894,574),fill=25)
d.ellipse((846,560,906,660),outline=25,width=8)                                                # anilla de la jaula
for s,x,y in (('A',120,90),('A',120,700),('B',165,395),('C',925,545),('D',300,285)):
    b=d.textbbox((x,y),s,font=F); d.rectangle((b[0]-10,b[1]-8,b[2]+10,b[3]+8),fill=255); d.text((x,y),s,font=F,fill=25)
im.save(D/'02_corte-de-la-pared.png')
