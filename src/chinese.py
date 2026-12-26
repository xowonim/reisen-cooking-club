import math
import random
from PIL import Image,ImageDraw
K=(74,46,38,255)
def _C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def _out(im):
    a=im.load();o=im.copy();p=o.load();w,h=im.size
    for y in range(h):
        for x in range(w):
            if not a[x,y][3] and any(0<=x+i<w and 0<=y+j<h and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def _bowl(rim,body,band,soup):
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.rectangle([17,28,30,30],fill=_C(body))
    d.chord([3,3,44,30],0,180,fill=_C(body))
    for x in range(8,42,5):d.line([(x,23),(x+2,25)],fill=_C(band))
    d.ellipse([3,9,44,23],fill=_C(rim));d.ellipse([6,11,41,21],fill=_C(soup))
    return im,d
def _jbase():
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.rectangle([17,28,30,30],fill=_C('e4ded6'))
    d.chord([2,2,45,30],0,180,fill=_C('f4f0ea'))
    d.line([(6,23),(13,27),(34,27),(41,23)],fill=_C('c8382c'))
    d.ellipse([2,7,45,24],fill=_C('ffffff'));d.ellipse([5,9,42,22],fill=_C('ddd4c8'))
    return im,d
def noodles(d,box,cols,n,seed):
    lo,mid,hi=map(_C,cols);R=random.Random(seed);x0,y0,x1,y1=box
    d.ellipse(box,fill=mid)
    cx,cy,rx,ry=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2,(y1-y0)/2
    for i in range(n):
        t=R.random()*6.283;r=R.random()**.5*.8
        x,y=cx+math.cos(t)*rx*r,cy+math.sin(t)*ry*r
        w=R.randint(7,12);h=R.randint(3,6);a=R.randint(0,359)
        d.arc([x-w/2,y-h/2+1,x+w/2,y+h/2+1],a,a+130,fill=lo)
        d.arc([x-w/2,y-h/2,x+w/2,y+h/2],a,a+130,fill=hi)
def chunks(d,pts,seed):
    R=random.Random(seed)
    for x,y in pts:
        c,l=R.choice((('b87838','ecc078'),('d8b060','fff0b0'),('8a4824','c88050')))
        d.rectangle([x,y,x+2,y+1],fill=_C(c));d.line([(x,y),(x+1,y)],fill=_C(l));d.point((x+2,y+2),fill=_C('100600'))
def cucumber(d,x,y):
    for k,(a,b) in enumerate(((( 0,3),(7,0)),((0,1),(8,3)),((2,4),(8,1)))):
        p=[(x+a[0],y+a[1]),(x+b[0],y+b[1])]
        d.line([(p[0][0],p[0][1]+1),(p[1][0],p[1][1]+1)],fill=_C('2c6420'));d.line(p,fill=_C(('c4ec84','8ccc50','e4f8b4')[k]))
def jjajang():   # sauce poured on one side, noodles showing on the other
    im,d=_jbase();noodles(d,[7,7,40,21],('d09428','f6cc58','ffec9c'),70,2)
    d.polygon([(19,8),(27,5),(34,7),(40,11),(41,15),(37,19),(32,18),(29,21),(24,17),(21,18),(20,14),(17,12)],fill=_C('1e0c04'))
    d.polygon([(22,9),(28,6),(34,8),(38,12),(36,16),(30,16),(25,14),(21,12)],fill=_C('42200e'))
    chunks(d,[(24,9),(31,9),(34,13),(27,13),(23,15),(31,16)],4)
    d.line([(26,7),(30,7)],fill=_C('c08860'));d.point([(36,10),(22,11),(33,15)],fill=_C('fff4e0'))
    cucumber(d,10,8)
    return _out(im)
def jjamppong():
    # black stone bowl, red broth, seafood and vegetables heaped above the rim
    im,d=_bowl('4a3a3c','2e2428','c8a050','d02a18');R=random.Random(9)
    d.ellipse([7,12,40,20],fill=_C('e4401c'))
    d.ellipse([9,15,20,19],fill=_C('ff7a28'));d.ellipse([28,16,37,19],fill=_C('ff7a28'))
    d.ellipse([12,9,35,18],fill=_C('f07a28'))
    for x,y in((12,13),(16,16),(24,17),(30,13),(14,10),(27,10)):                    # noodles
        d.line([(x,y),(x+3,y-2),(x+6,y)],fill=_C('ffd870'));d.line([(x,y+1),(x+3,y-1),(x+6,y+1)],fill=_C('b86414'))
    def mussel(x,y,flip):                                                            # open shell, orange meat
        pts=[(x,y+5),(x+2,y),(x+7,y-2),(x+10,y+1),(x+7,y+6),(x+3,y+7)]
        if flip:pts=[(2*x+10-a,b) for a,b in pts]
        d.polygon(pts,fill=_C('1c1a26'),outline=_C('4a2e26'))
        d.ellipse([x+3,y+1,x+8,y+5],fill=_C('f8a430'));d.line([(x+4,y+2),(x+6,y+2)],fill=_C('ffe08c'));d.point((x+2 if not flip else x+8,y+1),fill=_C('6a6a88'))
    mussel(9,8,False);mussel(28,6,True)
    def shrimp(x,y):
        d.arc([x,y,x+10,y+9],150,420,fill=_C('8a1c14'),width=4)
        d.arc([x+1,y+1,x+9,y+8],155,415,fill=_C('ff8a5c'),width=2)
        d.point([(x+3,y+2),(x+6,y+1),(x+8,y+4)],fill=_C('fff4e8'))
        d.polygon([(x+1,y+6),(x-1,y+9),(x+3,y+8)],fill=_C('f04830'))
    shrimp(18,4)
    def squid(x,y):                                                                  # ring with the broth showing through
        rows=['..oooo..','.owwwwo.','owwoowwo','owo..owo','owwoowwo','.owwwwo.','..oooo..']
        for j,row in enumerate(rows):
            for i,c in enumerate(row):
                if c!='.':d.point((x+i,y+j),fill=_C({'o':'a86880','w':'fff6f0'}[c]))
    squid(11,13);squid(30,13)
    for x,y in((22,13),(28,11),(17,11),(25,16),(34,11)):                            # cabbage and leek
        d.polygon([(x,y+2),(x+2,y),(x+5,y+1),(x+3,y+3)],fill=_C('8ccc50'));d.line([(x+1,y+2),(x+3,y+1)],fill=_C('eef8c8'))
    d.point([(21,15),(33,17),(11,17),(24,9),(36,15)],fill=_C('7a1008'))
    return _out(im)
def chunjang():
    im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im)
    d.rectangle([3,7,14,15],fill=_C('e8d4a8'));d.rectangle([3,9,14,13],fill=_C('c8382c'))
    d.rectangle([7,10,10,12],fill=_C('ffe890'))
    d.ellipse([3,3,14,9],fill=_C('f4ead0'));d.ellipse([4,4,13,8],fill=_C('2e180c'))
    d.ellipse([6,2,11,6],fill=_C('2e180c'));d.line([(7,4),(9,3)],fill=_C('8a5c3c'))
    d.line([(11,4),(15,0)],fill=_C('b8bcc8'),width=2)
    return _out(im)

def _rice(d,box,seed):
    R=random.Random(seed);x0,y0,x1,y1=box
    d.ellipse(box,fill=_C('fffaf0'));d.chord(box,20,160,fill=_C('ece0cc'))
    cx,cy,rx,ry=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2,(y1-y0)/2
    for i in range(26):
        x,y=int(cx+R.uniform(-.7,.7)*rx),int(cy+R.uniform(-.65,.5)*ry)
        d.line([(x,y),(x+1,y)],fill=_C(R.choice(('ffffff','ffffff','dccbb0'))))
def jjajangbap():   # white rice on one side, black bean sauce lapping against it
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.ellipse([2,14,45,30],fill=_C('ffffff'));d.ellipse([5,16,42,28],fill=_C('e1e8f5'))
    _rice(d,[7,7,27,26],4)
    d.polygon([(22,13),(28,10),(35,12),(41,17),(42,22),(37,26),(28,27),(20,25),(23,21),(20,17)],fill=_C('1e0c04'))
    d.polygon([(25,14),(30,12),(36,14),(39,19),(37,23),(30,24),(25,23),(26,19)],fill=_C('42200e'))
    chunks(d,[(27,15),(33,16),(29,20),(35,21),(24,23),(31,13)],8)
    d.line([(27,13),(31,12)],fill=_C('c08860'));d.point([(37,18),(26,21),(33,24)],fill=_C('fff4e0'))
    cucumber(d,10,7)
    return _out(im)
def jjamppongbap():  # the same spicy soup with a mound of rice in the middle
    im=jjamppong();d=ImageDraw.Draw(im)
    _rice(d,[15,7,32,19],12)
    d.arc([15,7,32,19],20,160,fill=_C('f07a28'),width=2)
    d.arc([15,7,32,19],180,360,fill=_C('c8b49c'))
    for x,y in((17,9),(27,15),(20,16)):
        d.polygon([(x,y+2),(x+2,y),(x+5,y+1),(x+3,y+3)],fill=_C('8ccc50'));d.line([(x+1,y+2),(x+3,y+1)],fill=_C('eef8c8'))
    d.point([(23,9),(29,11),(19,13),(25,14)],fill=_C('e4401c'))
    return im
