import math
from PIL import Image,ImageDraw,ImageFont
R='/home/user/gabinete-editorial/'
P={'Fécamp':(49.757,.374,'t'),'Valmont':(49.745,.512,'t'),'Gruchet-le-Valasse':(49.566,.498,'b'),'Montivilliers':(49.546,.189,'b'),
'Saint-Wandrille':(49.530,.765,'r'),'Jumièges':(49.432,.819,'l'),'Saint-Georges-de-Boscherville':(49.443,.962,'tb')}
B=(49.413,.852)
W,H=1500,1080;s=2050
def xy(la,lo): return (120+(lo-.13)*s*math.cos(math.radians(49.6)),130+(49.77-la)*s)
im=Image.new('L',(W,H),255);d=ImageDraw.Draw(im);f=ImageFont.truetype(R+'fuentes/'+__import__('os').popen(f'ls {R}fuentes | grep -i "caladea.*italic" | grep -vi bold').read().split()[0],40)
q={k:xy(a,b) for k,(a,b,_) in P.items()}
orden=['Fécamp','Valmont','Gruchet-le-Valasse','Montivilliers','Fécamp']
def seg(a,b): d.line([q[a],q[b]],fill=90,width=4)
for a,b in zip(orden,orden[1:]): seg(a,b)
seg('Valmont','Saint-Wandrille');seg('Saint-Wandrille','Jumièges');seg('Jumièges','Saint-Georges-de-Boscherville')
def star(x,y,r,fill):
    d.polygon([(x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5)) for i in range(10)],fill=fill)
for k,(x,y) in q.items():
    d.ellipse([x-30,y-30,x+30,y+30],fill=255);star(x,y,26,0);t=P[k][2]
    if t=='t': d.text((x,y-34),k,font=f,fill=0,anchor='mb')
    elif t=='b': d.text((x,y+34),k,font=f,fill=0,anchor='mt')
    elif t=='r': d.text((x+40,y),k,font=f,fill=0,anchor='lm')
    elif t=='l': d.text((x-40,y+4),k,font=f,fill=0,anchor='rm')
    else: d.multiline_text((x+10,y-34),'Saint-Georges-\nde-Boscherville',font=f,fill=0,anchor='md',align='center')
x,y=xy(*B);d.ellipse([x-9,y-9,x+9,y+9],fill=0);d.ellipse([x-20,y-20,x+20,y+20],outline=0,width=3);d.text((x+6,y+30),'Alcor',font=f,fill=0,anchor='mt')
box=im.point(lambda p:255-p).getbbox();im.crop((box[0]-30,box[1]-30,box[2]+30,box[3]+30)).save(R+'proyectos/la-condesa-de-cagliostro/laminas/osa-mayor.png',dpi=(300,300))
