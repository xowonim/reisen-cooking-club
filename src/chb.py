exec(open('st.py').read().split("# style A")[0])
POS=((19,6),(27,6),(12,13),(21,12),(30,13),(8,20),(17,19),(26,20),(34,19))   # back to front
def cube(im,x,y,tone,mark):
    solid(im,rr([x,y,x+9,y+8],2),tone,lambda d,m:mark(d,x,y),2)
def milk():
    im=plate()
    for x,y in POS:cube(im,x,y,MILK,lambda d,x,y:(d.rectangle([x+3,y+3,x+6,y+5],outline=MILK[2]),d.point((x+2,y+2),fill=SH)))
    return im
def dark():
    im=plate()
    for x,y in POS:cube(im,x,y,DARK,lambda d,x,y:(d.point([(x+2,y+2),(x+5,y+3),(x+7,y+2),(x+4,y+5)],fill=COCOA[0]),d.point([(x+3,y+4),(x+6,y+5)],fill=DARK[3])))
    leaf(im,29,2)
    return im
def white():
    im=plate()
    for i,(x,y) in enumerate(POS):
        cube(im,x,y,WHITE,lambda d,x,y:(d.point([(x+3,y+3),(x+6,y+5)],fill=RED[1]),d.point((x+5,y+2),fill=NUT[2]),d.point((x+2,y+2),fill=WH)))
    return im
def heartc():
    im=plate()
    for i,(x,y) in enumerate(((17,8),(31,8),(24,11),(10,17),(38,17),(24,19),(17,23),(31,23))):
        t=[MILK,PINK,WHITE,WHITE,PINK,MILK,PINK,WHITE][i]
        solid(im,hm(x,y,.36),t,lambda d,m,x=x,y=y:d.point((x-3,y-2),fill=WH),2)
    return im
def animal():
    im=plate()
    def face(cx,cy,kind):
        t={'bear':MILK,'bunny':WHITE,'cat':DARK,'chick':CHEESE}[kind]
        if kind=='bear':
            for s in(-4,4):solid(im,ell([cx+s-2,cy-6,cx+s+2,cy-2]),t,None,1)
        if kind=='bunny':
            for s in(-3,2):solid(im,rr([cx+s-1,cy-9,cx+s+2,cy-2],1),t,lambda d,m,s=s:d.line([(cx+s,cy-7),(cx+s,cy-5)],fill=PINK[0]),1)
        if kind=='cat':
            for s in(-1,1):solid(im,poly([(cx+s*5,cy-1),(cx+s*5,cy-7),(cx+s*1,cy-4)]),t,None,1)
        def f(d,m):
            eye=WH if kind=='cat' else K
            d.point([(cx-2,cy),(cx-2,cy+1),(cx+2,cy),(cx+2,cy+1)],fill=eye)
            if kind=='chick':d.point([(cx-1,cy+2),(cx,cy+2),(cx+1,cy+2),(cx,cy+3)],fill=C('e8703c'))
            else:d.point((cx,cy+2),fill=PINK[2] if kind!='bear' else K)
            d.point([(cx-4,cy+2),(cx+4,cy+2)],fill=PINK[0])
        solid(im,ell([cx-6,cy-5,cx+6,cy+5]),t,f,2)
    for cx,cy,k in((17,10,'bunny'),(31,10,'bear'),(11,19,'cat'),(24,17,'chick'),(37,19,'bunny'),(17,24,'bear'),(31,24,'cat')):face(cx,cy,k)
    return im
def cracker():
    im=plate()
    for x,y in POS:
        def f(d,m,x=x,y=y):d.point([(x+3,y+2),(x+6,y+2),(x+4,y+3),(x+7,y+4),(x+2,y+4)],fill=CRACK[3])
        solid(im,rr([x,y,x+9,y+8],1),CRACK,f,1)
        solid(im,poly([(x,y+7),(x+9,y+2),(x+9,y+8),(x,y+8)]),MILK,lambda d,m,x=x,y=y:d.point([(x+4,y+7),(x+7,y+6)],fill=WHITE[1]),1)
    return im
def fondue():
    im=blank();POT=[C(x) for x in('ff9c8c','e4685c','b4443e','802c2c')]
    def fork(x0,y0,x1,y1):
        l=blank();d=ImageDraw.Draw(l);d.line([(x0,y0),(x1,y1)],fill=FOIL[1],width=2);im.alpha_composite(outline(l))
        solid(im,ell([x0-2,y0-2,x0+2,y0+2]),NAVY,None,1)
    def cube(x,y,dip):
        solid(im,rr([x,y,x+8,y+8],1),CHEESE,lambda d,m:(d.line([(x+2,y+1),(x+6,y+1)],fill=CHEESE[0]),d.point([(x+5,y+3),(x+6,y+3),(x+3,y+4)],fill=CHEESE[2])),1)
        if dip:solid(im,poly([(x,y+5),(x+2,y+6),(x+4,y+5),(x+6,y+7),(x+8,y+5),(x+8,y+8),(x+5,y+8),(x+5,y+10),(x+3,y+10),(x+3,y+8),(x,y+8)]),MILK,lambda d,m:d.point((x+2,y+7),fill=SH),1)
    # stand and flame
    solid(im,poly([(11,22),(15,22),(13,31),(9,31)]),NAVY,None,1)
    solid(im,poly([(33,22),(37,22),(39,31),(35,31)]),NAVY,None,1)
    solid(im,rr([19,29,29,31],1),FOIL,None,1)
    solid(im,poly([(24,24),(27,27),(26,29),(22,29),(21,27)]),CHEESE,None,1)
    # deep pot seen a little from above, filled with chocolate
    solid(im,poly([(37,15),(47,13),(47,17),(37,19)]),DARK,None,1)
    solid(im,lambda d:(d.rectangle([9,14,39,19],fill=255),d.chord([9,11,39,26],0,180,fill=255)),POT,lambda d,m:(d.point([(x,22) for x in(15,21,27,33)],fill=WH),d.line([(12,18),(12,21)],fill=POT[0])),3)
    solid(im,ell([8,10,40,19]),POT,None,1)
    solid(im,ell([11,12,37,17]),MILK,lambda d,m:d.line([(15,14),(19,13)],fill=SH),1)
    # one cube just lifted out, one going in
    fork(4,1,15,7);cube(12,3,True)
    fork(43,2,32,10);cube(27,7,False)
    solid(im,rr([26,13,36,16],1),MILK,lambda d,m:d.line([(28,14),(30,14)],fill=SH),1)
    d=ImageDraw.Draw(im)
    for x,y in((24,12),(39,9)):d.point([(x,y),(x,y+1)],fill=MILK[1])
    return im
def luxury():
    im=blank()
    solid(im,poly([(7,1),(41,1),(43,7),(5,7)]),NAVY,lambda d,m:(d.line([(10,4),(38,4)],fill=GOLD[1]),d.polygon([(24,1),(28,4),(24,7),(20,4)],fill=GOLD[0])),1)
    solid(im,poly([(4,7),(44,7),(46,29),(2,29)]),NAVY,None,1)
    solid(im,poly([(2,29),(46,29),(45,31),(3,31)]),NAVY,lambda d,m:d.line([(3,29),(45,29)],fill=GOLD[1]),1)
    i=0
    for y in(9,19):
        for x in(6,16,26,36):
            t=[DARK,MILK,WHITE,DARK,WHITE,DARK,MILK,WHITE][i]
            def top(d,m,x=x,y=y,i=i):
                if i%3==0:d.point([(x+3,y+3),(x+4,y+2),(x+4,y+3),(x+5,y+4)],fill=GOLD[0])
                elif i%3==1:d.line([(x+1,y+5),(x+3,y+3),(x+5,y+5),(x+6,y+3)],fill=GOLD[1])
                else:d.line([(x+2,y+2),(x+6,y+6)],fill=GOLD[2])
            solid(im,rr([x,y,x+7,y+8],2),t,top,2);i+=1
    d=ImageDraw.Draw(im)
    for x,y in((2,3),(45,4)):d.line([(x-2,y),(x+2,y)],fill=GOLD[1]);d.line([(x,y-2),(x,y+2)],fill=GOLD[1]);d.point((x,y),fill=WH)
    return im
def reisen():
    im=plate();ASH=[BURNT[1],BURNT[2],BURNT[3],K]
    for i,(x,y) in enumerate(POS):
        j=(i%3)-1
        solid(im,poly([(x+2,y+j%2),(x+7,y),(x+10,y+3+j),(x+8,y+8),(x+2,y+9),(x,y+4)]),BURNT if i%2 else ASH,
              lambda d,m,x=x,y=y:(d.line([(x+4,y+2),(x+5,y+4),(x+4,y+6)],fill=BURNT[3]),d.point((x+2,y+3),fill=BURNT[0])),2)
    d=ImageDraw.Draw(im)
    for x,y in((10,11),(24,4),(40,11)):d.line([(x,y),(x+1,y-1),(x+1,y-2),(x,y-3),(x,y-4)],fill=C('a89cb4'))
    return im
exec("LIST=["+open('ch5.py').read().rsplit("LIST=[",1)[1])
