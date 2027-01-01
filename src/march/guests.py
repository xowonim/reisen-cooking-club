exec(open('newguests.py').read().split("def show(")[0].split("for w in('tetsura','rukiha'):")[0])
def body_():
    body=Image.new('RGBA',(48,48));bd=ImageDraw.Draw(body);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=WH)
    bd.polygon([(13,27),(17,27),(20,33),(23,27),(24,27),(25,37),(11,37)],fill=(78,66,126,255));bd.line([(12,36),(24,36)],fill=(58,48,100,255))
    bd.line([(20,28),(20,32)],fill=TIE,width=2);bd.point((20,30),fill=K)
    def hand(x,y):bd.ellipse([x-2,y-2,x+2,y+2],fill=S)
    bd.line([(15,29),(14,34)],fill=WHd,width=3);hand(14,35)
    far=Image.new('RGBA',(48,48));fd=ImageDraw.Draw(far);fd.line([(22,29),(26,34)],fill=WHd,width=3);fd.ellipse([24,33,28,37],fill=S)
    return body,far
HAIR={'shuyul':c4((78,66,62),(54,44,42),(128,112,104)),'aroma':c4((156,68,74),(112,44,52),(196,104,106)),'rona':c4((250,204,212),(226,160,178),(255,236,240))}
def rona_head():
    # Rukiha's head as it is, in pink; only her own mouth and no mole
    hair,hd,hl=HAIR['rona']
    h=rukiha_head(hair,hd,hl);p=h.load()
    for y in range(32):
        for x in range(36):
            if p[x,y]==(98,128,166,255):p[x,y]=(196,126,146,255)
    d=ImageDraw.Draw(h)
    for q in((22,25),(26,25),(23,26),(24,26),(25,26),(29,25)):p[q]=S
    d.line([(21,25),(27,25)],fill=K);d.line([(23,26),(25,26)],fill=(222,104,118,255));d.point([(22,26),(26,26)],fill=K);d.line([(23,27),(25,27)],fill=K)
    return h
def shuyul_head():
    # Yuta's cut behind, Kitsune's fringe mirrored in front
    hair,hd,hl=HAIR['shuyul']
    BANG[0]=[(33,19),(32,20),(30,17),(28,19),(26,17),(25,22),(24,17),(22,19),(20,17),(18,20),(16,17),(14,21),(12,17)]
    h=G['_head2']('y');BANG[0]=None;p=h.load()
    swap={(150,112,150,255):hair,(118,84,120,255):hd,(190,154,192,255):hl,(250,150,150,255):S}
    for y in range(32):
        for x in range(36):p[x,y]=swap.get(p[x,y],p[x,y])
    d=ImageDraw.Draw(h)
    for q in((22,25),(26,25),(23,26),(24,26),(25,26),(17,24)):p[q]=S
    gap=[(19,10),(17,13),(17,16),(18,19),(21,19),(21,15)]
    d.polygon(gap,fill=S);d.line([(19,10),(21,15),(21,18)],fill=hd);d.line([(19,10),(17,13),(17,17),(18,19)],fill=hd)
    d.point([(20,13),(20,14)],fill=hd)
    for x in(17,26):
        d.rectangle([x,19,x+4,23],fill=S);d.line([(x,19),(x+4,19)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(30,26,28,255));d.point((x+1,21),fill=(214,232,120,255))
    d.line([(22,26),(25,26)],fill=K);d.point((21,25),fill=K)
    return h
def head_(who):
    hair,hd,hl=HAIR[who]
    head=Image.new('RGBA',(36,32));d=ImageDraw.Draw(head)
    d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,18),(9,23),(13,26),(15,19),(15,13)],fill=hair)
    if who=='shuyul':
        for q in([(9,11),(5,10),(5,9),(9,8),(12,8)],[(9,19),(7,24),(10,23),(12,25),(14,22)]):d.polygon(q,fill=hair)
    if who=='aroma':
        for q in([(9,12),(4,10),(7,9),(12,7)],[(30,9),(35,7),(34,9),(32,12)],[(9,17),(5,21),(8,20),(7,25),(11,22),(13,27),(15,21)],
                 [(19,5),(19,2),(21,1),(24,1),(22,2),(22,4)]):d.polygon(q,fill=hair)
    if who=='rona':
        for q in([(10,10),(11,2),(17,5),(19,6)],[(22,4),(29,1),(29,7),(27,8)],[(9,16),(3,21),(8,21),(6,25),(11,23),(13,27),(15,20)],
                 [(31,11),(35,10),(34,14),(32,15)]):d.polygon(q,fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    if who=='shuyul':
        bang=[(33,19),(32,20),(30,17),(28,19),(26,17),(25,22),(24,17),(22,19),(20,17),(18,20),(16,17),(14,21),(12,17)]
        d.polygon([(10,9),(33,9)]+bang,fill=hair);d.line(bang,fill=K)
        gap=[(19,10),(17,13),(17,16),(18,19),(21,19),(21,15)]
        d.polygon(gap,fill=S);d.line([(19,10),(21,15),(21,18)],fill=hd);d.line([(19,10),(17,13),(17,17),(18,19)],fill=hd)
        d.point([(20,13),(20,14)],fill=hd)
        d.line([(26,11),(26,15),(25,19)],fill=hd);d.line([(31,11),(32,16)],fill=hd);d.line([(22,11),(23,17)],fill=hd)
    elif who=='aroma':
        bang=[(34,19),(31,16),(30,21),(27,15),(25,21),(24,17),(22,20),(21,15),(17,21),(17,15),(13,20),(12,16)]
        d.polygon([(10,9),(33,9)]+bang,fill=hair);d.line(bang,fill=K)
        d.line([(21,9),(21,14)],fill=hd);d.line([(27,9),(27,14)],fill=hd);d.line([(15,10),(14,15)],fill=hd)
    else:
        bang=[(34,19),(31,15),(31,21),(28,16),(26,18),(24,14),(22,16),(21,12),(19,20),(16,16),(14,21),(12,17)]
        d.polygon([(10,9),(33,9)]+bang,fill=hair);d.line(bang,fill=K)
        d.line([(24,8),(25,13)],fill=hd);d.line([(16,9),(16,14)],fill=hd);d.line([(29,10),(30,14)],fill=hd)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    for x in(17,26):
        if who=='shuyul':
            d.line([(x,19),(x+4,19)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(30,26,28,255));d.point((x+1,21),fill=(214,232,120,255))
        elif who=='aroma':
            d.line([(x,19),(x+4,19)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(84,22,38,255));d.line([(x+1,23),(x+3,23)],fill=(150,62,82,255));d.point((x+1,21),fill=WH)
        else:
            d.line([(x,19),(x+4,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K)
            d.rectangle([x+1,20,x+3,23],fill=(196,52,94,255));d.line([(x+1,23),(x+3,23)],fill=(240,118,150,255));d.line([(x+2,20),(x+3,20)],fill=(128,24,58,255));d.point((x+1,21),fill=WH)
    if who=='shuyul':d.line([(22,26),(25,26)],fill=K);d.point((21,25),fill=K)
    elif who=='aroma':d.line([(22,26),(25,26)],fill=K)
    else:d.line([(22,25),(26,25)],fill=K);d.line([(23,26),(25,26)],fill=(214,92,108,255));d.point([(22,26),(26,26),(24,27),(23,27),(25,27)],fill=K);d.point((24,27),fill=K)
    return _bare(head,36,32)
def guest3(who,hy=0):
    body,far=body_()
    im=Image.new('RGBA',(48,48));im.alpha_composite(outline(far));im.alpha_composite(outline(body))
    if who=='aroma':im.alpha_composite(head_(who),(0,hy+1))
    elif who=='shuyul':im.alpha_composite(shuyul_head(),(0,hy))
    else:       # sits where Rukiha's does, with two tufts where Rukiha has the sprout
        h=rona_head();dy=hy+1
        top=min(y for y in range(h.height) for x in range(15,31) if h.getpixel((x,y))[3])+dy
        t=Image.new('RGBA',(48,48));d=ImageDraw.Draw(t)
        for poly in([(16,top+4),(19,top-3),(23,top+2)],[(23,top+2),(28,top-3),(29,top+4)]):d.polygon(poly,fill=HAIR['rona'][0])
        t=outline(t);t.alpha_composite(h,(0,dy));p=t.load()
        for y in range(top+1,top+3):
            for x in range(17,29):
                if p[x,y]==K and p[x,y-1][3] and p[x,y+1][3]:p[x,y]=HAIR['rona'][0]
        im.alpha_composite(t)
    return im.transpose(Image.FLIP_LEFT_RIGHT)
for w in('aroma','shuyul','rona'):
    guest3(w).save(f'march/guest_{w}.png');guest3(w,1).save(f'march/guest_{w}_b.png')
c=Image.new('RGBA',(384*3,400),(255,240,200,255))
for n,k in enumerate(('aroma','shuyul','rona')):c.alpha_composite(Image.open(f'march/guest_{k}.png').resize((384,384),0),(n*384,8))
c.save('march/guests.png')
c=Image.new('RGBA',(384*3,400),(255,240,200,255))
for n,f in enumerate(('guest_rukiha.png','march/guest_rona.png','march/guest_shuyul.png')):c.alpha_composite(Image.open(f).resize((384,384),0),(n*384,8))
c.save('march/cmp.png')
