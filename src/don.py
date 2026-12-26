from PIL import Image,ImageDraw,ImageFont
import random
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def outline(im):
    a=im.load();o=im.copy();p=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def layer():
    im=Image.new('RGBA',(48,32));return im,ImageDraw.Draw(im)
def put(base,l):base.alpha_composite(outline(l))
def bowl(body,dark,rim,inner,band=None):
    """donburi: wide mouth, round body, foot ring, rice heaped inside"""
    base,_=layer()
    l,d=layer()
    d.rectangle([17,28,31,30],fill=C(dark))
    d.chord([5,6,43,30],0,180,fill=C(body))
    d.chord([9,10,39,29],20,160,fill=C(body))
    for x in range(30,44):
        for y in range(18,31):
            if l.getpixel((x,y))==C(body) and (x-24)*.55+(y-18)>9:d.point((x,y),fill=C(dark))
    d.ellipse([5,12,43,24],fill=C(rim));d.ellipse([7,13,41,22],fill=C(inner))
    if band:
        col,kind=band
        for x in range(8,41,5):
            if kind=='dot':d.rectangle([x,25-abs(x-24)//9,x+1,26-abs(x-24)//9],fill=C(col))
            else:d.line([(x,27-abs(x-24)//6),(x+2,24-abs(x-24)//6)],fill=C(col))
    d.line([(9,23),(11,25)],fill=C('ffffff'))
    put(base,l)
    l,d=layer()
    d.ellipse([9,11,39,21],fill=C('fffaf0'))
    r=random.Random(3)
    for _ in range(26):
        x,y=r.randint(11,37),r.randint(14,20)
        if l.getpixel((x,y))[3]:d.point((x,y),fill=C('e4dccc'))
    base.alpha_composite(l)
    return base
def tendon():
    im=bowl('46282a','2c181c','b8342c','5a2a20',('e8b84c','dot'))
    l,d=layer();d.chord([9,9,39,27],180,360,fill=C('fffaf0'));d.ellipse([9,13,39,22],fill=C('fffaf0'))   # heaped rice
    r=random.Random(4)
    for _ in range(46):
        x,y=r.randint(10,38),r.randint(10,21)
        if l.getpixel((x,y))[3]:d.point((x,y),fill=C('dcd4c4'))
    put(im,l)
    l,d=layer()   # shiso leaf behind
    d.polygon([(12,11),(13,6),(16,7),(17,3),(20,6),(23,5),(22,9),(24,11),(19,14),(15,14)],fill=C('4c9a34'));d.line([(15,12),(20,7)],fill=C('90cc58'))
    put(im,l)
    def crisp(pts,base,specks,seed,n=26):   # battered piece: bumpy golden crust
        l,d=layer();d.polygon(pts,fill=C(base))
        r=random.Random(seed);xs=[p[0] for p in pts];ys=[p[1] for p in pts];m=l.copy()
        for _ in range(n*3):
            x,y=r.randint(min(xs),max(xs)),r.randint(min(ys),max(ys))
            if 0<=x<48 and 0<=y<32 and m.getpixel((x,y))[3]:d.point((x,y),fill=C(r.choice(specks)))
        return l,d
    GOLD=['ffd870','ffd870','fff0b0','c47820']
    l,d=crisp([(27,9),(29,4),(34,2),(39,4),(41,9),(37,12),(31,12)],'e8a030',GOLD,11)   # kakiage at the back
    for p in((31,6),(35,4),(36,9),(33,10)):d.line([p,(p[0]+2,p[1]-1)],fill=C('f07820'))
    for p in((34,7),(38,7)):d.point(p,fill=C('58a838'))
    put(im,l)
    l,d=layer();d.ellipse([7,12,18,17],fill=C('f0b030'));d.point([(8,14),(12,15),(16,14)],fill=C('ffd870'));put(im,l)   # shiitake: battered underside
    l,d=layer();d.chord([5,4,21,21],180,360,fill=C('6e3c20'));d.line([(7,9),(10,6),(14,5)],fill=C('9a5c34'))
    d.line([(9,7),(14,12)],fill=C('ffe4b0'),width=2);d.line([(14,7),(9,12)],fill=C('ffe4b0'),width=2)   # star cut
    put(im,l)
    def ebi(pts,tail,seed):
        l,d=layer();d.line(pts,fill=C('e8a030'),width=5,joint='curve')
        r=random.Random(seed)
        for x,y in pts:d.ellipse([x-2,y-2,x+2,y+2],fill=C('e8a030'))
        for _ in range(30):
            i=r.randrange(len(pts)-1);t=r.random();x=pts[i][0]+(pts[i+1][0]-pts[i][0])*t+r.randint(-2,2);y=pts[i][1]+(pts[i+1][1]-pts[i][1])*t+r.randint(-2,1)
            d.point((x,y),fill=C(r.choice(GOLD)))
        put(im,l)
        l,d=layer();d.polygon(tail,fill=C('e84a30'));d.line([tail[0],tail[1]],fill=C('ff9470'));put(im,l)
    ebi([(17,14),(22,9),(25,5)],[(24,4),(26,0),(28,2),(31,1),(29,6),(26,7)],1)
    ebi([(19,17),(27,13),(34,11)],[(35,10),(38,5),(40,8),(44,7),(39,12),(36,13)],2)
    ebi([(17,19),(26,18),(34,16)],[(36,15),(40,12),(41,15),(45,15),(40,18),(36,19)],3)
    l,d=crisp([(8,18),(10,14),(15,13),(19,16),(18,20),(12,21)],'f0b030',['ffd870','fff0b0','c47820'],21,14)   # sweet potato
    d.ellipse([11,15,16,19],fill=C('ffdc58'));d.point([(12,16),(13,16)],fill=C('fff4a8'));put(im,l)
    l,d=layer();d.line([(21,13),(19,10)],fill=C('58a838'),width=3);d.point((18,8),fill=C('2e6c28'));put(im,l)   # green pepper
    l,d=crisp([(28,20),(29,17),(34,17),(36,20),(32,22)],'e8a030',GOLD,31,10)   # lotus root
    d.ellipse([30,18,34,21],fill=C('ffe4a0'));d.point([(31,19),(33,20)],fill=C('c47820'));put(im,l)
    return im
def sakedon():
    import math
    im=bowl('3c62a8','284478','e8f0fc','9cb4dc',('e8f0fc','line'))
    l,d=layer();d.polygon([(7,13),(9,8),(13,10),(15,6),(18,10),(16,15),(10,16)],fill=C('4c9a34'));d.line([(11,13),(15,8)],fill=C('90cc58'));put(im,l)
    ring,rd=layer()
    N=7;step=2*math.pi/N
    for i in sorted(range(N),key=lambda i:math.sin(i*step-math.pi/2)):
        a=i*step-math.pi/2
        def P(r,t,h=0):return (round(24+math.cos(a+t)*15*r),round(15+math.sin(a+t)*7.6*r-h))
        pts=[P(.2,-.5,3),P(.6,-.55,3),P(.93,-.42,1),P(1.04,-.1),P(1.0,.3),P(.75,.6,1),P(.3,.6,3)]
        rd.polygon(pts,fill=C('ff844a'),outline=C('d24c20'))
        rd.line([P(.45,-.3,3),P(.75,-.25,2),P(.95,-.05)],fill=C('ffa878'))      # glossy side
        rd.line([P(.42,.05,3),P(.66,.18,2),P(.86,.42)],fill=C('ffe0cc'))        # fat stripes
        rd.line([P(.62,-.22,3),P(.82,0,2),P(.97,.2)],fill=C('ffd0b4'))
    put(im,ring)
    l,d=layer();d.ellipse([20,8,28,16],fill=C('ff9c10'));d.ellipse([20,8,27,14],fill=C('ffbc24'));d.ellipse([21,9,25,12],fill=C('ffd448'));d.rectangle([22,10,23,10],fill=C('fff8c8'));put(im,l)
    l,d=layer();d.polygon([(34,19),(35,16),(37,15),(39,17),(39,20),(36,21)],fill=C('98c844'));d.point([(36,17),(37,17)],fill=C('d8ec90'));put(im,l)
    d=ImageDraw.Draw(im)
    for x,y in((19,16),(29,10),(28,17),(18,11),(24,18)):d.rectangle([x,y,x+1,y],fill=C('58a838'))
    return im
def gyudon():
    im=bowl('d8702c','a84c18','fff0d0','b86020',('fff0d0','dot'))
    l,d=layer()
    d.polygon([(8,17),(10,13),(14,11),(18,8),(24,9),(29,7),(34,11),(38,13),(40,17),(35,20),(27,21),(16,21),(11,20)],fill=C('8c4c2c'))
    put(im,l)
    r=random.Random(7);d=ImageDraw.Draw(im)
    for x,y in((11,15),(16,11),(23,10),(30,10),(33,15),(14,18),(22,19),(29,18),(36,16),(19,14),(27,14)):
        d.line([(x-2,y+1),(x,y-1),(x+2,y),(x+4,y-1)],fill=C('b87048'),width=2);d.line([(x-1,y+2),(x+3,y+1)],fill=C('5c2c18'));d.point((x+1,y-1),fill=C('e8a878'))
    for x,y in((13,13),(25,12),(32,18),(18,19),(35,13)):d.line([(x,y),(x+2,y-1),(x+4,y)],fill=C('f8e4b8'))   # onion
    l,d=layer();d.ellipse([20,10,28,16],fill=C('ffb018'));d.ellipse([21,10,27,14],fill=C('ffc830'));d.line([(22,11),(24,11)],fill=C('fff4b0'));put(im,l)    # yolk
    l,d=layer()   # red ginger
    for x,y in((33,9),(35,11),(31,11),(34,7)):d.line([(x,y),(x+2,y+3)],fill=C('e83458'),width=2);d.point((x,y),fill=C('ff8ca0'))
    put(im,l)
    d=ImageDraw.Draw(im)
    for x,y in((15,15),(17,13),(30,15),(24,18),(12,17)):d.rectangle([x,y,x+1,y],fill=C('78c040'))
    return im
def tomatodon():
    im=bowl('46282a','2c181c','b8342c','5a2a20')
    l,d=layer();d.chord([9,8,39,26],180,360,fill=C('fffaf0'));d.ellipse([9,12,39,21],fill=C('fffaf0'));put(im,l)
    l,d=layer()   # thick tomato sauce ladled over the rice, running to one side
    d.polygon([(11,15),(13,11),(17,9),(22,7),(28,8),(33,10),(36,13),(37,17),(34,19),(31,17),(29,21),(25,20),(21,21),(18,18),(14,19)],fill=C('d83c20'))
    d.line([(14,17),(18,16),(21,19),(26,18),(29,19),(31,15),(35,17)],fill=C('a82818'))
    d.line([(15,12),(19,10)],fill=C('ff7c50'));put(im,l)
    def wedge(pts,core):   # a soft stewed wedge: skin edge, pale flesh, seed pocket
        l,d=layer()
        d.polygon(pts,fill=C('f4603c'));d.line([pts[0],pts[1],pts[2]],fill=C('b42018'))
        x,y=core
        d.ellipse([x-2,y-1,x+2,y+1],fill=C('ff9c60'));d.point([(x-1,y),(x+1,y)],fill=C('ffe490'))
        d.point((x,y-2),fill=C('ffc0a0'))
        put(im,l)
    wedge([(17,12),(18,8),(22,6),(26,9),(22,13)],(21,10))
    wedge([(27,8),(32,9),(35,13),(31,15),(26,13)],(30,11))
    wedge([(12,15),(14,11),(18,11),(21,15),(17,17)],(16,14))
    wedge([(21,14),(25,11),(30,13),(31,17),(24,18)],(26,15))
    d=ImageDraw.Draw(im)
    for x,y in((23,9),(20,17),(32,17),(14,17)):   # soft egg bits
        d.rectangle([x,y,x+2,y],fill=C('ffd848'));d.point((x+1,y-1),fill=C('fff0a0'))
    for x,y in((24,7),(19,13),(28,16),(33,12),(23,19)):d.rectangle([x,y,x+1,y],fill=C('58b038'))
    return im
