def steak(d):
    crust=(96,48,26,255);top=(142,78,40,255);hi=(178,104,54,255);mark=(62,30,18,255)
    # thick seared cut: side wall, then the grilled top face
    d.polygon([(7,15),(8,21),(13,25),(23,26),(29,23),(29,16)],fill=crust)
    d.polygon([(7,15),(10,10),(17,8),(25,9),(30,13),(29,17),(23,20),(13,20),(8,18)],fill=top)
    d.line([(11,11),(17,9),(23,10)],fill=hi)
    for x in(10,15,20,25):d.line([(x,12),(x+4,18)],fill=mark,width=2)
    # butter melting on top
    d.polygon([(13,13),(19,11),(24,14),(18,17),(12,15)],fill=(255,208,72,255))
    d.polygon([(15,10),(21,9),(22,12),(16,13)],fill=(255,240,150,255));d.line([(16,13),(22,12)],fill=(232,176,48,255))
    # two carved slices showing a pink middle
    for x,y in((28,17),(34,16)):
        d.polygon([(x,y),(x+5,y-1),(x+9,y+8),(x+4,y+10)],fill=crust)
        d.polygon([(x+1,y+1),(x+4,y),(x+8,y+8),(x+4,y+9)],fill=(214,92,96,255))
        d.line([(x+3,y+2),(x+5,y+7)],fill=(250,152,148,255),width=2)
    # rosemary sprig at the back, roasted garlic in front
    d.line([(29,13),(42,6)],fill=(74,112,58,255))
    for x in(31,34,37,40):
        y=13-(x-29)*7//13;d.line([(x,y),(x,y-3)],fill=(104,156,76,255));d.line([(x,y),(x+3,y+1)],fill=(84,134,64,255))
    for x,y in((5,22),(10,25),(16,27)):
        d.ellipse([x,y-2,x+4,y+1],fill=(246,224,170,255));d.point([(x+1,y-1),(x+2,y-1)],fill=(255,248,220,255));d.point((x+3,y+1),fill=(196,140,70,255))
def ocha(d):
    blue=(72,108,172,255);dk=(48,76,132,255);rim=(244,246,252,255);tea=(176,192,84,255);tl=(206,216,122,255)
    d.rectangle([17,28,30,30],fill=dk)
    d.chord([6,4,41,29],0,180,fill=blue);d.arc([6,4,41,29],20,70,fill=dk,width=3)
    for x in(11,17,23,29,35):d.line([(x,23),(x+2,26)],fill=rim);d.line([(x+2,23),(x,26)],fill=rim)
    d.ellipse([6,10,41,23],fill=rim);d.ellipse([8,11,39,21],fill=tea);d.arc([10,13,37,20],30,150,fill=tl)
    # rice island standing out of the tea
    d.chord([13,8,34,26],180,360,fill=(255,255,250,255));d.ellipse([13,15,34,19],fill=(255,255,250,255))
    for x,y in((16,14),(19,11),(29,13),(31,16),(21,17),(27,17),(15,17),(24,10)):d.point([(x,y),(x+1,y)],fill=(214,218,206,255))
    # flaked salmon, nori shreds, wasabi, sesame
    d.polygon([(18,10),(22,6),(27,7),(30,11),(26,14),(20,13)],fill=(246,122,84,255))
    d.line([(21,9),(24,12)],fill=(255,198,170,255));d.line([(25,8),(28,11)],fill=(255,198,170,255))
    for a,b in(((14,13),(19,17)),((17,13),(14,17)),((30,10),(33,15)),((33,12),(29,17)),((28,15),(32,18))):d.line([a,b],fill=(30,52,42,255))
    d.ellipse([23,4,27,8],fill=(142,198,76,255));d.point((24,5),fill=(206,238,142,255))
    for x,y in((17,15),(23,15),(31,14),(25,17)):d.point((x,y),fill=(226,178,88,255))
def hamburg(d):
    dk=(84,40,22,255);br=(134,70,36,255);lt=(172,100,52,255);sa=(112,34,24,255);sh=(178,68,42,255);gl=(248,160,112,255)
    d.ellipse([5,19,43,29],fill=sa);d.arc([7,20,41,28],40,110,fill=sh)
    # plump patty
    d.ellipse([9,11,39,27],fill=dk);d.ellipse([9,7,39,23],fill=br);d.ellipse([12,9,36,18],fill=lt)
    for x,y in((12,19),(17,22),(30,21),(35,17),(24,23),(14,15),(33,20)):d.point([(x,y),(x+1,y)],fill=(62,28,16,255))
    for x,y in((15,20),(28,22),(36,15),(21,21)):d.point((x,y),fill=(214,142,82,255))
    # demi-glace poured over the middle, running down in drips
    d.ellipse([14,7,34,16],fill=sa)
    for x,y0,y1 in((16,12,19),(22,13,22),(29,13,18),(33,11,16)):d.line([(x,y0),(x,y1)],fill=sa,width=2);d.ellipse([x-1,y1-1,x+2,y1+1],fill=sa)
    d.arc([17,8,31,14],190,300,fill=sh,width=2);d.line([(19,10),(21,9)],fill=gl);d.point([(23,9),(28,11),(22,18)],fill=gl)
def friedrice(d):
    # after a photo: a loose heap of golden rice, grain by grain, with egg, ham, carrot and leek
    import random,math
    r=random.Random(7)
    heap=[(6,23),(8,18),(12,13),(17,9),(21,7),(27,7),(32,10),(37,14),(41,19),(42,23),(37,26),(28,27),(18,27),(10,26)]
    m=Image.new('1',(48,32));ImageDraw.Draw(m).polygon(heap,fill=1)
    pts=[(x,y) for y in range(32) for x in range(48) if m.getpixel((x,y))]
    for x,y in pts:
        shade=(y-7)/20+(x-24)/70+r.uniform(-.25,.25)
        d.point((x,y),fill=(255,238,170,255) if shade<.3 else (250,214,112,255) if shade<.72 else (228,176,78,255))
    for x,y in r.sample(pts,70):
        if m.getpixel((min(x+1,47),y)):d.point([(x,y),(x+1,y)],fill=(255,250,214,255) if y<22 else (255,232,160,255))
    def bit(x,y,c,hi):
        d.rectangle([x,y,x+2,y+1],fill=c);d.point((x,y),fill=hi);d.point([(x+1,y+2),(x+2,y+2)],fill=(198,142,58,255))
    for x,y in((14,14),(29,11),(22,20),(36,20),(11,21)):bit(x,y,(232,104,118,255),(255,170,176,255))
    for x,y in((23,10),(33,16),(17,22),(29,23)):bit(x,y,(238,116,34,255),(255,176,96,255))
    for x,y in((18,16),(27,15),(10,18),(32,22),(24,24)):
        d.ellipse([x,y,x+4,y+2],fill=(255,196,30,255));d.line([(x+1,y),(x+2,y)],fill=(255,236,120,255))
    for x,y in((20,11),(34,13),(25,19),(15,19),(38,23),(21,25),(30,18),(13,24)):
        d.point([(x,y),(x+1,y)],fill=(86,158,62,255));d.point((x+1,y+1),fill=(150,204,100,255))
def gnocchi(d):
    # plump ridged potato dumplings in cream sauce with shaved cheese
    sauce=(250,232,180,255);edge=(232,204,136,255)
    d.ellipse([6,14,42,29],fill=edge);d.ellipse([8,14,40,27],fill=sauce)
    for x,y in((13,12),(21,10),(29,12),(9,17),(17,16),(26,16),(34,17),(13,21),(22,21),(31,21)):
        d.ellipse([x-1,y-1,x+7,y+6],fill=(168,112,48,255));d.ellipse([x,y,x+6,y+5],fill=(240,194,92,255))
        d.line([(x+1,y+1),(x+3,y)],fill=(255,232,150,255))
        for i in(2,4):d.line([(x+i,y+2),(x+i-1,y+4)],fill=(196,140,60,255))
    for x,y in((18,12),(27,11),(15,18),(33,15),(24,20),(20,25),(36,23)):d.line([(x,y),(x+2,y-1)],fill=(255,253,240,255))
def _hotpot(d,toad):
    # wide shallow pot seen from above, ingredients laid out in sections
    iron=(62,56,66,255);rim=(108,100,114,255);soup=(214,120,56,255) if not toad else (132,84,150,255)
    d.rectangle([1,15,5,19],fill=iron);d.rectangle([42,15,46,19],fill=iron)
    d.chord([4,3,43,31],0,180,fill=iron);d.ellipse([4,6,43,27],fill=rim);d.ellipse([6,8,41,25],fill=soup)
    # napa cabbage, left
    for x,y in((8,13),(9,17),(12,20)):
        d.ellipse([x,y-2,x+8,y+3],fill=(178,214,108,255));d.line([(x+2,y+1),(x+7,y-1)],fill=(248,250,224,255),width=2)
    # meat slices, front
    for x in(18,23,28):
        d.ellipse([x,19,x+6,24],fill=(184,72,70,255));d.line([(x+1,21),(x+5,20)],fill=(248,176,168,255))
    # tofu, right
    for x,y in((32,13),(34,18)):
        d.rectangle([x,y,x+5,y+4],fill=(255,252,236,255));d.line([(x,y+4),(x+5,y+4)],fill=(220,206,168,255))
    # mushrooms at the back
    for x,y in((12,7),(21,6),(30,7)):
        if toad:
            d.rectangle([x+2,y+4,x+5,y+9],fill=(250,238,210,255))
            d.chord([x-1,y-1,x+8,y+9],180,360,fill=(214,44,56,255));d.point([(x+1,y+2),(x+4,y),(x+6,y+2)],fill=(255,255,255,255))
        else:
            d.ellipse([x,y,x+8,y+7],fill=(122,70,34,255));d.ellipse([x+1,y,x+7,y+5],fill=(154,92,46,255))
            d.line([(x+2,y+1),(x+6,y+4)],fill=(252,234,192,255));d.line([(x+6,y+1),(x+2,y+4)],fill=(252,234,192,255))
    # leek diagonals and garlic in the middle
    for x,y in((18,15),(22,13),(26,16)):
        d.line([(x,y+2),(x+3,y)],fill=(238,246,200,255),width=2);d.point([(x+3,y),(x+4,y)],fill=(78,152,66,255))
    for x,y in((19,18),(29,13)):d.ellipse([x,y,x+2,y+2],fill=(255,240,200,255))
    for x,y in((17,11),(30,21),(10,23)):d.point([(x,y),(x+1,y)],fill=(255,206,130,255))
def nabe(d): _hotpot(d,False)
