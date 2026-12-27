# two more club members: Siryu and Atsushi, same build as Reisen so they run and jump the same way
def _bare(im,w,h):
    a=im.load()
    for q in [(x,y) for y in range(h) for x in range(w) if not a[x,y][3] and any(0<=x+i<w and 0<=y+j<h and a[x+i,y+j][3] and a[x+i,y+j]!=K for i,j in((1,0),(-1,0),(0,1),(0,-1)))]:a[q]=K
    return im
def _face(d):
    d.polygon([(13,14),(31,14),(31,21),(28,26),(23,28),(18,27),(14,23)],fill=S)
    d.line([(31,16),(31,21),(28,26),(23,28),(18,27),(14,23)],fill=K)
def _siryu_head():
    h=(146,120,170,255);hd=(112,90,140,255);hl=(188,164,210,255)
    im,d=new(36,32)
    d.chord([7,3,32,27],150,390,fill=h);d.polygon([(8,18),(10,22),(13,25),(15,19),(15,13)],fill=h)
    im=outline(im);d=ImageDraw.Draw(im)
    _face(d)
    d.polygon([(11,9),(31,9),(33,18),(28,16),(27,19),(24,15),(21,18),(18,15),(15,19),(12,15)],fill=h)
    d.line([(33,18),(28,16),(27,19),(24,15),(21,18),(18,15),(15,19),(12,15)],fill=K)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2);d.line([(21,10),(20,15)],fill=hd);d.line([(10,14),(11,20)],fill=hd)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    # calm eyes: pink on the left, violet on the right
    for x,c in((17,(232,110,190,255)),(26,(112,84,150,255))):
        d.line([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,21,x+3,23],fill=c);d.point((x+1,21),fill=W)
    d.line([(23,26),(24,26)],fill=(204,110,114,255))
    return _bare(im,36,32)
def _atsushi_head():
    h=(238,190,178,255);hd=(208,152,144,255);hl=(255,222,210,255)
    im,d=new(36,32)
    d.ellipse([5,3,33,26],fill=h);d.polygon([(6,13),(4,21),(10,24),(12,26),(14,15)],fill=h)
    im=outline(im);d=ImageDraw.Draw(im)
    _face(d)
    d.polygon([(11,9),(32,9),(33,24),(29,22),(26,23),(23,17),(21,13),(18,18),(16,15),(13,18)],fill=h)
    d.line([(33,24),(29,22),(26,23),(23,17),(21,13),(18,18),(16,15),(13,18)],fill=K)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2)
    d.line([(24,10),(27,19)],fill=hd);d.line([(28,11),(30,20)],fill=hd);d.line([(8,14),(9,21)],fill=hd)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    d.line([(16,20),(21,20)],fill=K);d.rectangle([17,21,20,23],fill=(150,90,92,255));d.point((17,21),fill=W)
    d.point((23,26),fill=(214,108,108,255))
    return _bare(im,36,32)
_WH=(250,250,255,255);_WHd=(206,208,224,255);_HOOD=(78,76,84,255);_HOODd=(56,54,62,255);_RED=(176,70,70,255)
def _torso_siryu(d,dx=0):
    d.polygon([(13+dx,26),(23+dx,26),(25+dx,37),(11+dx,37)],fill=_WH)
    d.line([(12+dx,36),(24+dx,36)],fill=(44,42,54,255),width=2)
    d.polygon([(18+dx,26),(23+dx,26),(22+dx,29),(20+dx,27)],fill=_WHd)
    d.line([(20+dx,28),(21+dx,34)],fill=(156,130,184,255),width=2);d.point([(20+dx,30),(21+dx,32)],fill=K)
def _torso_atsushi(d,dx=0):
    d.polygon([(12+dx,26),(24+dx,26),(26+dx,38),(10+dx,38)],fill=_HOOD)
    d.polygon([(16+dx,26),(24+dx,26),(21+dx,30)],fill=_RED)
    d.line([(18+dx,29),(18+dx,33)],fill=_HOODd);d.line([(22+dx,29),(22+dx,33)],fill=_HOODd)
    d.line([(12+dx,35),(23+dx,35)],fill=_HOODd)
def _loaf(d,x,y):
    # whole shokupan: three domed tops on one long golden block
    crust=(206,128,52,255);lit=(234,170,84,255);side=(246,202,122,255)
    d.rectangle([x,y+4,x+18,y+10],fill=crust)
    for k in range(3):d.ellipse([x+k*6,y,x+k*6+7,y+7],fill=crust);d.ellipse([x+k*6+1,y+1,x+k*6+5,y+4],fill=lit)
    d.rectangle([x+1,y+7,x+17,y+9],fill=side)
    for k in(6,12):d.line([(x+k,y+3),(x+k,y+6)],fill=(160,92,34,255))
def _tray(d,x,y):
    d.polygon([(x+2,y),(x+23,y),(x+25,y+3),(x,y+3)],fill=(150,154,168,255))
    d.rectangle([x,y+3,x+25,y+5],fill=(96,98,112,255));d.line([(x+3,y+1),(x+22,y+1)],fill=(196,200,212,255))
def _mitt(d,x,y):
    m=(232,92,104,255);d.ellipse([x-3,y-3,x+3,y+4],fill=m);d.rectangle([x-3,y+3,x+2,y+5],fill=(255,214,120,255));d.point((x-1,y-1),fill=(255,170,176,255))
def _vguitar(d,strum):
    body=(206,44,56,255);edge=(250,246,240,255)
    d.line([(24,35),(39,23)],fill=(150,100,62,255),width=2)
    d.polygon([(37,22),(42,19),(43,22),(39,26)],fill=(40,36,44,255))
    for x,y in((27,33),(31,30),(35,27)):d.point((x,y),fill=(236,230,220,255))
    # V body: two wings from the neck joint
    d.polygon([(27,34),(6,29),(8,34),(21,37),(14,44),(20,45)],fill=body)
    d.line([(9,31),(22,35)],fill=edge);d.line([(17,43),(25,36)],fill=edge)
    d.rectangle([19,34,21,37],fill=(44,40,48,255))
    hand(d,20,34+strum)
def _frame(who,kind,i=0):
    W_=48
    im,d=new(W_,48);body,bd=new(W_,48)
    hd=_siryu_head() if who=='s' else _atsushi_head()
    torso_=_torso_siryu if who=='s' else _torso_atsushi
    sleeve=_WHd if who=='s' else _HOODd
    hy=[0,1,0,1][i%4] if kind!='jump' else 0;hx=0
    if kind=='run':
        legs=[((21,37),(27,43)),((16,37),(8,42))],[((19,37),(21,44)),((17,37),(13,40))],[((16,37),(9,43)),((21,37),(28,42))],[((17,37),(20,44)),((19,37),(14,40))]
        for a,b in legs[i]:leg(bd,a,b)
        torso_(bd);ax=[(9,33),(14,35),(27,32),(22,35)][i]
        bd.line([(18,29),ax],fill=sleeve,width=4);hand(bd,*ax)
        fa,fd=new(*(48, 48));fx=[(29,33),(24,35),(8,32),(14,35)][i];fd.line([(20,29),fx],fill=sleeve,width=4);hand(fd,*fx);far=outline(fa)
    elif kind=='jump':
        leg(bd,(21,36),(27,40));leg(bd,(15,36),(9,41));torso_(bd)
        bd.line([(16,29),(7,24+i*3)],fill=sleeve,width=4);hand(bd,7,24+i*3)
        fa,fd=new(*(48, 48));fd.line([(21,30),(30,27)],fill=sleeve,width=4);hand(fd,31,27);far=outline(fa)
    elif who=='s':
        leg(bd,(15,37),(13,44));leg(bd,(21,37),(23,44));torso_(bd)
    else: # low wide rock stance, stomping
        a,b=[((5,44),(31,44)),((7,44),(29,43)),((4,44),(32,44)),((8,42),(30,44))][i]
        leg(bd,(15,36),a);leg(bd,(21,36),b);torso_(bd)
        hy=[0,3,-1,2][i];hx=[0,2,-2,1][i]
    body=outline(body)
    if kind!='hula':im.alpha_composite(far)
    im.alpha_composite(body);im.alpha_composite(hd,(hx,hy) if hx>=0 else (0,hy),(0,0) if hx>=0 else (-hx,0))
    if kind=='hula':
        def layer(fn):
            l=Image.new('RGBA',(W_,48));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
        if who=='s': # oven mitts and a fresh loaf, lifted up and down
            up=[0,-1,-2,-1][i]
            layer(lambda g:(g.line([(14,29),(13,38+up)],fill=sleeve,width=3),g.line([(22,29),(36,38+up)],fill=sleeve,width=3)))
            layer(lambda g:_tray(g,12,37+up))
            layer(lambda g:_loaf(g,15,28+up))
            layer(lambda g:_mitt(g,12,39+up));layer(lambda g:_mitt(g,37,39+up))
            if i in(1,2):
                s=ImageDraw.Draw(im)
                for x in(20,27,32):s.line([(x,27+up),(x+1,26+up),(x,25+up),(x+1,24+up)],fill=(190,170,160,255))
        else: # V guitar: thrashed, neck jerked up on the big strokes
            lift=[-2,-3,-4,-2][i]
            def axe(g):
                l=Image.new('RGBA',(W_,48));_vguitar(ImageDraw.Draw(l),[-3,3,-3,3][i]);im.alpha_composite(outline(l.rotate([0,-5,12,-4][i],Image.NEAREST,center=(22,35))))
            axe(None)
            layer(lambda g:(g.line([(22,29),(30,31-lift)],fill=sleeve,width=3),hand(g,31,31-lift)))
            s=ImageDraw.Draw(im);P_=(122,90,190,255);Y_=(255,190,30,255)
            def note(x,y):
                s.line([(x+2,y),(x+2,y+6)],fill=P_);s.line([(x+2,y),(x+4,y+2)],fill=P_);s.rectangle([x,y+5,x+2,y+6],fill=P_)
            def bolt(x,y,m):
                s.line([(x,y),(x+2*m,y+3),(x,y+4),(x+3*m,y+8)],fill=Y_,width=2)
            for x,y in[[(38,6)],[(40,2),(2,9)],[(3,3),(40,9)],[(2,6)]][i]:note(x,y)
            if i in(1,2):bolt(5,18,-1);bolt(40,28,1)
    return im
for _w in('s','a'):
    for _k,_n in(('run',4),('jump',2),('hula',4)):
        for _i in range(_n):A[f'{_w}_{_k}{_i}']=_frame(_w,_k,_i)
# the tower of okonomiyaki: layer on layer, far past what a plate should hold
def _tower():
    im=Image.new('RGBA',(48,64))
    def layer(fn):
        l=Image.new('RGBA',(48,64));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
    layer(lambda g:(g.ellipse([2,50,45,62],fill=W),g.ellipse([7,52,40,59],fill=(225,232,245,255))))
    off=(0,1,2,1,-1,-2,-1,1,2,1,0)
    for n,dx in enumerate(off):
        y=51-n*4.4;y=int(y);x=9+dx
        def one(g,x=x,y=y):
            g.ellipse([x,y+1,x+29,y+7],fill=(232,170,84,255));g.ellipse([x,y-1,x+29,y+4],fill=(122,56,28,255))
            g.line([(x+4,y+1),(x+8,y+3),(x+12,y),(x+16,y+3),(x+20,y),(x+25,y+2)],fill=(255,242,200,255))
        layer(one)
    s=ImageDraw.Draw(im)
    for x,y in((17,6),(22,5),(27,7),(20,8),(30,6)):s.line([(x,y),(x+2,y-1)],fill=(226,158,108,255))
    for x,y in((19,7),(25,6),(28,5),(16,9)):s.point((x,y),fill=(90,160,70,255))
    D['tower']=im
_tower()
