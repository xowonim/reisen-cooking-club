from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
# (light, base, dark, deep)
MILK=[C(x) for x in('d99c70','b06e48','8a4e34','6a3826')]
DARK=[C(x) for x in('9a6450','6e3c2e','522a22','3a1c18')]
WHITE=[C(x) for x in('fffaec','fbe8c0','e8ca94','c8a068')]
PINK=[C(x) for x in('ffc4d0','f590a4','d8647c','a84460')]
CHEESE=[C(x) for x in('fff0a0','ffd458','eca830','b87820')]
CRACK=[C(x) for x in('fcdc98','eebc6c','cc9044','9c6830')]
GOLD=[C(x) for x in('fff0b0','f2c66a','c89440','8c6028')]
BURNT=[C(x) for x in('8a6456','5c3e36','3e2824','241614')]
WH=(255,255,255,255)
def blank():return Image.new('RGBA',(48,32))
def outline(im,col=K):
    p=im.load();o=im.copy();q=o.load()
    for y in range(32):
        for x in range(48):
            if not p[x,y][3] and any(0<=x+a<48 and 0<=y+b<32 and p[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=col
    return o
def solid(base,shape,tone,extra=None,w=2):
    """one piece: lit from the top left, shaded bottom right, with its own outline"""
    m=Image.new('L',(48,32));shape(ImageDraw.Draw(m));mp=m.load()
    im=blank();p=im.load()
    ins=lambda x,y:0<=x<48 and 0<=y<32 and mp[x,y]
    for y in range(32):
        for x in range(48):
            if not mp[x,y]:continue
            c=tone[1]
            if not ins(x+1,y+1) or not ins(x,y+w) or not ins(x+w,y):c=tone[2]
            elif not ins(x-1,y-1) or not ins(x,y-1) or not ins(x-1,y):c=tone[0]
            p[x,y]=c
    if extra:extra(ImageDraw.Draw(im),mp)
    base.alpha_composite(outline(im))
def plate():
    im=blank();d=ImageDraw.Draw(im)
    d.ellipse([2,17,45,30],fill=WH);d.ellipse([7,20,40,28],fill=C('e0e6f4'));d.ellipse([7,19,40,26],fill=C('f8f9ff'))
    return outline(im)
def block(base,x,y,w,h,t,tone,squares=1):
    """a chunk of bar seen from above and in front: moulded squares on top, thickness below"""
    im=blank();d=ImageDraw.Draw(im)
    d.polygon([(x,y+h),(x+w,y+h-3),(x+w,y+h-3+t),(x,y+h+t)],fill=tone[2])
    d.polygon([(x+w,y+h-3),(x+w+4,y+h-6),(x+w+4,y+h-6+t),(x+w,y+h-3+t)],fill=tone[3])
    top=[(x,y+h),(x+4,y),(x+w+4,y-3),(x+w,y+h-3)]
    d.polygon(top,fill=tone[1]);d.line([top[0],top[1],top[2]],fill=tone[0])
    for i in range(squares):
        a=x+2+i*w//squares;s=w//squares-3;b=y-int(i*3/max(1,squares))
        q=[(a+1,b+h-3),(a+3,b+1),(a+s+2,b),(a+s,b+h-4)]
        d.polygon(q,fill=tone[1]);d.line([q[0],q[1],q[2]],fill=tone[0]);d.line([q[2],q[3],q[0]],fill=tone[3])
    base.alpha_composite(outline(im))
def curls(d,pts,tone):
    for x,y in pts:d.point([(x,y),(x+1,y)],fill=tone[0]);d.point((x+1,y+1),fill=tone[2])
def square(im,x,y,tone,t=3):
    """one moulded square lying on the plate, 14 wide"""
    solid(im,lambda d:d.polygon([(x,y+4),(x+7,y+8),(x+14,y+4),(x+14,y+4+t),(x+7,y+8+t),(x,y+4+t)],fill=255),[tone[2],tone[2],tone[3],tone[3]],lambda d,m:d.line([(x+7,y+9),(x+7,y+7+t)],fill=tone[3]),1)
    q=[(x,y+4),(x+7,y),(x+14,y+4),(x+7,y+8)]
    solid(im,lambda d:d.polygon(q,fill=255),[tone[0],tone[1],tone[1],tone[3]],lambda d,m:(d.line([(x+4,y+4),(x+7,y+2),(x+10,y+4)],fill=tone[3]),d.line([(x+4,y+4),(x+7,y+6),(x+10,y+4)],fill=tone[0])),1)
def dark():
    im=plate()
    square(im,9,13,DARK,4);square(im,26,13,DARK,4);square(im,17,9,DARK,4);square(im,17,3,DARK,4);square(im,11,18,DARK,3);square(im,27,17,DARK,3)
    d=ImageDraw.Draw(im)
    for x,y in((8,26),(40,23),(42,25),(24,28),(37,27),(22,27)):d.rectangle([x,y,x+1,y],fill=DARK[2]);d.point((x,y-1),fill=DARK[0])
    return im
def reisen():
    im=plate()
    solid(im,lambda d:(d.ellipse([7,19,41,28],fill=255),d.ellipse([5,23,15,28],fill=255)),BURNT,None,2)
    block(im,16,8,20,11,4,BURNT,2)
    solid(im,lambda d:(d.ellipse([28,5,39,15],fill=255),d.ellipse([33,11,42,18],fill=255)),[BURNT[1],BURNT[2],BURNT[3],K],None,2)
    solid(im,lambda d:d.ellipse([9,16,20,25],fill=255),[BURNT[1],BURNT[2],BURNT[3],K],None,2)
    d=ImageDraw.Draw(im)
    d.line([(24,7),(23,12),(26,15),(24,20),(27,25)],fill=BURNT[3]);d.point([(12,18),(13,18),(31,8),(32,7),(22,23),(33,23)],fill=BURNT[0])
    for x,y in((10,13),(43,8),(22,5)):d.line([(x,y),(x+1,y-1),(x+1,y-2),(x,y-3),(x,y-4),(x+1,y-5)],fill=C('a89cb4'))
    return im

NUT=[C(x) for x in('d8ec9c','acc868','80a048','56702c')]
RED=[C(x) for x in('ff98a0','ee5c70','c03c54','882438')]
COCOA=[C(x) for x in('a87058','80503c','5c342a','3c201c')]
def slab(im,top,t,tone,extra=None):
    # a thick piece: top is (left, back, right, front) corners
    l,b,r,f=top
    solid(im,lambda d:d.polygon([l,b,r,(r[0],r[1]+t),(f[0],f[1]+t),(l[0],l[1]+t)],fill=255),[tone[2],tone[2],tone[3],tone[3]],lambda d,m:d.line([f,(f[0],f[1]+t)],fill=tone[3]),1)
    solid(im,lambda d:d.polygon([l,b,r,f],fill=255),[tone[0],tone[1],tone[1],tone[3]],extra,1)
def milk():
    im=plate()
    l,b,r,f=(5,15),(25,5),(42,13),(22,23)
    def P(u,v):return (round(l[0]+(b[0]-l[0])*u+(f[0]-l[0])*v),round(l[1]+(b[1]-l[1])*u+(f[1]-l[1])*v))
    def sq(d,m):
        for i in range(3):
            for j in range(2):
                q=[P(i/3+.06,j/2+.09),P((i+1)/3-.05,j/2+.09),P((i+1)/3-.05,(j+1)/2-.09),P(i/3+.06,(j+1)/2-.09)]
                d.polygon(q,fill=MILK[1]);d.line([q[0],q[1]],fill=MILK[0]);d.line([q[3],q[0]],fill=MILK[0]);d.line([q[1],q[2],q[3]],fill=MILK[3])
    slab(im,(l,b,r,f),3,MILK,sq)
    def one(d,m,x,y):d.line([(x-3,y),(x,y-2),(x+3,y)],fill=MILK[0]);d.line([(x-3,y),(x,y+2),(x+3,y)],fill=MILK[3])
    slab(im,((27,22),(34,18),(41,22),(34,26)),3,MILK,lambda d,m:one(d,m,34,22))
    return im
def white():
    im=plate()
    def bits(pts):
        def ex(d,m):
            for x,y,t in pts:
                d.rectangle([x,y,x+1,y+1],fill=t[1]);d.point((x,y),fill=t[0]);d.point((x+1,y+1),fill=t[2])
        return ex
    slab(im,((18,9),(27,2),(40,10),(29,14)),3,WHITE,bits([(27,6,RED),(33,9,NUT),(24,9,NUT)]))
    slab(im,((5,17),(17,8),(27,16),(16,23)),3,WHITE,bits([(10,15,RED),(17,12,NUT),(19,17,RED),(13,19,NUT)]))
    slab(im,((23,18),(33,12),(44,17),(31,25)),3,WHITE,bits([(29,17,NUT),(36,16,RED),(31,21,RED),(39,18,NUT)]))
    d=ImageDraw.Draw(im)
    for x,y,t in((6,25,RED),(22,27,NUT),(42,25,RED)):d.rectangle([x,y,x+1,y],fill=t[1]);d.point((x,y+1),fill=t[2])
    return im
def heartmask(cx,cy,r,sy=1.0):
    def f(d):
        for y in range(32):
            for x in range(48):
                u=(x-cx)/r*1.1;v=(cy-y)/(r*sy)*1.15+.1
                if (u*u+v*v-1)**3-u*u*v**3<=0:d.point((x,y),fill=255)
    return f
def thickheart(im,cx,cy,r,tone,ex,t=3):
    solid(im,lambda d:[heartmask(cx,cy+k,r,.85)(d) for k in range(t+1)],[tone[2],tone[2],tone[3],tone[3]],None,1)
    solid(im,heartmask(cx,cy,r,.85),tone,ex,2)
def heartc():
    im=plate()
    def big(d,m):
        for k,(a,b) in enumerate(((10,13),(15,17),(19,21))):
            for x in range(8,44):
                y=a+round((x-12)*.28)-k
                if 0<=y<32 and m[x,y] and y>9+k*3:d.point((x,y),fill=WHITE[1])
        d.point([(16,8),(17,7),(18,7),(19,7),(15,9),(15,10)],fill=MILK[0]);d.point([(17,8),(16,9)],fill=WH)
    thickheart(im,22,13,14,MILK,big,4)
    thickheart(im,36,21,7,PINK,lambda d,m:d.point([(33,18),(34,17),(35,17)],fill=WH),3)
    thickheart(im,10,23,5,DARK,lambda d,m:d.point([(8,21),(9,20)],fill=DARK[0]),2)
    return im
def animal():
    im=plate()
    def face(cx,cy,gap,col=K):
        d=ImageDraw.Draw(im)
        for x in(cx-gap,cx+gap-1):d.rectangle([x,cy,x+1,cy+1],fill=col)
        for x in(cx-gap-2,cx+gap+1):d.line([(x,cy+3),(x+1,cy+3)],fill=PINK[1])
        d.point([(cx-1,cy+3),(cx,cy+3),(cx,cy+4),(cx-1,cy+5),(cx+1,cy+5)],fill=col)
    for a in(-3,3):solid(im,lambda d:d.ellipse([11+a-2,0,11+a+2,13],fill=255),WHITE,lambda d,m:d.line([(11+a,3),(11+a,8)],fill=PINK[0]),1)
    solid(im,lambda d:d.ellipse([3,8,19,22],fill=255),WHITE,None,2);face(11,13,4)
    for a in(-1,1):solid(im,lambda d:d.polygon([(37+a*8,14),(37+a*7,4),(37+a*2,10)],fill=255),DARK,lambda d,m:d.point([(37+a*6,7),(37+a*6,8),(37+a*5,8)],fill=PINK[1]),1)
    solid(im,lambda d:d.ellipse([29,8,45,22],fill=255),DARK,None,2);face(37,13,4,WHITE[1])
    for a in(-7,7):solid(im,lambda d:d.ellipse([24+a-3,13,24+a+3,19],fill=255),MILK,lambda d,m:d.rectangle([24+a-1,15,24+a,16],fill=MILK[3]),1)
    solid(im,lambda d:d.ellipse([15,15,33,30],fill=255),MILK,None,2)
    d=ImageDraw.Draw(im);d.ellipse([20,23,28,28],fill=WHITE[1])
    for x in(19,27):d.rectangle([x,20,x+1,21],fill=K);d.point((x,20),fill=WH)
    for x in(17,29):d.line([(x,23),(x+1,23)],fill=PINK[1])
    d.point([(23,24),(24,24),(24,25),(23,26),(25,26)],fill=K)
    return im
def cracker():
    im=plate()
    def biscuit(cx,cy,rx,ry,t=3):
        def scal(d):
            d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255)
        solid(im,lambda d:[d.ellipse([cx-rx,cy-ry+k,cx+rx,cy+ry+k],fill=255) for k in range(t)],[CRACK[2],CRACK[2],CRACK[3],CRACK[3]],None,1)
        solid(im,scal,CRACK,None,1)
    def top(cx,cy,rx,ry,tone,line):
        def ex(d,m):
            for x in range(cx-rx+2,cx+rx-1):
                y=cy+[0,-1,-2,-1,0,1,2,1][(x-cx)%8]
                if m[x,y]:d.point((x,y),fill=line)
            d.point([(cx-rx+3,cy-2),(cx-rx+4,cy-3),(cx-rx+5,cy-3)],fill=WH)
        solid(im,lambda d:d.ellipse([cx-rx,cy-ry,cx+rx,cy+ry],fill=255),tone,ex,2)
    def holes(cx,cy,rx,ry):
        d=ImageDraw.Draw(im)
        for a,b in((-rx+2,0),(rx-2,0),(0,-ry+1),(0,ry-1),(-rx+4,-ry+3),(rx-4,-ry+3),(-rx+4,ry-3),(rx-4,ry-3)):d.point((cx+a,cy+b),fill=CRACK[3])
    biscuit(24,9,13,7);holes(24,9,13,7);top(24,8,8,4,DARK,WHITE[1])
    biscuit(13,20,11,6);holes(13,20,11,6);top(13,19,7,4,MILK,WHITE[1])
    biscuit(34,20,11,6);holes(34,20,11,6);top(34,19,7,4,WHITE,MILK[1])
    return im
def fondue():
    im=blank()
    POT=[C(x) for x in('ffb4a4','ee8a7a','cc6458','a04840')]
    for a in(12,32):solid(im,lambda d:d.polygon([(a,24),(a+4,24),(a+(1 if a<24 else 5),31),(a+(-2 if a<24 else 2),31)],fill=255),DARK,None,1)
    solid(im,lambda d:d.rectangle([21,28,27,31],fill=255),WHITE,None,1)
    d=ImageDraw.Draw(im);d.polygon([(24,24),(26,27),(24,28),(22,27)],fill=GOLD[1]);d.point((24,26),fill=WH)
    for a in(4,39):solid(im,lambda d:d.rounded_rectangle([a,14,a+5,18],2,fill=255),POT,None,1)
    def paint(d,m):
        d.line([(10,19),(38,19)],fill=POT[0])
        for x in(15,24,33):d.point([(x-1,20),(x+1,20),(x-1,21),(x,21),(x+1,21),(x,22)],fill=WH)
    solid(im,lambda d:d.chord([8,3,40,25],0,180,fill=255),POT,paint,3)
    solid(im,lambda d:d.ellipse([8,9,40,18],fill=255),POT,None,1)
    def choc(d,m):
        d.arc([13,11,31,17],190,290,fill=MILK[0]);d.arc([20,11,36,16],30,110,fill=MILK[3])
        for x,y in((15,13),(31,14)):d.point([(x,y),(x+1,y),(x,y+1)],fill=MILK[0])
    solid(im,lambda d:d.ellipse([10,10,38,17],fill=255),MILK,choc,1)
    def stick(x0,y0,cx,cy):
        s=blank();d=ImageDraw.Draw(s);d.line([(x0,y0),(cx,cy)],fill=C('d0d6e4'),width=1);im.alpha_composite(outline(s))
        d=ImageDraw.Draw(im);d.rectangle([x0-1,y0-1,x0+1,y0+1],fill=POT[1])
        def ex(d,m):
            d.rectangle([cx-2,cy-2,cx-1,cy-1],fill=CHEESE[2]);d.point((cx+2,cy-1),fill=CHEESE[2]);d.point((cx+2,cy-3),fill=CHEESE[0])
        solid(im,lambda d:d.rounded_rectangle([cx-4,cy-4,cx+4,cy+3],2,fill=255),CHEESE,ex,1)
        solid(im,lambda d:d.polygon([(cx-4,cy),(cx-2,cy-1),(cx,cy+1),(cx+2,cy),(cx+4,cy-1),(cx+4,cy+4),(cx+2,cy+5),(cx+1,cy+5),(cx+1,cy+7),(cx,cy+7),(cx,cy+5),(cx-4,cy+4)],fill=255),MILK,lambda d,m:d.point((cx-2,cy+1),fill=MILK[0]),1)
    stick(3,2,17,7);stick(44,1,31,6);return im
def luxury():
    im=blank();BOX=[C('8474a8'),C('50426e'),C('382c50'),K]
    solid(im,lambda d:d.polygon([(8,1),(40,1),(42,8),(6,8)],fill=255),BOX,lambda d,m:(d.line([(10,4),(38,4)],fill=GOLD[1]),d.polygon([(24,2),(27,4),(24,6),(21,4)],fill=GOLD[0])),1)
    solid(im,lambda d:d.polygon([(4,9),(44,9),(46,28),(2,28)],fill=255),BOX,None,1)
    solid(im,lambda d:d.polygon([(2,28),(46,28),(45,31),(3,31)],fill=255),BOX,lambda d,m:d.rectangle([21,29,27,31],fill=GOLD[1]),1)
    d=ImageDraw.Draw(im);d.line([(3,28),(45,28)],fill=GOLD[1])
    xs=(12,24,36)
    for y in(14,23):
        for x in xs:d.rounded_rectangle([x-6,y-4,x+5,y+4],1,fill=BOX[2]);d.line([(x-5,y+4),(x+4,y+4)],fill=GOLD[2])
    def dome(x,y,tone,ex):solid(im,lambda d:d.ellipse([x-5,y-4,x+4,y+3],fill=255),tone,ex,2)
    def box_(x,y,tone,ex):solid(im,lambda d:d.rounded_rectangle([x-5,y-4,x+4,y+3],1,fill=255),tone,ex,2)
    dome(12,14,DARK,lambda d,m:d.point([(11,12),(12,11),(13,12),(12,13),(13,11)],fill=GOLD[0]))
    box_(24,14,MILK,lambda d,m:(d.line([(21,15),(25,11)],fill=MILK[3]),d.line([(23,16),(27,12)],fill=MILK[3]),d.point([(21,12),(22,11)],fill=MILK[0])))
    dome(36,14,WHITE,lambda d,m:(d.line([(33,13),(35,15),(37,12),(39,14)],fill=MILK[1])))
    dome(12,23,COCOA,lambda d,m:d.point([(9,21),(11,20),(13,22),(10,23),(14,24),(12,25)],fill=COCOA[0]))
    solid(im,heartmask(23.5,23,5,.85),RED,lambda d,m:d.point([(21,21),(22,20)],fill=WH),2)
    box_(36,23,DARK,lambda d,m:(d.rectangle([34,21,37,24],fill=GOLD[1]),d.point([(34,21),(35,21),(34,22)],fill=GOLD[0]),d.point((37,24),fill=GOLD[2])))
    d=ImageDraw.Draw(im)
    for x,y in((3,4),(45,5)):d.line([(x-2,y),(x+2,y)],fill=GOLD[1]);d.line([(x,y-2),(x,y+2)],fill=GOLD[1]);d.point((x,y),fill=WH)
    return im
LIST=[('milk','밀크',milk),('dark','다크',dark),('white','화이트',white),('heart','하트',heartc),('animal','동물 모양',animal),('cracker','크래커',cracker),('fondue','치즈 퐁듀',fondue),('luxury','고급 명품',luxury),('reisen','레이센표',reisen)]
if __name__=='__main__':
    f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',28,index=1)
    S=Image.new('RGB',(3*380,3*310),(255,240,244));d=ImageDraw.Draw(S)
    for i,(k,n,fn) in enumerate(LIST):
        im=fn();im.save(f'choco_{k}.png');x,y=(i%3)*380,(i//3)*310
        b=im.resize((336,224),0);S.paste(b,(x+22,y+25),b);d.text((x+190,y+278),n,font=f,fill=K[:3],anchor='mm')
    S.save('choco.png')
