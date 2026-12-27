# Mamoru, Art, Yuta, plus the tiny Airi pickup
_VEST=(78,66,126,255);_VESTd=(58,48,100,255)
def _head2(who):
    im,d=new(36,32)
    if who=='m':   # white bob to the chin, ahoge, a lock of bangs across one eye
        h=(234,232,238,255);hd=(188,184,200,255);hl=(255,255,255,255)
        d.chord([6,6,33,29],140,400,fill=h);d.polygon([(7,16),(6,27),(10,26),(11,29),(16,26),(15,12)],fill=h)
    elif who=='r': # long pale blonde
        h=(226,222,184,255);hd=(176,172,136,255);hl=(255,252,222,255)
        d.ellipse([5,3,33,27],fill=h);d.polygon([(6,13),(3,26),(7,25),(6,31),(11,28),(13,31),(16,22),(14,14)],fill=h)
    else:          # Yuta: soft violet, a little fluffy
        h=(150,112,150,255);hd=(118,84,120,255);hl=(190,154,192,255)
        d.chord([7,3,32,27],150,390,fill=h);d.polygon([(8,17),(7,23),(11,22),(13,25),(15,19),(15,13)],fill=h)
    if who=='y':   # two thin ends sticking out, as in the drawing
        d.line([(9,11),(6,10),(5,9)],fill=h);d.line([(31,11),(33,10),(34,9)],fill=h)
    im=outline(im);d=ImageDraw.Draw(im)
    _face(d)
    if who=='m':
        bang=[(33,19),(30,15),(29,18),(26,14),(23,21),(21,13),(17,18),(16,13),(13,20)]
    elif who=='r':
        bang=[(33,21),(30,14),(28,18),(26,13),(23,22),(21,13),(18,18),(16,13),(13,21)]
    else:
        bang=[(34,20),(31,14),(32,21),(27,15),(28,23),(21,14),(23,21),(17,13),(18,20),(12,17)]
    d.polygon([(11,9),(32,9)]+bang,fill=h);d.line(bang,fill=K)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2);d.line([(21,10),(20,15)],fill=hd);d.line([(9,14),(9,22)],fill=hd)
    if who=='y':   # one strand of the fringe swept to the right
        d.line([(22,9),(27,14)],fill=hd)
    if who=='r':   # coloured streaks
        d.line([(16,8),(14,17)],fill=(196,108,128,255),width=2);d.line([(29,8),(31,18)],fill=(112,120,190,255),width=2)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    iris={'m':(30,26,32,255),'r':(206,42,100,255),'y':(148,92,172,255)}[who]
    for x in(17,26):
        if who=='y':d.line([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,21,x+3,23],fill=iris)
        else:   # Mamoru and Art: a rounded lid, the iris reaching right up to it
            d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,20,x+3,23],fill=iris)
        d.point((x+1,21),fill=W)
    if who=='y':   # beaming, with a mole and pink cheeks
        d.line([(23,26),(25,26)],fill=K);d.point([(22,25),(26,25)],fill=K);d.point((17,24),fill=K)
        for x in(15,28):d.line([(x,25),(x+1,24)],fill=(250,150,150,255))
    elif who=='m':d.line([(23,26),(24,26)],fill=(204,110,114,255))
    else:d.line([(22,26),(24,26)],fill=K)
    im=_bare(im,36,32)
    if who=='m':   # ahoge as in the drawing: two pointed blades from one root, set pixel by pixel
        rows=["..KK.........",
              ".KhhK........",
              "..KhhK..KKK..",
              "..KhhK.KhhhK.",
              "...KhhKhhKhK.",
              "....KhhhK.K..",
              "....KhhhK....",
              "....hhhhh...."]
        for j,row in enumerate(rows):
            for x,c in enumerate(row):
                if c!='.':im.putpixel((15+x,j),K+(255,) if c=='K' and len(K)==3 else (K if c=='K' else h))
    return im
def _torso2(who,d,dx=0):
    d.polygon([(13+dx,26),(23+dx,26),(25+dx,37),(11+dx,37)],fill=_WH)
    if who!='y':
        d.polygon([(13+dx,27),(17+dx,27),(20+dx,33),(23+dx,27),(24+dx,27),(25+dx,37),(11+dx,37)],fill=_VEST)
        d.line([(12+dx,36),(24+dx,36)],fill=_VESTd)
    else:d.line([(12+dx,36),(24+dx,36)],fill=(44,42,54,255),width=2)
    d.line([(20+dx,28),(20+dx,32)],fill=(156,130,184,255),width=2);d.point((20+dx,30),fill=K)
def _frame2(who,kind,i=0,bub=0,paint=9):
    im,d=new(48,48);body,bd=new(48,48);hd=_head2(who)
    hy=[0,1,0,1][i%4] if kind!='jump' else 0
    if who=='r': # the back of the long hair hangs behind the body
        back=Image.new('RGBA',(48,48));sway={'run':i%2,'jump':-2,'hula':0}[kind]
        ImageDraw.Draw(back).polygon([(10,18),(28,20),(26,30),(19,40),(17,35),(13,42+sway),(12,36),(6,40+sway),(8,30),(5,28)],fill=(204,200,162,255))
        ImageDraw.Draw(back).line([(16,27),(14,36)],fill=(96,140,104,255),width=2)
        im.alpha_composite(outline(back))
    if kind=='run':
        legs=[((21,37),(27,43)),((16,37),(8,42))],[((19,37),(21,44)),((17,37),(13,40))],[((16,37),(9,43)),((21,37),(28,42))],[((17,37),(20,44)),((19,37),(14,40))]
        for a,b in legs[i]:leg(bd,a,b)
        _torso2(who,bd);ax=[(9,33),(14,35),(27,32),(22,35)][i]
        bd.line([(18,29),ax],fill=_WHd,width=4);hand(bd,*ax)
        fa,fd=new(*(48, 48));fx=[(29,33),(24,35),(8,32),(14,35)][i];fd.line([(20,29),fx],fill=_WHd,width=4);hand(fd,*fx);far=outline(fa)
    elif kind=='jump':
        leg(bd,(21,36),(27,40));leg(bd,(15,36),(9,41));_torso2(who,bd)
        bd.line([(16,29),(7,24+i*3)],fill=_WHd,width=4);hand(bd,7,24+i*3)
        fa,fd=new(*(48, 48));fd.line([(21,30),(30,27)],fill=_WHd,width=4);hand(fd,31,27);far=outline(fa)
    else:
        leg(bd,(15,37),(13,44));leg(bd,(21,37),(23,44));_torso2(who,bd)
        if who=='m':
            for sx,hx_ in((14,10),(22,26)):bd.line([(sx,29),(hx_,35+hy)],fill=_WHd,width=3);hand(bd,hx_,35+hy)
    body=outline(body)
    if kind!='hula':im.alpha_composite(far)
    im.alpha_composite(body)
    if who=='m':
        l=Image.new('RGBA',(48,48));l.paste(hd,(0,hy));im.alpha_composite(l.transform(l.size,Image.AFFINE,(1,0,2,0,1,0),Image.NEAREST))
    else:im.alpha_composite(hd,(0,hy))
    if kind=='hula':
        def layer(fn):
            l=Image.new('RGBA',(48,48));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
        if who=='r': # painting at an easel
            wood=(160,108,66,255)
            layer(lambda g:(g.line([(31,46),(36,19)],fill=wood,width=2),g.line([(45,46),(41,19)],fill=wood,width=2),g.line([(31,39),(46,39)],fill=wood,width=2)))
            rows=["vvvvvvvbkvvvvv",
                  "vvwvvvvvvbkkpk",
                  "vvvvvvvvpPpbpp",
                  "uuuuuuwuuppPpu",
                  "uuyyuuuuuuupuu",
                  "qyyuuuuuuuuuuu",
                  "qyyqqqqqmqqqqq",
                  "qqyyqqqmmmqqqq",
                  "ooooomMMMMmooo",
                  "oommMMMMMMMMmo",
                  "MMMMMMMMMMMMMM",
                  "llllyllllLllll",
                  "lLLlyylllllLLl",
                  "llllyllLLlllll",
                  "lLlllllllllyll",
                  "ggllllllllggpg",
                  "gpgglllllgpggg"]
            pal={'v':(108,104,190),'u':(166,140,214),'q':(244,166,196),'o':(255,206,170),'y':(255,240,170),'w':(255,255,255),'m':(128,116,170),'M':(92,86,140),'l':(120,184,222),'L':(214,240,250),'g':(86,150,110),'p':(255,190,214),'P':(240,120,164),'b':(120,78,66),'k':(120,78,66)}
            shown=round(paint*len(rows)/9)
            def canvas(g):
                g.rectangle([32,21,45,37],fill=(255,253,246,255))
                for j,row in enumerate(rows):
                    for x,c in enumerate(row):
                        if j<shown or (j==shown and x<(i+1)*3):g.point((32+x,21+j),fill=pal[c]+(255,))
            layer(canvas)
            tx,ty=[33,35,37,35][i],min(21+shown,36)
            hy_=30+(ty-21)//4
            layer(lambda g:(g.line([(22,30),(27,hy_)],fill=_WHd,width=3),hand(g,27,hy_),g.line([(29,hy_),(tx,ty)],fill=wood),g.point([(tx,ty),(tx+1,ty)],fill=(232,90,110,255))))
        elif who=='y': # heart box of chocolates, thinking of Airi
            up=[0,-1,-2,-1][i]
            def box(g):
                red=(214,48,66,255);x,y=16,31+up
                g.ellipse([x,y,x+9,y+8],fill=red);g.ellipse([x+8,y,x+17,y+8],fill=red);g.polygon([(x,y+5),(x+17,y+5),(x+9,y+13),(x+8,y+13)],fill=red)
                for cx,cy,c in((x+3,y+3,(104,62,44,255)),(x+11,y+3,(150,94,60,255)),(x+7,y+6,(246,214,170,255))):g.ellipse([cx,cy,cx+3,cy+3],fill=c)
            layer(box)
            layer(lambda g:(hand(g,16,37+up),hand(g,33,37+up)))
            def bubble(g):
                g.ellipse([31,1,46,14],fill=W);g.polygon([(33,11),(31,17),(37,13)],fill=W)
            if bub:
                l=Image.new('RGBA',(48,48));bubble(ImageDraw.Draw(l));l=outline(l)
                l.alpha_composite(_AIRI.resize((12,13),Image.NEAREST),(33,1))
                l.putalpha(l.getchannel('A').point(lambda a:int(a*bub)));im.alpha_composite(l)
    return im
def _airi():
    rows=["....rr....rr....",
          "...rrrr..rrrr...",
          "...rrrrrrrrrr...",
          "....rrRRRRrr....",
          "...yyyyyyyyyy...",
          "..yyyyyyyyyyyy..",
          "..yyyyhyyyhyyy..",
          ".yyy.y.yy.y.yyy.",
          ".yyssssssssssyy.",
          "yyysvvssssvvsyyy",
          ".yysvvssssvvsyy.",
          "yyyspssmmsspsyyy",
          ".yyyssssssssyyy.",
          "yyy.yddwwddy.yyy",
          ".yy..dddddd..yy."]
    pal={'r':(222,44,60,255),'R':(170,26,46,255),'y':(248,208,96,255),'h':(255,236,160,255),'s':S,'v':(142,86,190,255),'p':(250,160,160,255),'m':(208,100,106,255),'d':(62,56,92,255),'w':(255,255,255,255)}
    im=Image.new('RGBA',(18,17))
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c!='.':im.putpixel((i+1,j+1),pal[c])
    return outline(im)
_AIRI=_airi()
for _w in('m','r','y'):
    for _k,_n in(('run',4),('jump',2),('hula',4)):
        for _i in range(_n):A[f'{_w}_{_k}{_i}']=_frame2(_w,_k,_i)
for _i in range(4):A[f'y_hulaF{_i}']=_frame2('y','hula',_i,.5);A[f'y_hulaB{_i}']=_frame2('y','hula',_i,1)
for _s in range(10):
    for _i in range(4):A[f'r_hulaP{_s}_{_i}']=_frame2('r','hula',_i,paint=_s)
_g,_gd=new(48,48);_vguitar(_gd,0);_g=outline(_g);A['vguitar']=_g.crop(_g.getbbox())
A['airi']=_AIRI
