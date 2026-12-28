exec(open('choco3.py').read().split("LIST=[")[0])
from PIL import Image,ImageDraw,ImageFont
import math
SH=C('f4c8a0')
FOIL=[C(x) for x in('ffffff','dfe4ee','b4bccc','848ca0')]
PAPER=[C(x) for x in('ff8c94','e0505c','b4343c','7c202c')]
NAVY=[C(x) for x in('8474a8','50426e','382c50','241c34')]
KRAFT=[C(x) for x in('f0d8b0','d8b480','b08c58','80623c')]
def poly(p):return lambda d:d.polygon(p,fill=255)
def ell(b):return lambda d:d.ellipse(b,fill=255)
def rr(b,r):return lambda d:d.rounded_rectangle(b,r,fill=255)
def milk():
    im=blank()
    # half unwrapped bar: squares above, torn foil and a paper sleeve below
    solid(im,poly([(10,3),(32,1),(38,20),(16,23)]),MILK,None,1)
    for r in range(2):
        for c in range(3):
            x=12+c*7+r*2;y=4+r*7-c//2
            solid(im,poly([(x,y),(x+5,y-1),(x+7,y+4),(x+2,y+5)]),MILK,None,1)
    solid(im,poly([(13,19),(17,16),(20,19),(24,15),(28,18),(32,14),(35,17),(38,15),(40,22),(16,26)]),FOIL,lambda d,m:d.line([(22,19),(25,21),(30,19)],fill=FOIL[2]),1)
    def label(d,m):
        d.line([(16,23),(40,19)],fill=GOLD[1]);d.line([(18,29),(42,25)],fill=GOLD[1])
        d.polygon([(29,21),(32,23),(29,26),(26,24)],fill=GOLD[0])
    solid(im,poly([(15,22),(40,18),(43,26),(18,31)]),PAPER,label,2)
    ImageDraw.Draw(im).point([(14,6),(15,7)],fill=SH)
    return im
def shard(im,pts,tone,t=3,dots=None):
    solid(im,poly(pts+[(x,y+t) for x,y in pts][::-1]) if False else (lambda d:[d.polygon([(x,y+k) for x,y in pts],fill=255) for k in range(t+1)]),[tone[2],tone[2],tone[3],tone[3]],None,1)
    def top(d,m):
        cx=sum(x for x,y in pts)/len(pts);cy=sum(y for x,y in pts)/len(pts)
        q=[(round(cx+(x-cx)*.55),round(cy+(y-cy)*.55)) for x,y in pts]
        d.line([q[-1]]+q[:2],fill=tone[0]);d.line(q[1:],fill=tone[3])
        if dots:
            for x,y,c in dots:d.point([(x,y),(x+1,y)],fill=c)
    solid(im,poly(pts),tone,top,1)
def dark():
    im=plate()
    shard(im,[(21,4),(35,2),(38,14),(24,17)],DARK,3)
    shard(im,[(8,11),(21,8),(27,19),(11,22)],DARK,3)
    shard(im,[(24,17),(39,15),(41,23),(27,25)],DARK,3)
    solid(im,ell([4,21,14,28]),COCOA,lambda d,m:d.line([(6,24),(12,24)],fill=COCOA[3]),1)
    d=ImageDraw.Draw(im)
    for x,y in((19,27),(23,28),(43,26)):d.rectangle([x,y,x+1,y+1],fill=DARK[1]);d.point((x,y),fill=DARK[0])
    return im
def white():
    im=plate()
    f=C('e0506c');g=C('f590a4')
    shard(im,[(20,3),(34,4),(36,15),(22,17)],WHITE,3,[(24,6,f),(30,10,g),(26,13,f)])
    shard(im,[(6,12),(20,9),(24,21),(9,22)],WHITE,3,[(10,13,g),(16,16,f),(12,19,f)])
    shard(im,[(25,16),(41,13),(42,23),(28,26)],WHITE,3,[(29,19,f),(36,17,g),(34,22,f)])
    solid(im,poly([(14,20),(20,19),(25,22),(23,27),(20,30),(16,27),(13,23)]),RED,lambda d,m:d.point([(17,23),(21,23),(19,26)],fill=GOLD[0]),2)
    ImageDraw.Draw(im).polygon([(15,19),(18,20),(19,17),(20,20),(24,19),(21,22),(17,22)],fill=NUT[2])
    return im
def hm(cx,cy,s):
    def f(d):
        pts=[]
        for i in range(120):
            t=i/120*6.2832
            pts.append((cx+16*math.sin(t)**3*s,cy-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*s))
        d.polygon(pts,fill=255)
    return f
def heartc():
    im=blank()
    solid(im,hm(24,17,1.3),PINK,None,3)
    solid(im,hm(24,15,1.17),[C('fff4f6'),C('ffe0e8'),C('f8c4d0'),C('e89cb0')],None,2)
    solid(im,lambda d:[hm(24,14+k,.95)(d) for k in range(3)],[MILK[2],MILK[2],MILK[3],MILK[3]],None,1)
    def deco(d,m):
        d.line([(14,17),(19,12),(19,19),(26,9),(26,21),(33,12),(33,16)],fill=WHITE[1])
        d.point([(15,10),(16,9),(17,9),(14,11),(14,12)],fill=SH)
        for x,y,c in((22,13,PINK[1]),(30,17,CHEESE[1]),(23,19,PINK[0]),(16,14,CHEESE[0]),(30,9,PINK[0])):d.point([(x,y),(x+1,y)],fill=c)
    solid(im,hm(24,14,.95),MILK,deco,2)
    return im
def cup(im,x,y,w,tone):
    def fl(d,m):
        for a in range(x+2,x+w,3):d.line([(a,y+1),(a,y+9)],fill=tone[2])
    solid(im,poly([(x,y),(x+w,y),(x+w-3,y+8),(x+3,y+8)]),tone,fl,1)
def animal():
    im=blank()
    # bear
    for x in(5,19):
        solid(im,ell([x-1,3,x+7,11]),MILK,lambda d,m,x=x:d.rectangle([x+2,6,x+4,8],fill=PINK[0]),1)
    def bear(d,m):
        for x in(9,17):d.rectangle([x,13,x+1,15],fill=K);d.point((x,13),fill=WH)
        d.ellipse([10,16,18,21],fill=WHITE[1]);d.rectangle([13,16,15,17],fill=K);d.point([(14,18),(13,19),(15,19)],fill=K)
        d.point([(8,9),(9,8),(10,8),(7,11)],fill=SH)
    solid(im,ell([3,6,25,26]),MILK,bear,2)
    # white rabbit
    for x in(29,37):
        solid(im,rr([x,1,x+6,15],3),WHITE,lambda d,m,x=x:d.line([(x+3,4),(x+3,10)],fill=PINK[0],width=2),1)
    def bun(d,m):
        for x in(31,39):d.rectangle([x,17,x+1,19],fill=K);d.point((x,17),fill=WH)
        d.point([(35,20),(36,20)],fill=PINK[2]);d.point([(34,22),(35,21),(36,21),(37,22)],fill=K)
        d.rectangle([28,20,30,21],fill=PINK[0]);d.rectangle([41,20,43,21],fill=PINK[0])
    solid(im,ell([26,11,46,27]),WHITE,bun,2)
    cup(im,3,22,22,PINK);cup(im,25,22,21,[C('cce8f8'),C('a4ccec'),C('7ca4cc'),C('5878a0')])
    return im
def cracker():
    im=plate()
    def cr(cx,cy,sprinkle):
        def scal(d):
            d.ellipse([cx-9,cy-8,cx+9,cy+8],fill=255)
            for i in range(10):
                t=i*.6283;x=cx+9*math.cos(t);y=cy+8*math.sin(t);d.ellipse([x-2,y-2,x+2,y+2],fill=255)
        def holes(d,m):
            for x,y in((-4,-4),(1,-5),(5,-2),(-6,0),(-1,-1)):d.point((cx+x,cy+y),fill=CRACK[3]);d.point((cx+x,cy+y-1),fill=CRACK[0])
        solid(im,scal,CRACK,holes,2)
        # dipped: lower right half in chocolate
        m=Image.new('L',(48,32));scal(ImageDraw.Draw(m));h=Image.new('L',(48,32))
        ImageDraw.Draw(h).polygon([(cx-13,cy+6),(cx-7,cy+2),(cx-3,cy+3),(cx+2,cy-1),(cx+6,cy-1),(cx+13,cy-7),(cx+14,cy+14),(cx-14,cy+14)],fill=255)
        mm=Image.new('L',(48,32),0);mm.paste(m,(0,0),h)
        def dip(d,msk):
            d.point([(cx-3,cy+5),(cx-2,cy+4),(cx-1,cy+4)],fill=SH)
            if sprinkle:
                for x,y,c in((0,3,PINK[0]),(4,2,WHITE[0]),(2,6,CHEESE[1]),(6,4,PINK[1]),(-3,7,WHITE[0])):d.point([(cx+x,cy+y),(cx+x+1,cy+y)],fill=c)
            else:d.line([(cx-4,cy+6),(cx,cy+2),(cx+1,cy+6),(cx+6,cy+1)],fill=WHITE[1])
        solid(im,lambda d:d.bitmap((0,0),mm,fill=255),MILK,dip,2)
    cr(15,12,False);cr(33,11,True);cr(24,20,True)
    return im
def fondue():
    im=blank();POT=[C(x) for x in('ff9c8c','e4685c','b4443e','802c2c')]
    # stand with a little flame
    for a,b in((10,7),(33,38)):solid(im,poly([(a,22),(a+4,22),(b+3,31),(b,31)]),NAVY,None,1)
    solid(im,rr([20,28,28,31],1),FOIL,None,1)
    solid(im,poly([(24,23),(27,26),(26,28),(22,28),(21,26)]),CHEESE,None,1)
    # long handle
    solid(im,poly([(36,15),(46,12),(47,15),(37,20)]),DARK,None,1)
    solid(im,lambda d:d.chord([8,4,39,25],0,180,fill=255),POT,lambda d,m:(d.line([(11,18),(36,18)],fill=POT[0]),d.line([(14,19),(15,21)],fill=WH)),3)
    solid(im,ell([8,10,39,19]),POT,None,1)
    solid(im,ell([11,11,36,18]),MILK,lambda d,m:(d.arc([13,12,30,17],190,280,fill=SH),d.arc([22,11,34,17],20,110,fill=MILK[3])),1)
    fk=blank();d=ImageDraw.Draw(fk);d.line([(5,1),(17,7)],fill=FOIL[1],width=2);im.alpha_composite(outline(fk))
    solid(im,rr([1,0,7,3],1),PAPER,None,1)
    # cheese cube, its lower half just pulled out of the chocolate
    def holes(d,m):
        for x,y in((18,6),(24,7),(20,9)):d.rectangle([x,y,x+1,y],fill=CHEESE[2])
        d.line([(18,5),(24,5)],fill=CHEESE[0])
    solid(im,poly([(16,5),(20,2),(29,3),(29,13),(25,16),(16,14)]),CHEESE,holes,2)
    solid(im,poly([(16,9),(19,11),(21,9),(24,12),(27,9),(29,10),(29,13),(27,14),(27,17),(25,17),(25,15),(21,15),(16,14)]),MILK,lambda d,m:d.point([(18,12),(19,12)],fill=SH),1)
    return im
def luxury():
    im=blank()
    solid(im,poly([(7,1),(41,1),(43,9),(5,9)]),NAVY,lambda d,m:(d.line([(10,4),(38,4)],fill=GOLD[1]),d.polygon([(24,2),(28,4),(24,7),(20,4)],fill=GOLD[0])),1)
    solid(im,poly([(4,9),(44,9),(46,29),(2,29)]),NAVY,None,1)
    solid(im,poly([(2,29),(46,29),(45,31),(3,31)]),NAVY,lambda d,m:d.line([(3,29),(45,29)],fill=GOLD[1]),1)
    def cupg(x,y):
        d=ImageDraw.Draw(im);d.ellipse([x-6,y-1,x+6,y+5],fill=GOLD[2]);d.ellipse([x-4,y,x+4,y+4],fill=NAVY[3])
    for x,y in((12,13),(24,13),(36,13),(12,23),(24,23),(36,23)):cupg(x,y)
    solid(im,ell([7,9,17,17]),COCOA,lambda d,m:d.point([(10,11),(13,10),(12,14),(15,13),(9,13)],fill=CRACK[0]),2)
    solid(im,rr([20,9,28,16],1),DARK,lambda d,m:d.polygon([(23,10),(26,11),(27,13),(24,13)],fill=GOLD[1]),2)
    solid(im,hm(36,13,.34),RED,lambda d,m:d.point([(33,11),(34,10)],fill=WH),2)
    solid(im,ell([7,19,17,27]),WHITE,lambda d,m:[d.line([(x,21),(x+3,24)],fill=MILK[2]) for x in(8,11,13)],2)
    solid(im,ell([19,19,29,27]),MILK,lambda d,m:d.arc([21,20,27,25],180,110,fill=WHITE[1]),2)
    solid(im,rr([32,19,40,26],2),DARK,lambda d,m:d.ellipse([34,20,38,23],fill=KRAFT[1]),2)
    d=ImageDraw.Draw(im)
    for x,y in((3,4),(45,5)):d.line([(x-2,y),(x+2,y)],fill=GOLD[1]);d.line([(x,y-2),(x,y+2)],fill=GOLD[1]);d.point((x,y),fill=WH)
    return im
def reisen():
    im=plate()
    # meant to be a heart: slumped, cracked and scorched
    solid(im,lambda d:(d.ellipse([6,19,40,28],fill=255),d.ellipse([33,22,44,28],fill=255)),BURNT,None,2)
    solid(im,poly([(9,12),(13,7),(19,7),(23,11),(28,6),(35,7),(39,13),(35,19),(30,22),(31,25),(20,25),(13,19)]),BURNT,
          lambda d,m:(d.line([(24,11),(22,15),(25,17),(23,22),(25,24)],fill=BURNT[3]),d.ellipse([13,11,16,14],fill=BURNT[3]),d.ellipse([29,15,34,18],fill=BURNT[3]),d.point([(13,9),(14,8),(30,8),(31,8),(19,19),(20,19)],fill=BURNT[0])),3)
    solid(im,ell([30,18,36,23]),[BURNT[1],BURNT[2],BURNT[3],K],None,1)
    d=ImageDraw.Draw(im)
    for x,y in((7,9),(24,5),(42,11)):d.line([(x,y),(x+1,y-1),(x+1,y-2),(x,y-3),(x,y-4),(x+1,y-5)],fill=C('a89cb4'))
    return im
LIST=[('milk','밀크',milk),('dark','다크',dark),('white','화이트',white),('heart','하트',heartc),('animal','동물 모양',animal),('cracker','크래커',cracker),('fondue','치즈 퐁듀',fondue),('luxury','고급 명품',luxury),('reisen','레이센표',reisen)]
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',28,index=1)
S=Image.new('RGB',(3*380,3*310),(255,240,244));d=ImageDraw.Draw(S)
for i,(k,n,fn) in enumerate(LIST):
    im=fn();im.save(f'choco_{k}.png');x,y=(i%3)*380,(i//3)*310
    b=im.resize((336,224),0);S.paste(b,(x+22,y+25),b);d.text((x+190,y+278),n,font=f,fill=K[:3],anchor='mm')
S.save('choco.png')
