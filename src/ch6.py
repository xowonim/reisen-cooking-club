exec(open('ch5.py').read().rsplit("LIST=[",1)[0])
def ball(im,cx,cy,r,tone,extra=None):
    solid(im,ell([cx-r,cy-r,cx+r,cy+r-1]),tone,extra,2)
    ImageDraw.Draw(im).point([(cx-r//2,cy-r//2),(cx-r//2+1,cy-r//2-1)],fill=SH if tone is not WHITE else WH)
def dust(cx,cy,c,c2):
    def f(d,m):
        for x,y in((-3,0),(1,-3),(3,1),(-1,3),(0,0),(4,-2),(-4,2)):
            if m[cx+x,cy+y]:d.point((cx+x,cy+y),fill=c if (x+y)%2 else c2)
    return f
def leaf(im,x,y):
    solid(im,poly([(x,y+3),(x+3,y),(x+7,y),(x+5,y+3),(x+2,y+4)]),NUT,lambda d,m:d.line([(x+2,y+3),(x+5,y+1)],fill=NUT[3]),1)
def milk():
    im=plate()
    def swirl(cx,cy):
        def f(d,m):d.line([(cx-4,cy),(cx-2,cy-2),(cx,cy),(cx+2,cy-2),(cx+4,cy)],fill=WHITE[1])
        return f
    for cx,cy in((24,9),(15,17),(33,17),(24,21)):
        solid(im,ell([cx-9,cy-3,cx+9,cy+6]),[MILK[2],MILK[2],MILK[3],MILK[3]],None,1)
        solid(im,ell([cx-9,cy-6,cx+9,cy+4]),MILK,swirl(cx,cy-1),2)
        ImageDraw.Draw(im).point([(cx-5,cy-3),(cx-4,cy-4),(cx-3,cy-4)],fill=SH)
    return im
def dark():
    im=plate()
    for cx,cy in((24,9),(15,16),(33,16),(19,22),(30,22)):ball(im,cx,cy,7,DARK,dust(cx,cy,COCOA[0],DARK[0]))
    leaf(im,27,1)
    d=ImageDraw.Draw(im)
    for x,y in((8,25),(40,24),(42,22),(11,27)):d.point((x,y),fill=COCOA[1])
    return im
def white():
    im=plate()
    for cx,cy in((24,11),(14,18),(34,18),(24,21)):ball(im,cx,cy,8,WHITE,dust(cx,cy,WHITE[2],WH))
    solid(im,poly([(20,2),(24,1),(28,2),(29,5),(26,9),(24,10),(22,9),(19,5)]),RED,lambda d,m:d.point([(22,4),(26,4),(24,7)],fill=GOLD[0]),2)
    ImageDraw.Draw(im).polygon([(20,1),(23,2),(24,0),(25,2),(28,1),(26,3),(22,3)],fill=NUT[2])
    return im
def heartc():
    im=plate()
    def drizzle(col):
        def f(d,m):
            for x in range(14,36):
                y=13+[0,1,2,1,0,-1,-2,-1][x%8]-(x-24)//6
                if m[x,y]:d.point((x,y),fill=col)
            d.point([(17,7),(18,6),(19,6),(16,9)],fill=SH)
        return f
    solid(im,lambda d:[hm(24,12+k,.82)(d) for k in range(3)],[MILK[2],MILK[2],MILK[3],MILK[3]],None,1)
    solid(im,hm(24,12,.82),MILK,drizzle(PINK[0]),3)
    for cx,tone,top in((11,PINK,WH),(37,WHITE,PINK[1])):
        solid(im,lambda d:[hm(cx,21+k,.44)(d) for k in range(2)],[tone[2],tone[2],tone[3],tone[3]],None,1)
        solid(im,hm(cx,21,.44),tone,lambda d,m,cx=cx,top=top:d.point([(cx-3,19),(cx-2,18)],fill=top),2)
    return im
def animal():
    im=plate()
    def eyes(cx,cy):
        def f(d,m):
            d.point([(cx-3,cy),(cx-3,cy+1),(cx+3,cy),(cx+3,cy+1)],fill=K)
            d.point([(cx,cy+2),(cx-1,cy+3),(cx+1,cy+3)],fill=K)
            d.point([(cx-5,cy+3),(cx-4,cy+3),(cx+4,cy+3),(cx+5,cy+3)],fill=PINK[0])
        return f
    # rabbit behind
    for x in(20,26):
        solid(im,rr([x,0,x+4,11],2),WHITE,lambda d,m,x=x:d.line([(x+2,2),(x+2,8)],fill=PINK[0]),1)
    ball(im,25,12,7,WHITE,eyes(25,11))
    # bear and cat in front
    for x in(8,18):ball(im,x,14,3,MILK)
    ball(im,13,21,8,MILK,lambda d,m:(d.ellipse([10,21,16,25],fill=WHITE[1]),eyes(13,19)(d,m)))
    for x in(29,38):solid(im,poly([(x,19),(x+2,11),(x+7,16)] if x<33 else [(x-2,16),(x+4,11),(x+5,19)]),DARK,None,1)
    ball(im,36,21,8,DARK,lambda d,m:(d.point([(33,19),(33,20),(39,19),(39,20)],fill=WH),d.point([(36,22),(35,23),(37,23)],fill=PINK[0]),d.line([(29,22),(31,22)],fill=DARK[0]),d.line([(41,22),(43,22)],fill=DARK[0])))
    return im
def cracker():
    im=plate()
    def cr(cx,y,choc):
        solid(im,lambda d:[d.ellipse([cx-13,y+k,cx+13,y+7+k],fill=255) for k in range(3)],[CRACK[2],CRACK[2],CRACK[3],CRACK[3]],None,1)
        solid(im,ell([cx-13,y,cx+13,y+7]),CRACK,lambda d,m:d.point([(cx-9,y+3),(cx-5,y+5),(cx+6,y+5),(cx+9,y+3)],fill=CRACK[3]),1)
    cr(24,19,0);cr(24,14,0)
    solid(im,lambda d:(d.ellipse([13,11,35,19],fill=255),[d.rounded_rectangle([x,15,x+3,15+n],1,fill=255) for x,n in((14,6),(23,9),(31,5))]),MILK,None,2)
    cr(24,7,0)
    solid(im,lambda d:(d.ellipse([14,4,34,12],fill=255),[d.rounded_rectangle([x,8,x+3,8+n],1,fill=255) for x,n in((15,5),(26,7),(30,4))]),MILK,lambda d,m:(d.line([(17,9),(20,6),(23,9),(26,6),(29,9),(32,7)],fill=WHITE[1]),d.point([(18,6),(19,6)],fill=SH)),2)
    leaf(im,27,1)
    return im
def fondue():
    im=blank();POT=[C(x) for x in('8a8094','6a6072','504858','3c3444')]
    for x in(0,42):solid(im,rr([x,17,x+5,22],2),POT,None,1)
    solid(im,lambda d:d.chord([3,6,44,31],0,180,fill=255),POT,lambda d,m:d.line([(8,23),(12,27)],fill=POT[0]),3)
    solid(im,ell([3,9,44,27]),POT,None,2)
    solid(im,ell([7,11,40,24]),MILK,lambda d,m:(d.arc([10,13,34,23],180,250,fill=SH),d.arc([14,12,37,22],20,100,fill=MILK[0])),1)
    def cube(x,y,w):
        solid(im,poly([(x,y+3),(x+w//2,y),(x+w,y+3),(x+w,y+9),(x+w//2,y+11),(x,y+9)]),CHEESE,
              lambda d,m:(d.polygon([(x+1,y+3),(x+w//2,y+1),(x+w-1,y+3),(x+w//2,y+5)],fill=CHEESE[0]),d.point([(x+3,y+7),(x+w-3,y+6),(x+w-4,y+8)],fill=CHEESE[2])),1)
        solid(im,ell([x-2,y+8,x+w+2,y+13]),MILK,lambda d,m:d.line([(x+1,y+9),(x+3,y+9)],fill=SH),1)
    cube(12,9,10);cube(26,7,11)
    cube(21,13,9)
    solid(im,poly([(26,7),(31,10),(31,13),(29,13),(29,15),(27,14),(26,11)]),MILK,None,1)
    d=ImageDraw.Draw(im)
    for x,y in((11,6),(9,9),(40,6),(23,3)):d.point([(x,y),(x+1,y),(x,y+1)],fill=MILK[1]);d.point((x,y-1),fill=K)
    return im
def luxury():
    im=blank()
    solid(im,poly([(7,1),(41,1),(43,9),(5,9)]),NAVY,lambda d,m:(d.line([(10,4),(38,4)],fill=GOLD[1]),d.polygon([(24,2),(28,4),(24,7),(20,4)],fill=GOLD[0])),1)
    solid(im,poly([(4,9),(44,9),(46,29),(2,29)]),NAVY,None,1)
    solid(im,poly([(2,29),(46,29),(45,31),(3,31)]),NAVY,lambda d,m:d.line([(3,29),(45,29)],fill=GOLD[1]),1)
    for i,(x,y) in enumerate(((12,14),(24,14),(36,14),(12,23),(24,23),(36,23))):
        d=ImageDraw.Draw(im);d.ellipse([x-6,y-1,x+6,y+5],fill=GOLD[2]);d.ellipse([x-4,y,x+4,y+4],fill=NAVY[3])
        tone=[DARK,MILK,WHITE,WHITE,DARK,MILK][i]
        def top(dd,m,x=x,y=y,i=i):
            if i in(0,4):dd.polygon([(x-1,y-3),(x+2,y-2),(x+1,y),(x-2,y-1)],fill=GOLD[1]);dd.point((x,y-2),fill=GOLD[0])
            elif i in(1,5):dd.line([(x-3,y),(x-1,y-2),(x+1,y),(x+3,y-2)],fill=WHITE[1])
            else:dd.line([(x-3,y-1),(x+3,y+1)],fill=GOLD[2])
        ball(im,x,y,5,tone,top)
    d=ImageDraw.Draw(im)
    for x,y in((3,4),(45,5)):d.line([(x-2,y),(x+2,y)],fill=GOLD[1]);d.line([(x,y-2),(x,y+2)],fill=GOLD[1]);d.point((x,y),fill=WH)
    return im
def reisen():
    im=plate()
    ASH=[BURNT[1],BURNT[2],BURNT[3],K]
    solid(im,ell([6,19,42,28]),BURNT,None,2)
    for cx,cy,r,t in((24,13,8,BURNT),(15,20,7,ASH),(33,20,8,BURNT),(24,22,6,ASH)):
        ball(im,cx,cy,r,t,dust(cx,cy,BURNT[3],BURNT[0]))
    d=ImageDraw.Draw(im)
    d.line([(23,6),(22,10),(25,13),(23,17)],fill=BURNT[3]);d.point([(25,13),(26,13)],fill=C('e4685c'));d.point((34,18),fill=C('ff9c50'))
    for x,y in((9,11),(24,4),(40,10)):d.line([(x,y),(x+1,y-1),(x+1,y-2),(x,y-3),(x,y-4)],fill=C('a89cb4'))
    return im
exec("LIST=["+open('ch5.py').read().rsplit("LIST=[",1)[1])
