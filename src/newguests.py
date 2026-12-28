exec(open('kitsune.py').read().split("if __name__=='__main__':")[0])
def rukiha_head(hair,hd,hl):
    BANG[0]=[(33,20),(31,16),(27,21),(27,15),(21,21),(22,14),(16,20),(17,14),(12,18)]
    h=G['_head2']('y');BANG[0]=None;p=h.load()
    swap={(150,112,150,255):hair,(118,84,120,255):hd,(190,154,192,255):hl,(250,150,150,255):S}
    for y in range(32):
        for x in range(36):p[x,y]=swap.get(p[x,y],p[x,y])
    # a few extra curls flicking out around Yuta's cut
    curl=Image.new('RGBA',(36,32));d=ImageDraw.Draw(curl)
    for poly in([(9,10),(6,9),(6,8),(9,7),(11,8)],[(9,16),(6,18),(6,20),(8,19),(10,19)],[(11,22),(9,25),(10,26),(12,25),(14,23)],
                [(30,9),(33,8),(34,9),(32,10),(32,12)]):d.polygon(poly,fill=hair)
    im=outline(curl);im.alpha_composite(h);p=im.load();d=ImageDraw.Draw(im)
    for q in((22,25),(26,25),(23,26),(24,26),(25,26),(17,24)):p[q]=S
    d.line([(23,26),(25,26)],fill=K);d.point((29,25),fill=(96,56,60,255))
    soft=(98,128,166,255)          # thinner-looking fringe lines on the pale hair
    a=im.copy().load()
    for y in range(9,20):
        for x in range(1,35):
            n=[a[x+i,y+j] for i,j in((1,0),(-1,0),(0,1),(0,-1))]
            if a[x,y]==K and all(c[3] for c in n) and hair in n:p[x,y]=soft
    for x in(17,26):        # magenta eyes
        d.rectangle([x+1,21,x+3,23],fill=(214,62,128,255));d.line([(x+1,23),(x+3,23)],fill=(240,128,196,255));d.line([(x+2,21),(x+3,21)],fill=(130,30,80,255));d.point((x+1,21),fill=WH)
    return im
def guest2(who,hy=0):
    hair,hd,hl={'tetsura':c4((188,190,196),(146,148,158),(230,232,238)),'rukiha':c4((190,230,248),(146,196,230),(234,249,255))}[who]
    body=Image.new('RGBA',(48,48));bd=ImageDraw.Draw(body);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=WH)
    vest,vd={'tetsura':((78,66,126,255),(58,48,100,255)),'rukiha':((138,190,232,255),(98,148,200,255))}[who]
    bd.polygon([(13,27),(17,27),(20,33),(23,27),(24,27),(25,37),(11,37)],fill=vest);bd.line([(12,36),(24,36)],fill=vd)
    bd.line([(20,28),(20,32)],fill=TIE,width=2);bd.point((20,30),fill=K)
    def hand(x,y):bd.ellipse([x-2,y-2,x+2,y+2],fill=S)
    bd.line([(15,29),(14,34)],fill=WHd,width=3);hand(14,35)
    far=Image.new('RGBA',(48,48));fd=ImageDraw.Draw(far);fd.line([(22,29),(26,34)],fill=WHd,width=3);fd.ellipse([24,33,28,37],fill=S)
    head=Image.new('RGBA',(36,32));d=ImageDraw.Draw(head)
    d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,18),(10,22),(13,25),(15,19),(15,13)],fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    edge=tuple(int(v*.62) for v in hd[:3])+(255,)
    if who=='tetsura':   # full fringe with the forehead showing on one side
        bang=[(33,21),(31,17),(29,19),(27,16),(25,20),(23,16),(21,18),(19,17),(17,18),(15,17),(12,20)]
        d.polygon([(10,9),(33,9)]+bang,fill=hair);d.line(bang,fill=K)
        gap=[(19,11),(17,14),(16,18),(21,18),(22,16),(21,13)]
        d.polygon(gap,fill=S);d.line([(19,11),(17,14),(16,18)],fill=hd);d.line([(19,11),(21,13),(22,16),(21,18)],fill=hd)
        d.line([(25,11),(26,17)],fill=hd);d.line([(29,10),(31,16)],fill=hd);d.line([(13,11),(12,17)],fill=hd)
    else:                # soft parted locks
        bang=[(34,20),(31,15),(30,20),(28,16),(26,21),(24,14),(23,18),(20,15),(17,19),(16,15),(13,20),(12,17)]
        d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=K)
        d.line([(23,8),(24,13)],fill=hd);d.line([(29,10),(30,14)],fill=hd);d.line([(17,9),(15,14)],fill=hd)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2)
    d.line([(10,13),(10,17)],fill=hd)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    for x in(17,26):
        out=x if x==17 else x+4
        if who=='tetsura':   # Hirashi's lid shape, with a bright blue iris and a catchlight
            d.line([(x,19),(x+4,19)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(34,58,150,255));d.line([(x+1,23),(x+3,23)],fill=(72,120,226,255));d.point((x+1,21),fill=WH)
        else:                # round magenta eyes
            d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K)
            d.rectangle([x+1,20,x+3,23],fill=(214,62,128,255));d.line([(x+1,23),(x+3,23)],fill=(240,128,196,255));d.line([(x+2,20),(x+3,20)],fill=(130,30,80,255));d.point((x+1,21),fill=WH)
    if who=='tetsura':
        d.line([(22,26),(25,26)],fill=K)
        ink=(24,22,28,255);d.rectangle([12,22,12,22],fill=ink);d.line([(12,24),(12,26)],fill=ink)
    else:
        d.line([(23,26),(24,26)],fill=K);d.point([(22,25),(25,25)],fill=K)
        d.point((29,25),fill=(96,56,60,255))     # mole under the eye
    head=rukiha_head(hair,hd,hl) if who=='rukiha' else _bare(head,36,32)
    im=Image.new('RGBA',(48,48));im.alpha_composite(outline(far));im.alpha_composite(outline(body))
    if who!='rukiha':im.alpha_composite(head,(0,hy))
    else:                 # sit the head a touch lower so the sprout has room
        im.alpha_composite(head,(0,hy+1))
        p=im.load();top=min(y for y in range(48) if p[21,y][3])
        rows=["KK...KK",
              "KhK.KhK",
              ".KhKhK.",
              "..KhK.."]
        for j,row in enumerate(rows):
            for i,c in enumerate(row):
                if c!='.' and 0<=top-3+j<48:p[18+i,top-3+j]=K if c=='K' else hair
    return im.transpose(Image.FLIP_LEFT_RIGHT)
for w in('tetsura','rukiha'):
    guest2(w).save(f'guest_{w}.png');guest2(w,1).save(f'guest_{w}_b.png')
def show(names,path):
    c=Image.new('RGBA',(384*len(names),400),(255,240,200,255))
    for n,k in enumerate(names):c.alpha_composite(Image.open(f'guest_{k}.png').convert('RGBA').resize((384,384),0),(n*384,8))
    c.save(path)
show(['tetsura','rukiha'],'new_guests.png')
