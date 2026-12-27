from PIL import Image, ImageDraw
import base64,io,json
K=(74,46,38,255);H=(214,164,60,255);Hd=(178,130,48,255);Hl=(245,214,140,255)
S=(255,250,244,255);B=(255,160,130,255);J=(160,142,120,255);Jd=(128,112,96,255)
W=(255,255,255,255);T=(140,110,170,255);P=(44,42,52,255);Sh=(110,70,55,255)
def new(w,h): im=Image.new('RGBA',(w,h));return im,ImageDraw.Draw(im)
def outline(im,c=K):
    o=im.copy();w,h=im.size;a=im.load();p=o.load()
    for y in range(h):
        for x in range(w):
            if a[x,y][3]==0 and any(0<=x+i<w and 0<=y+j<h and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=c
    return o
def head():
    im,d=new(36,32)
    # back hair
    d.ellipse([4,4,31,27],fill=H)
    d.polygon([(6,14),(1,21),(6,20),(4,26),(10,24),(11,29),(16,25),(14,18)],fill=H)
    d.polygon([(30,13),(34,19),(30,19),(31,23),(26,22)],fill=H)
    # ahoge
    d.polygon([(17,5),(18,2),(24,1),(21,3),(21,5)],fill=H)
    im=outline(im);d=ImageDraw.Draw(im)
    # face
    d.polygon([(13,15),(31,15),(31,21),(28,26),(23,28),(18,27),(14,23)],fill=S)
    d.line([(31,16),(31,21),(28,26),(23,28),(18,27),(14,23)],fill=K)
    # bangs
    for pts in([(11,12),(14,23),(18,17),(19,12)],[(17,11),(22,20),(24,13),(24,11)],[(23,11),(28,20),(29,12)],[(27,10),(33,19),(31,10)]):
        d.polygon(pts,fill=H);d.line(pts[:3],fill=K)
    d.rectangle([11,8,30,13],fill=H)
    # shine & shade
    d.line([(14,9),(18,8),(23,7)],fill=Hl,width=2)
    d.line([(8,15),(9,21)],fill=Hd);d.line([(19,11),(20,16)],fill=Hd)
    # ear
    d.ellipse([10,17,15,23],fill=S,outline=K)
    # face  -.-//
    d.line([(17,22),(21,22)],fill=K);d.line([(26,22),(30,22)],fill=K)
    d.point((23,25),fill=K)
    for x in(26,29):d.line([(x,25),(x+1,24)],fill=(246,152,148,255))
    # bangs are drawn after the first outline: close the line wherever hair or skin is left bare
    a=im.load();bare=[(x,y) for y in range(32) for x in range(36) if not a[x,y][3] and any(0<=x+i<36 and 0<=y+j<32 and a[x+i,y+j][3] and a[x+i,y+j]!=K for i,j in((1,0),(-1,0),(0,1),(0,-1)))]
    for q in bare:a[q]=K
    return im
def leg(d,hip,foot):
    d.line([hip,foot],fill=P,width=4)
    x,y=foot;d.rectangle([x-2,y,x+3,y+2],fill=Sh)
def torso(d,dx=0):
    d.polygon([(13+dx,26),(23+dx,26),(25+dx,37),(11+dx,37)],fill=J)
    d.polygon([(18+dx,26),(23+dx,26),(21+dx,31)],fill=W)
    d.line([(21+dx,27),(21+dx,31)],fill=T,width=2)
    d.line([(12+dx,36),(24+dx,36)],fill=Jd)
def hand(d,x,y): d.ellipse([x-2,y-2,x+2,y+2],fill=S)
def frame(kind,i=0):
    im,d=new(40,48)
    hd=head(); dx=0; hy=0
    body,bd=new(40,48)
    if kind=='run':
        legs=[((21,37),(27,43)),((16,37),(8,42))],[((19,37),(21,44)),((17,37),(13,40))],[((16,37),(9,43)),((21,37),(28,42))],[((17,37),(20,44)),((19,37),(14,40))]
        for a,b in legs[i]:leg(bd,a,b)
        torso(bd);hy=[0,1,0,1][i]
        ax=[(9,33),(14,35),(27,32),(22,35)][i]
        bd.line([(18,29),ax],fill=Jd,width=4);hand(bd,*ax)
        fa,fd=new(*(40, 48));fx=[(29,33),(24,35),(8,32),(14,35)][i];fd.line([(20,29),fx],fill=Jd,width=4);hand(fd,*fx);far=outline(fa)
    elif kind=='jump':
        leg(bd,(21,36),(27,40));leg(bd,(15,36),(9,41));torso(bd)
        bd.line([(16,29),(7,24+i*3)],fill=Jd,width=4);hand(bd,7,24+i*3)
        fa,fd=new(*(40, 48));fd.line([(21,30),(30,27)],fill=Jd,width=4);hand(fd,31,27);far=outline(fa)
    else: # hula
        s=[-3,0,3,0][i];dx=0
        leg(bd,(16+s,37),(13,44));leg(bd,(20+s,37),(23,44))
        bd.polygon([(14,26),(22,26),(25+s,38),(11+s,38)],fill=J)
        bd.polygon([(16,26),(21,26),(19,30)],fill=W);bd.line([(19,27),(19+s//2,32)],fill=T,width=2)
        side=[-1,-1,1,1][i];up=[0,3,0,3][i]
        for k,(x,y) in enumerate(((18+side*12,28+up),(18+side*15,33-up))):
            bd.line([(16 if side<0 else 20,29+k*2),(x,y)],fill=Jd,width=3);hand(bd,x,y)
        hy=[0,1,0,1][i]
    body=outline(body)
    if kind!='hula':im.alpha_composite(far)
    im.alpha_composite(body)
    im.alpha_composite(hd,(0,hy if kind!='hula' else hy))
    return im
def item(fn):
    im,d=new(18,18);fn(d);return outline(im)
R=(232,70,80,255);G=(90,170,90,255);Y=(255,205,60,255);O=(245,140,50,255);C=(250,236,200,255);Br=(170,110,70,255);Gr=(150,156,170,255);Bl=(110,170,230,255);Pk=(255,170,190,255)
I={}
def reg(n):
    def f(fn): I[n]=item(fn);return fn
    return f
@reg('egg')
def _(d): d.ellipse([4,2,13,15],fill=(255,232,200,255));d.line([(6,5),(7,4)],fill=W)
@reg('rice')
def _(d): d.ellipse([3,3,14,12],fill=W);d.polygon([(2,9),(15,9),(12,15),(5,15)],fill=Bl);d.point([(6,6),(9,5),(11,7)],fill=Gr)
@reg('ketchup')
def _(d): d.rectangle([5,5,12,15],fill=R);d.rectangle([7,2,10,5],fill=W);d.rectangle([6,8,11,12],fill=C)
@reg('pan')
def _(d): d.ellipse([1,5,11,15],fill=P);d.ellipse([3,7,9,13],fill=Gr);d.line([(10,8),(16,3)],fill=Br,width=2)
@reg('flour')
def _(d): d.polygon([(4,3),(13,3),(15,15),(2,15)],fill=C);d.rectangle([5,2,12,4],fill=Br);d.ellipse([6,7,11,12],fill=Y)
@reg('berry')
def _(d): d.polygon([(3,6),(14,6),(9,15),(8,15)],fill=R);d.ellipse([3,4,9,10],fill=R);d.ellipse([8,4,14,10],fill=R);d.polygon([(5,3),(9,5),(12,3),(9,2)],fill=G);d.point([(6,8),(10,9),(8,11)],fill=Y)
@reg('milk')
def _(d): d.rectangle([4,6,13,15],fill=W);d.polygon([(4,6),(6,2),(11,2),(13,6)],fill=Bl);d.rectangle([4,9,13,12],fill=Bl)
@reg('whisk')
def _(d): d.ellipse([3,1,13,11],outline=Gr,width=1);d.ellipse([6,1,10,11],outline=Gr);d.rectangle([7,11,9,16],fill=Pk)
@reg('potato')
def _(d): d.ellipse([2,4,15,14],fill=(212,166,100,255));d.point([(6,7),(11,9),(7,11)],fill=Br)
@reg('carrot')
def _(d): d.polygon([(8,6),(13,8),(3,16)],fill=O);d.polygon([(8,6),(13,8),(12,5)],fill=O);d.polygon([(10,6),(10,1),(12,4),(15,2),(14,6)],fill=G)
@reg('curry')
def _(d): d.rectangle([3,4,14,14],fill=Y);d.rectangle([3,4,14,7],fill=R);d.ellipse([6,8,11,12],fill=Br)
@reg('pot')
def _(d): d.rectangle([3,7,14,15],fill=Pk);d.rectangle([2,5,15,7],fill=Gr);d.rectangle([7,3,10,4],fill=P);d.rectangle([1,8,2,10],fill=Gr);d.rectangle([15,8,16,10],fill=Gr)
@reg('sock')
def _(d): d.polygon([(6,2),(12,2),(12,11),(8,15),(3,15),(3,11),(6,9)],fill=(150,200,160,255));d.line([(6,4),(12,4)],fill=R)
@reg('bone')
def _(d): d.line([(3,9),(13,9)],fill=C);[d.line([(x,5),(x,13)],fill=C) for x in(6,9,11)];d.polygon([(12,6),(16,9),(12,12)],fill=C);d.polygon([(1,5),(4,9),(1,13)],fill=C)
@reg('slipper')
def _(d): d.ellipse([2,7,15,14],fill=(120,130,200,255));d.pieslice([8,4,15,13],180,360,fill=Pk)
@reg('soap')
def _(d): d.rounded_rectangle([3,7,14,14],3,fill=(160,225,215,255));d.ellipse([4,2,8,6],fill=(220,245,255,255));d.ellipse([10,3,12,5],fill=(220,245,255,255))
@reg('onion')
def _(d): d.ellipse([3,5,14,15],fill=(214,150,190,255));d.line([(8,5),(6,2)],fill=G);d.line([(9,5),(11,1)],fill=G);d.line([(6,7),(5,12)],fill=Pk)
@reg('ham')
def _(d): d.ellipse([2,4,15,15],fill=(232,110,120,255));d.ellipse([5,7,12,12],fill=Pk);d.ellipse([8,8,10,10],fill=W)
@reg('sugar')
def _(d): d.polygon([(4,4),(13,4),(14,15),(3,15)],fill=W);d.rectangle([4,2,13,4],fill=Pk);d.rectangle([6,8,11,11],fill=Bl)
@reg('butter')
def _(d): d.rectangle([2,8,15,14],fill=Y);d.polygon([(2,8),(5,5),(16,5),(15,8)],fill=(255,232,140,255));d.rectangle([9,8,15,14],fill=(220,225,235,255))
@reg('meat')
def _(d): d.ellipse([2,5,13,15],fill=(190,80,72,255));d.arc([4,7,11,13],150,300,fill=Pk);d.line([(11,6),(15,2)],fill=C,width=2);d.point([(14,1),(16,3)],fill=C)
BK=(48,38,38,255);Wd=(214,160,100,255);LG=(150,200,100,255);DG=(56,118,52,255);DB=(90,56,40,255);CR=(255,240,200,255)
def rg(n,shapes):
    def f(d):
        for s in shapes: getattr(d,s[0])(s[1],**s[2])
    I[n]=item(f)
def box(c,b): return ('rectangle',b,{'fill':c})
def ov(c,b): return ('ellipse',b,{'fill':c})
def pg(c,b): return ('polygon',b,{'fill':c})
def ln(c,b,w=1): return ('line',b,{'fill':c,'width':w})
def _knife():
    c={'h':(246,249,253,255),'s':(196,204,220,255),'e':(146,156,178,255),'g':(172,178,192,255),'b':(46,40,44,255),'l':(92,82,88,255),'r':(228,231,238,255)}
    rows=["llllllllghhhhhhhhhhh....",
          "bbrbbrbbgsssssssssssshh.",
          "bbbbbbbbgssssssssssssssh",
          ".bbbbbb.gsssssssssssee..",
          "........gsssssssssee....",
          "........gssssssee.......",
          "........geeeee.........."]
    im=Image.new('RGBA',(26,11))
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch in c: im.putpixel((x+1,y+2),c[ch])
    return outline(im)
I['knife']=_knife()
rg('cream',[pg(W,[(3,6),(14,6),(9,16),(8,16)]),ov(W,[3,3,14,8]),ov(W,[6,1,11,6]),ln(Pk,[(5,9),(12,9)],2)])
rg('oven',[box(Gr,[1,3,16,15]),box(DB,[3,7,12,13]),box(Y,[5,9,10,11]),box(R,[14,5,15,6]),box(P,[14,9,15,10])])
def _mush(cap,dark,marks):
    im,d=new(18,18)
    d.rectangle([7,10,11,15],fill=(246,230,200,255));d.line([(11,11),(11,15)],fill=(218,196,160,255))
    d.chord([1,3,16,17],180,360,fill=cap);d.line([(2,10),(15,10)],fill=dark);d.line([(4,11),(13,11)],fill=(236,214,176,255))
    marks(d)
    return outline(im)
def _shii(d):
    c=(246,226,190,255)
    for q in((8,4),(8,5),(9,6),(8,7),(9,8),(9,9),(4,7),(5,6),(6,6),(7,7),(10,6),(11,7),(12,6),(13,7)): d.point(q,fill=c)
def _toad(d):
    for x,y in((4,6),(9,4),(12,7),(7,8)):d.rectangle([x,y,x+1,y+1],fill=W)
I['mush']=_mush((124,76,46,255),(92,54,34,255),_shii)
I['toad']=_mush((224,48,60,255),(168,28,48,255),_toad)
rg('tofu',[box(W,[3,7,13,15]),pg((240,236,216,255),[(3,7),(6,4),(16,4),(13,7)]),pg((226,220,200,255),[(13,7),(16,4),(16,12),(13,15)])])
rg('cabbage',[ov(LG,[1,3,16,15]),ov((195,228,140,255),[4,5,13,14]),ln(W,[(8,6),(8,13)]),ln(W,[(8,9),(5,7)]),ln(W,[(8,11),(11,8)])])
rg('leek',[ln(W,[(3,15),(9,9)],4),ln(LG,[(8,10),(12,6)],3),ln(DG,[(11,7),(15,1)],2),ln(DG,[(11,7),(16,5)],2)])
rg('broth',[box((235,190,110,255),[4,6,13,15]),box(Gr,[6,2,11,6]),box(W,[5,9,12,12]),ln(Br,[(7,10),(10,10)])])
rg('soy',[box(BK,[5,6,12,15]),box(BK,[7,3,10,6]),box(R,[7,1,10,3]),box(CR,[6,9,11,12])])
rg('salmon',[pg((250,130,95,255),[(2,11),(6,5),(15,5),(12,11),(7,14)]),ln(CR,[(6,11),(9,6)]),ln(CR,[(9,11),(12,6)])])
rg('tea',[box(W,[3,7,13,15]),ov((150,190,80,255),[3,5,13,9]),ln(Gr,[(14,9),(16,10)]),ln(Gr,[(16,10),(14,13)]),ln(W,[(7,3),(8,1)]),ln(W,[(10,4),(11,2)])])
rg('nori',[box((34,62,48,255),[3,2,14,15]),ln((80,120,90,255),[(5,4),(12,11)]),ln((80,120,90,255),[(5,9),(8,12)])])
rg('sesame',[pg(W,[(2,8),(15,8),(12,15),(5,15)]),ov(Wd,[3,5,14,10]),('point',[(6,7),(9,6),(11,8),(8,8)],{'fill':CR})])
rg('wasabi',[ov(LG,[3,7,14,15]),ov(LG,[5,4,11,11]),ln(CR,[(6,8),(8,6)])])
rg('kettle',[ov(Pk,[3,6,14,16]),('arc',[5,1,12,11],{'start':180,'end':360,'fill':DB,'width':2}),ln(Pk,[(4,11),(1,6)],2),box(Gr,[7,5,10,6])])
rg('salt',[box(W,[5,6,12,15]),box(Gr,[5,3,12,6]),ln(Bl,[(6,10),(11,10)],2),('point',[(7,4),(10,4)],{'fill':P})])
rg('pepper',[box(Br,[5,7,12,15]),ov(Br,[5,2,12,8]),box(Gr,[7,1,10,2]),ln(DB,[(5,8),(12,8)],2)])
rg('oil',[box(Y,[5,6,12,15]),box(Y,[7,3,10,6]),box(DG,[7,1,10,3]),box(LG,[6,9,11,12])])
rg('garlic',[ov(CR,[3,6,14,15]),pg(CR,[(6,8),(9,2),(11,8)]),ln(Wd,[(7,8),(6,13)]),ln(Wd,[(10,8),(11,13)])])
rg('rosemary',[ln(Br,[(3,16),(13,2)])]+[ln(DG,[(a,b),(a+c,b+e)],2) for a,b in((5,13),(8,9),(11,5)) for c,e in((-3,-3),(3,2))])
rg('tongs',[ln(Gr,[(3,2),(8,15)],2),ln(Gr,[(13,2),(9,15)],2),ln(P,[(7,15),(10,15)],2)])
rg('sauce',[pg(DB,[(5,6),(12,6),(13,15),(4,15)]),box(R,[7,2,10,6]),box(Y,[6,9,11,12])])
rg('mayo',[ov(CR,[4,5,13,16]),box(CR,[7,4,10,7]),box(R,[7,1,10,4]),box(R,[6,9,11,12])])
rg('bonito',[pg((224,150,120,255),[(2,13),(4,8),(7,10),(8,4),(11,8),(14,5),(15,13),(9,15)]),ln(CR,[(5,12),(8,8)]),ln(CR,[(10,12),(13,8)])])
def _turner():
    c={'s':(206,212,224,255),'h':(240,244,250,255),'d':(150,158,176,255),'p':(255,150,170,255),'q':(226,110,134,255)}
    c['k']=(74,46,38,255)
    c={'k':(74,46,38,255),'s':(200,207,222,255),'h':(245,248,252,255),'d':(146,154,174,255),'w':(206,142,82,255),'l':(236,184,120,255),'n':(160,100,56,255)}
    rows=["..................",
          "...hhhhhhhhhhhh...",
          "...hssssssssssd...",
          "...hskssksskssd...",
          "....skssksskssd...",
          "....skssksskssd...",
          "....skssksskssd...",
          "....sssssssssd....",
          ".....dsssssdd.....",
          ".......ddd........",
          "........sd........",
          ".......lwwn.......",
          ".......lwwn.......",
          ".......lwkn.......",
          ".......lwwn.......",
          ".......lwwn.......",
          "........wn........",
          ".................."]
    im=Image.new('RGBA',(18,18))
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch in c: im.putpixel((x,y),c[ch])
    return outline(im)
I['spatula']=_turner()
rg('crumbs',[pg(CR,[(2,15),(5,8),(8,5),(12,8),(15,15)]),('point',[(6,11),(9,8),(11,12),(8,13)],{'fill':Br}),box(Wd,[13,3,15,5]),box(Wd,[3,4,4,5])])
rg('noodle',[ln(Y,[(x,2),(x,15)]) for x in(5,7,9,11)]+[box(R,[4,8,12,10])])
rg('tomato',[ov(R,[2,5,15,15]),pg(G,[(5,4),(9,7),(13,4),(9,2)]),ln(Pk,[(5,8),(6,7)])])
rg('basil',[pg(DG,[(8,16),(2,9),(5,3),(9,8)]),pg(G,[(9,13),(10,4),(15,2),(15,9)]),ln(LG,[(8,15),(5,6)]),ln(LG,[(9,12),(13,5)])])
rg('danmuji',[ln(Y,[(3,14),(14,3)],5),ln((255,235,130,255),[(3,12),(12,3)])])
rg('spinach',[ov(DG,[2,2,9,10]),ov(G,[8,3,15,11]),ov(DG,[5,1,12,9]),ln(LG,[(8,15),(5,6)],2),ln(LG,[(9,15),(12,7)],2),box(Pk,[7,13,10,15])])
rg('sesameoil',[box(Br,[5,6,12,15]),box(Br,[7,3,10,6]),box(Y,[7,1,10,3]),box(Y,[6,9,11,12])])
rg('mat',[box(LG,[2,4,15,14])]+[ln(DG,[(x,4),(x,14)]) for x in(4,7,10,13)]+[ln(CR,[(2,7),(15,7)]),ln(CR,[(2,11),(15,11)])])
rg('syrup',[pg((200,120,40,255),[(5,6),(12,6),(13,15),(4,15)]),box(Br,[7,2,10,6]),box(CR,[6,9,11,12])])
rg('powder',[box(R,[4,4,13,15]),box(Gr,[4,2,13,4]),ov(W,[6,7,11,12])])
rg('ricecake',[ln(W,[(2,9),(10,3)],3),ln(W,[(5,13),(13,7)],3),ln(W,[(9,16),(15,11)],3)])
rg('fishcake',[pg((226,170,100,255),[(3,4),(14,7),(5,15)]),ln(Br,[(6,7),(8,9)]),ln(Br,[(6,11),(7,12)])])
rg('gochujang',[box(R,[3,7,14,15]),box((170,30,40,255),[2,4,15,7]),box(CR,[6,9,11,13]),ln(R,[(8,10),(8,12)],2)])
rg('chili',[ln(R,[(4,14),(7,11),(11,8),(12,5)],3),ln(G,[(12,5),(14,2)],2)])
def _ginger():
    import math
    N=24;k=1.22;s=math.sqrt(.5)
    c=(214,142,72,255);hl=(240,184,112,255);ink=(70,38,28,255);edge=(96,54,34,255);w=(255,252,240,255);pk=(255,140,140,255);red=(232,70,80,255)
    im=Image.new('RGBA',(N,N))
    def seg(px,py,a,b,r):
        ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;t=max(0,min(1,((px-ax)*dx+(py-ay)*dy)/(dx*dx+dy*dy)))
        return math.hypot(px-ax-t*dx,py-ay-t*dy)<=r,t
    limbs=(((-1,.6),(-6,.6),1.6),((1,.6),(6,.6),1.6),((-1.3,3),(-3.5,6.8),1.8),((1.3,3),(3.5,6.8),1.8))
    for y in range(N):
        for x in range(N):
            X,Y=(x+.5-N/2)/k,(y+.5-N/2)/k
            u,v=(X+Y)*s,(-X+Y)*s
            body=math.hypot(u,v+4.2)<=4.6 or seg(u,v,(0,0),(0,3),2.8)[0]
            col=c if body else None
            for a,b,r in limbs:
                hit,t=seg(u,v,a,b,r)
                if hit:
                    col=col or c
                    if not body and .62<=t<=.85: col=w
            if abs(u)<=2.6 and abs(v-.7)<=.45+abs(u)*.3: col=w if abs(u)<.7 else red
            if col: im.putpixel((x,y),col)
    im=outline(im,edge)
    def box(col,x,y,wd=2,ht=2):
        for i in range(wd):
            for j in range(ht): im.putpixel((x+i,y+j),col)
    box(ink,14,5);box(ink,18,9)                      # eyes
    for q in((13,9),(13,10),(14,11),(15,11)): im.putpixel(q,ink)   # smile
    box(pk,12,6);box(pk,17,12)                       # cheeks
    box(hl,17,4,2,1);box(hl,19,5,1,2)                # shine
    return im
I['cookie']=_ginger()
rg('blueberry',[ov((72,66,140,255),[2,7,10,15]),ov((72,66,140,255),[8,6,16,14]),ov((86,80,160,255),[5,2,13,10])]+[box((160,170,230,255),[x,y,x+1,y+1]) for x,y in((7,4),(4,9),(10,8))])
def dish(fn):
    im,d=new(48,32)
    if fn not in(tteok,ocha,nabe): d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=(225,232,245,255))
    fn(d);return outline(im)
D={}
def om(d):
    # lemon shaped omelet with ketchup and parsley
    d.polygon([(8,22),(11,16),(16,11),(23,8),(30,9),(36,13),(40,19),(37,23),(30,26),(17,26),(10,24)],fill=(232,166,24,255))
    d.polygon([(10,21),(12,16),(17,12),(23,9),(30,10),(35,14),(38,19),(33,22),(24,23),(15,23)],fill=(255,206,50,255))
    d.line([(14,17),(18,13),(23,11),(28,11)],fill=(255,236,130,255),width=2);d.point([(12,19),(31,12)],fill=(255,246,190,255))
    d.line([(14,20),(18,15),(21,19),(25,13),(28,18),(32,14),(35,19)],fill=(216,36,36,255),width=2)
    d.line([(18,15),(19,16)],fill=(255,120,100,255));d.line([(25,13),(26,14)],fill=(255,120,100,255))
def ck(d): d.rectangle([12,12,35,25],fill=C);d.ellipse([12,7,35,17],fill=W);d.line([(12,19),(35,19)],fill=R,width=2);[d.ellipse([x,6,x+5,12],fill=R) for x in(15,22,29)]
import random
def cr(d):
    rx=random.Random(4)
    # roux pool on the right half
    d.ellipse([18,13,41,26],fill=(150,92,26,255));d.ellipse([19,13,40,24],fill=(184,122,34,255))
    d.arc([21,15,38,23],20,150,fill=(214,158,58,255))
    # rice mound on the left, spilling into the roux
    d.ellipse([6,13,26,26],fill=(250,248,238,255));d.ellipse([9,9,23,20],fill=(250,248,238,255))
    for i in range(34):
        x,y=rx.randint(9,23),rx.randint(11,23);d.line([(x,y),(x+1,y)],fill=(222,218,200,255))
    for x,y in((11,12),(14,11),(9,17),(16,15)):d.point((x,y),fill=(255,255,255,255))
    # potato, carrot, meat chunks
    def chunk(pts,c,hl,sh):
        d.polygon(pts,fill=c);d.line(pts[:2],fill=hl);d.line(pts[2:4],fill=sh)
    chunk([(24,14),(29,13),(30,18),(25,19)],(232,190,96,255),(252,224,150,255),(180,132,52,255))
    chunk([(32,18),(37,17),(37,21),(33,22)],(232,190,96,255),(252,224,150,255),(180,132,52,255))
    chunk([(31,13),(35,14),(34,17),(30,16)],(236,112,34,255),(255,160,80,255),(176,72,20,255))
    chunk([(25,20),(29,20),(29,23),(26,23)],(236,112,34,255),(255,160,80,255),(176,72,20,255))
    chunk([(31,21),(34,23),(31,24),(29,23)],(120,62,34,255),(160,96,56,255),(84,40,24,255))
    chunk([(36,15),(39,18),(37,19),(35,17)],(120,62,34,255),(160,96,56,255),(84,40,24,255))
def bad(d):
    V=(128,86,150,255);d.polygon([(9,24),(12,15),(18,17),(22,7),(28,14),(34,11),(39,24),(24,28)],fill=V)
    d.ellipse([15,3,19,7],fill=V);d.ellipse([34,3,37,6],fill=G);d.line([(16,19),(20,21),(16,23)],fill=W);d.line([(32,19),(28,21),(32,23)],fill=W);d.line([(27,11),(33,1)],fill=C,width=2);d.ellipse([11,21,15,25],fill=G)
def nabe(d):
    d.chord([4,2,43,30],0,180,fill=(70,62,66,255));d.ellipse([4,9,43,21],fill=(70,62,66,255));d.ellipse([7,10,40,19],fill=(222,150,80,255))
    for x in(10,15):d.ellipse([x,8,x+9,15],fill=LG)
    for x,y in((23,8),(29,11),(19,13)):d.ellipse([x,y,x+8,y+5],fill=DB);d.line([(x+2,y+1),(x+6,y+4)],fill=CR);d.line([(x+6,y+1),(x+2,y+4)],fill=CR)
    d.rectangle([33,9,38,13],fill=W);d.line([(14,17),(20,13)],fill=DG,width=2);d.rectangle([26,16,31,18],fill=(225,110,100,255))
def ocha(d):
    d.chord([9,6,38,31],0,180,fill=(100,130,190,255));d.ellipse([9,12,38,23],fill=(150,190,90,255));d.chord([14,8,33,28],180,360,fill=W)
    d.rectangle([19,8,28,13],fill=(250,130,95,255));d.line([(21,10),(26,10)],fill=CR)
    for x,y in((16,13),(29,12),(31,16),(15,16)):d.line([(x,y),(x+2,y+2)],fill=(34,62,48,255),width=2)
    d.ellipse([23,6,26,8],fill=LG)
def steak(d):
    # seared medium-rare: three slices fanned from the thick end, butter, rosemary, garlic
    crust=(112,58,32,255);sear=(70,34,20,255);fat=(226,176,128,255)
    d.ellipse([7,9,27,25],fill=crust);d.ellipse([9,9,26,21],fill=(146,80,44,255))
    for x in(10,15,20):d.line([(x,12),(x+6,20)],fill=sear,width=2)
    d.arc([7,9,27,25],40,140,fill=fat)
    for x in(25,30,35):
        d.polygon([(x,11),(x+4,12),(x+6,24),(x+2,25)],fill=crust)
        d.polygon([(x+1,13),(x+3,14),(x+5,22),(x+2,23)],fill=(222,88,96,255))
        d.line([(x+2,15),(x+3,20)],fill=(246,140,140,255))
    d.polygon([(13,11),(19,9),(22,12),(16,14)],fill=(255,222,90,255));d.line([(14,11),(19,10)],fill=(255,246,180,255))
    d.line([(6,23),(14,27)],fill=(56,110,52,255))
    for x in(7,9,11,13):d.line([(x,23+(x-6)//2),(x+1,21+(x-6)//2)],fill=(92,150,72,255));d.line([(x,23+(x-6)//2),(x-1,25+(x-6)//2)],fill=(92,150,72,255))
    d.ellipse([39,20,43,24],fill=(255,240,208,255));d.point((41,19),fill=(214,180,130,255))
def okono(d):
    d.ellipse([2,17,45,30],fill=W);d.ellipse([7,11,40,28],fill=(214,150,66,255));d.ellipse([9,11,38,24],fill=DB)
    for y in(13,17,21):d.line([(12,y),(18,y+3),(24,y),(30,y+3),(36,y)],fill=CR)
    for x,y in((15,14),(27,12),(22,20),(32,18)):d.line([(x,y),(x+3,y-1)],fill=(240,185,150,255),width=2)
    for x,y in((19,13),(25,17),(31,22),(14,20),(34,14)):d.point((x,y),fill=LG)
def plate(d):
    pass
def hamburg(d):
    # thick oval patty with glossy demi-glace
    d.ellipse([9,13,31,26],fill=(92,46,26,255));d.ellipse([9,9,31,22],fill=(140,74,38,255))
    d.ellipse([11,10,28,19],fill=(160,90,46,255))
    for x in(13,19,25):d.line([(x,11),(x+4,18)],fill=(84,40,22,255),width=2)
    d.ellipse([13,9,28,16],fill=(104,36,24,255));d.polygon([(14,13),(17,19),(19,15),(23,18),(27,14)],fill=(104,36,24,255))
    d.line([(16,11),(21,10)],fill=(196,96,64,255));d.point([(24,11),(25,12),(17,15)],fill=(236,150,110,255))
def pasta(d):
    dk=(186,52,30,255);base=(226,84,40,255);mid=(245,132,56,255);lt=(255,180,92,255)
    # sauce pool and a twirled nest of sauced noodles
    d.ellipse([9,18,39,27],fill=dk)
    d.ellipse([11,12,37,25],fill=base);d.ellipse([15,7,33,20],fill=base)
    for box,a0,a1,c in (([12,14,36,25],10,170,mid),([14,15,31,23],0,150,lt),([13,11,35,21],150,330,mid),([15,9,32,18],20,200,lt),
                        ([17,8,30,15],170,380,mid),([20,9,28,14],30,260,lt),([22,15,37,24],280,450,mid),([11,16,24,24],90,250,lt),([19,13,34,22],200,320,lt)):
        d.arc(box,a0,a1,fill=c)
    # loose strands on the plate
    d.line([(12,22),(8,23),(7,25),(10,26)],fill=mid);d.line([(35,23),(40,22),(41,24),(38,26),(34,26)],fill=mid)
    for x,y in((16,19),(27,21),(31,14),(22,23)):d.rectangle([x,y,x+2,y+1],fill=dk)
    for x,y in((13,17),(31,18)):
        d.ellipse([x,y,x+4,y+3],fill=(216,36,40,255));d.point((x+1,y+1),fill=(255,170,150,255))
    d.polygon([(23,10),(19,8),(18,5),(22,5),(24,8)],fill=(56,128,54,255));d.polygon([(24,9),(26,5),(30,4),(30,7),(27,10)],fill=(92,168,74,255))
    d.line([(20,6),(23,9)],fill=(150,200,100,255));d.line([(28,6),(25,9)],fill=(56,128,54,255))
    for x,y in((21,13),(26,12),(29,17),(18,16),(24,18),(33,21),(20,21)):d.point((x,y),fill=(255,248,224,255))
def gimbap(d):
    pass
    for x,y in((8,16),(18,18),(28,16),(13,9),(23,9)):
        d.ellipse([x,y,x+11,y+9],fill=(34,62,48,255));d.ellipse([x+2,y+1,x+9,y+7],fill=W)
        for i,c in enumerate((Y,O,(232,110,120,255),LG)):d.rectangle([x+4+(i%2)*2,y+2+(i//2)*2,x+5+(i%2)*2,y+3+(i//2)*2],fill=c)
def pancake(d):
    pass
    for y in(19,14,9):d.ellipse([11,y,36,y+8],fill=(196,120,50,255));d.ellipse([11,y,36,y+5],fill=(244,190,90,255))
    d.ellipse([15,9,32,14],fill=(190,100,30,255));d.line([(30,13),(31,19)],fill=(190,100,30,255),width=2);d.rectangle([20,7,26,11],fill=Y)
def tteok(d):
    G1=(100,170,130,255);G2=(72,134,100,255);G3=(176,224,196,255)
    # deep speckled snack-bar plate, sauce stays well inside the rim
    d.ellipse([2,14,45,30],fill=G2);d.ellipse([2,9,45,27],fill=G1);d.ellipse([6,11,41,25],fill=G2);d.ellipse([7,13,40,25],fill=(204,46,34,255))
    for x,y in((4,17),(5,21),(12,11),(30,10),(42,16),(39,23),(10,25),(22,26),(35,26)):d.point((x,y),fill=G3)
    for x0,y0,x1,y1 in((11,18,17,15),(20,16,27,15),(30,15,35,18),(14,22,21,21),(25,19,31,22),(18,19,23,18),(32,22,36,20)):
        d.line([(x0,y0+2),(x1,y1+2)],fill=(140,26,24,255),width=2)
        d.line([(x0,y0),(x1,y1)],fill=(246,112,70,255),width=3);d.line([(x0+1,y0-1),(x1-1,y1-1)],fill=(255,184,140,255));d.point([(x0,y0),(x1,y1)],fill=(255,200,160,255))
    for tri in([(23,20),(28,17),(29,23)],[(9,19),(14,20),(11,23)]):d.polygon(tri,fill=(226,160,92,255));d.line(tri[:2],fill=(255,200,130,255))
    for x,y in((19,14),(29,13),(34,21),(17,23),(24,23),(14,16),(37,17)):d.rectangle([x,y,x+1,y],fill=(140,204,90,255))
def friedrice(d):
    d.chord([9,9,39,35],180,360,fill=Y);d.ellipse([9,18,39,26],fill=Y)
    for x,y,c in((15,19,O),(20,14,LG),(26,17,(232,110,120,255)),(31,20,O),(23,21,LG),(29,12,(232,110,120,255)),(18,23,(232,110,120,255)),(34,22,LG),(25,11,O)):d.rectangle([x,y,x+2,y+1],fill=c)
def carbo(d):
    dk=(214,170,96,255);base=(246,214,130,255);mid=(255,233,160,255);lt=(255,246,204,255)
    d.ellipse([9,18,39,27],fill=(255,240,192,255))
    d.ellipse([11,12,37,25],fill=base);d.ellipse([15,7,33,20],fill=base)
    for box,a0,a1,c in (([12,14,36,25],10,170,dk),([14,15,31,23],0,150,lt),([13,11,35,21],150,330,mid),([15,9,32,18],20,200,dk),
                        ([17,8,30,15],170,380,lt),([20,9,28,14],30,260,dk),([22,15,37,24],280,450,lt),([11,16,24,24],90,250,mid),([19,13,34,22],200,320,dk)):
        d.arc(box,a0,a1,fill=c)
    for x,y in((15,17),(27,13),(30,20),(20,21),(22,10)):
        d.rectangle([x,y,x+3,y+1],fill=(196,74,62,255));d.line([(x,y+1),(x+3,y+1)],fill=(236,150,130,255))
    for x,y in((18,12),(25,18),(33,16),(13,21),(28,9),(23,23),(19,18),(31,23)):d.point((x,y),fill=(60,46,40,255))
exec(open('dishes2.py').read())
for n,f in(('gnocchi',gnocchi),('carbo',carbo),('friedrice',friedrice),('hamburg',hamburg),('pasta',pasta),('gimbap',gimbap),('pancake',pancake),('tteok',tteok),('nabe',nabe),('ocha',ocha),('steak',steak),('okono',okono),('om',om),('cake',ck),('currydish',cr),('bad',bad)):D[n]=dish(f)
def plate(d):
    d.ellipse([2,16,45,30],fill=W);d.ellipse([7,18,40,27],fill=(215,228,248,255))
def bowl(d):
    d.chord([9,7,38,30],0,180,fill=(128,96,82,255));d.ellipse([9,13,38,23],fill=(150,114,96,255))
def mk(n,base,fn):
    im,d=new(48,32);d._image=im
    if base: base(d)
    fn(d); D[n]=outline(im)
BK=(48,38,38,255);LF=(92,168,74,255);LD=(56,118,52,255)
def f0(d):
    d.polygon([(9,18),(14,13),(24,14),(27,20),(22,24),(11,23)],fill=BK);d.line([(13,17),(21,22)],fill=(96,70,58,255));d.line([(18,15),(25,20)],fill=(96,70,58,255))
    d.ellipse([26,13,33,19],fill=(196,128,56,255));d.polygon([(25,22),(30,16),(39,17),(42,15),(39,22),(31,25)],fill=LF);d.line([(27,22),(40,17)],fill=LD)
def f1(d):
    d.chord([9,9,39,35],180,360,fill=Y);d.ellipse([9,18,39,26],fill=Y)
    for x,y in((13,19),(19,13),(27,16),(33,20),(23,21),(30,11),(16,23),(28,23)):d.ellipse([x,y,x+3,y+3],fill=(72,66,140,255));d.point((x+1,y+1),fill=(150,160,220,255))
    for x,y in((17,18),(24,12),(31,17),(21,24),(35,23)):d.rectangle([x,y,x+1,y+1],fill=O)
    for x,y in((14,22),(22,16),(29,20),(26,10)):d.rectangle([x,y,x+1,y+1],fill=LF)
def f2(d):
    d.ellipse([10,11,38,26],fill=(248,214,110,255))
    for i,y in enumerate((13,16,19,22)):d.arc([12+i,y-3,36-i,y+4],0,180,fill=(255,238,170,255));d.arc([15,y-2,33,y+2],180,360,fill=(214,166,70,255))
    for x,y in((15,15),(25,12),(30,20),(20,21)):d.ellipse([x,y,x+3,y+2],fill=C)
    for x,y in((13,20),(21,13),(33,15),(26,23)):d.rectangle([x,y,x+2,y+1],fill=R)
    for x,y in((18,18),(24,17),(29,15),(23,24),(34,20)):d.point((x,y),fill=LD)
def f3(d):
    d.ellipse([12,15,35,21],fill=(170,70,40,255));d.chord([15,11,32,27],180,360,fill=W)
    for x,y in((17,17),(20,14),(28,15),(30,18),(23,18)):d.rectangle([x,y,x+1,y],fill=BK)
    d.ellipse([19,8,29,14],fill=(255,140,110,255));d.line([(21,10),(26,10)],fill=(255,190,160,255));d.point([(23,8),(24,7),(25,8)],fill=LF)
def f4(d):
    d.ellipse([10,14,37,21],fill=(214,130,70,255))
    for x,y in((12,10),(16,7),(20,10)):d.ellipse([x,y,x+7,y+6],fill=LF)
    d.rectangle([13,15,18,19],fill=W);d.rectangle([20,17,24,20],fill=(235,110,110,255))
    for x,y in((25,8),(30,12),(23,13)):d.ellipse([x,y,x+8,y+7],fill=(200,50,50,255));d.point([(x+2,y+2),(x+5,y+1),(x+4,y+4)],fill=W)
    d.rectangle([15,17,16,18],fill=Y)
def f5(d):
    cs=[(60,48,44,255),(108,92,84,255),(84,66,58,255),(140,122,112,255),(44,34,34,255)]
    for i,x in enumerate(range(12,36,4)):
        for j,y in enumerate(range(9,25,4)):d.rectangle([x,y,x+3,y+3],fill=cs[(i*3+j*2+i*j)%5])
    d.line([(21,11),(22,10),(25,10),(26,11),(26,13),(24,15),(24,17)],fill=W,width=1);d.rectangle([23,19,24,20],fill=W)
def f6(d):
    d.ellipse([7,15,27,27],fill=(150,96,40,255));d.chord([23,10,41,32],180,360,fill=W);d.point([(28,16),(32,14),(35,18),(30,19)],fill=Gr)
    for x,y in((9,17),(16,21)):d.ellipse([x,y,x+6,y+3],fill=(84,48,110,255))
    for x,y in((18,16),(11,22)):d.ellipse([x,y,x+3,y+3],fill=(190,40,60,255))
    for x,y in((14,16),(21,20),(17,24),(23,17)):d.rectangle([x,y,x+1,y+1],fill=LF)
def f7(d):
    d.polygon([(12,18),(15,11),(18,9),(20,4),(25,2),(29,6),(31,10),(35,13),(36,18)],fill=W)
    d.polygon([(18,9),(20,4),(25,2),(29,6),(31,10),(27,12),(24,9),(21,12)],fill=(96,56,36,255));d.ellipse([21,3,28,8],fill=BK)
    d.line([(21,12),(20,15)],fill=(150,100,60,255));d.line([(29,11),(30,15)],fill=(150,100,60,255))
    d.chord([11,7,36,30],0,180,fill=W);d.line([(12,20),(16,22),(20,20),(24,22),(28,20),(32,22),(35,20)],fill=(60,100,200,255),width=2)
    d.rectangle([21,23,26,28],fill=R);d.line([(23,22),(23,28)],fill=W);d.line([(21,25),(26,25)],fill=W)
for i,(base,fn) in enumerate(((plate,f0),(plate,f1),(plate,f2),(bowl,f3),(None,lambda d:_hotpot(d,True)),(plate,f5),(plate,f6),(None,f7))):mk(f'fail{i}',base,fn)
exec(open('dishes3.py').read());exec(open('cookies.py').read());exec(open('fails4.py').read());exec(open('pancakes.py').read());exec(open('hotpot.py').read());exec(open('icing.py').read());exec(open('barley.py').read());D['barley']=barley();exec(open('holly.py').read());D['holly']=holly();exec(open('eomuk.py').read());D['eomuk']=eomuk(D['tteok']);exec(open('pesto.py').read());D['pesto']=pesto(D['pasta'])
A={f'run{i}':frame('run',i) for i in range(4)}
A.update({f'jump{i}':frame('jump',i) for i in range(2)});A.update({f'hula{i}':frame('hula',i) for i in range(4)})
exec(open('chars.py').read());exec(open('chars2.py').read());exec(open('buchim.py').read());exec(open('items2.py').read());exec(open('items3.py').read());exec(open('items4.py').read());exec(open('items5.py').read());exec(open('items6.py').read());exec(open('items7.py').read());exec(open('items8.py').read());exec(open('items9.py').read());exec(open('items10.py').read());exec(open('items11.py').read());exec(open('items12.py').read());exec(open('items13.py').read());exec(open('items14.py').read());exec(open('items15.py').read());exec(open('items16.py').read());exec(open('items17.py').read());exec(open('items18.py').read());exec(open('items19.py').read())
A.update(I);A.update(D)
exec(open('cakes3.py').read())
exec(open('wasabi.py').read())
exec(open('tteokguk.py').read())
exec(open('shogatsu.py').read())
exec(open('rollcake.py').read())
_o={};exec(open('opts2.py').read(),_o);A['roll']=_o['five'](False);A['xmasroll']=_o['five'](True)
def uri(im):
    b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
_g={'A':A};exec(open('gungjung.py').read(),_g)
_s={};exec(open('sandwich.py').read(),_s);A.update(_s['ART'])
_i={};exec(open('ing.py').read(),_i);A.update(_i['ICONS'])
_d={};exec(open('don.py').read(),_d);A.update({k:_d[k]() for k in('tendon','sakedon','gyudon','tomatodon')})
_c={};exec(open('chinese.py').read(),_c);A.update({k:_c[k]() for k in('jjajang','jjamppong','chunjang','jjajangbap','jjamppongbap')})
_f={};exec(open('fruitroll.py').read(),_f);A.update({'roll_'+k:_f['fruitroll'](k) for k in('muscat','berry','blueberry')})
_s={};exec(open('sushi.py').read(),_s);A.update({k:_s[k]() for k in('sushi','tuna')});A.update({'sushi_'+k:_s['row'](k) for k in('salmon','tuna','shrimp')});A.update({'sushi_egg':_s['egg2'](),'sushi_futo':_s['futo2']()})
exec(open('students_art.py').read());exec(open('guests_art.py').read())
_ss={};exec(open('salmonsteak.py').read(),_ss);A['salmonsteak']=_ss['salmonsteak']()
_cs={};exec(open('currysand.py').read(),_cs);A['currysand']=_cs['currysand']()
_sx={};exec(open('sandx.py').read(),_sx);A.update({'sandx_'+k:_sx['sand'](k) for k in _sx['F']})
_fx={'uri':uri,'A':A};exec(open('friedx.py').read().replace("json.load(open('a.json'))['friedrice']","uri(A['friedrice'])"),_fx);A.update({'fried_'+k:_fx['fried'](k) for k in _fx['F']})
_ox={'uri':uri,'A':A};exec(open('omx.py').read(),_ox)
A.update({'om_'+k:_ox['fruit'](k) for k in ('berry','blueberry','muscat')});A['om_mayo']=_ox['mayo']();A.update({'om_'+k:_ox['om'](k) for k in _ox['S']})
_ck={'uri':uri,'A':A};exec(open('cakex.py').read().replace("A=json.load(open('a.json'))",'').replace("A['cake']","uri(A['cake'])"),_ck);A.update({'cake_'+k:_ck['make'](k) for k in _ck['F']})
_cu={'uri':uri,'A':A};exec(open('curryx.py').read(),_cu);A.update({'curry_'+k:_cu['make'](k) for k in _cu['F']})
_nb={'uri':uri,'A':A};exec(open('nabex.py').read(),_nb);A.update({'nabe_'+k:_nb['make'](k) for k in _nb['F_ALL']})
_oc={'uri':uri,'A':A};exec(open('ochax.py').read(),_oc);A.update({'ocha_'+k:_oc['make'](k) for k in _oc['F_ALL']})
_st={'uri':uri,'A':A};exec(open('steakx.py').read(),_st);A.update({'steak_'+k:_st['make'](k) for k in _st['F_ALL']})
_ok={'uri':uri,'A':A};exec(open('okonox.py').read(),_ok);A.update({'okono_'+k:_ok['make'](k) for k in _ok['F_ALL']})
_hm={'uri':uri,'A':A};exec(open('hamx.py').read(),_hm);A.update({'hamburg_'+k:_hm['make'](k) for k in _hm['F_ALL']})
_pa={'uri':uri,'A':A};exec(open('pastax.py').read(),_pa);A.update({'pasta_'+k:_pa['make'](k) for k in _pa['F_ALL']})
json.dump({k:uri(v) for k,v in A.items()},open('a.json','w'))
sheet=Image.new('RGBA',(52*10,52*4),(255,228,235,255))
for n,(k,v) in enumerate(A.items()):sheet.alpha_composite(v,((n%10)*52+2,(n//10)*52+2))
sheet.resize((52*10*3,52*4*3),0).save('sheet.png')
