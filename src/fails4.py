def f1(d):
    # blueberry fried rice: the same grainy rice, stained purple around whole and burst berries
    import random
    r=random.Random(11)
    heap=[(6,23),(8,18),(12,13),(17,9),(21,7),(27,7),(32,10),(37,14),(41,19),(42,23),(37,26),(28,27),(18,27),(10,26)]
    m=Image.new('1',(48,32));ImageDraw.Draw(m).polygon(heap,fill=1)
    pts=[(x,y) for y in range(32) for x in range(48) if m.getpixel((x,y))]
    for x,y in pts:d.point((x,y),fill=r.choice([(255,236,168,255),(248,212,116,255),(248,212,116,255),(226,178,86,255)]))
    spots=((14,14),(27,11),(36,19),(12,21),(21,19),(30,22))
    for x,y in pts:
        if any((x-a)**2+((y-b)*1.4)**2<20 for a,b in spots) and r.random()<.75:d.point((x,y),fill=r.choice([(150,104,180,255),(128,84,160,255),(178,132,196,255)]))
    for x,y in((12,12),(25,8),(34,17),(10,20),(19,17),(28,20),(20,11),(38,22),(23,23)):
        d.ellipse([x,y,x+5,y+5],fill=(44,40,96,255));d.ellipse([x,y,x+4,y+4],fill=(76,80,164,255))
        d.point([(x+1,y+1),(x+2,y+1)],fill=(180,190,244,255));d.point((x+3,y+3),fill=(44,40,96,255))
def f4(d):
    # Reisen's mushroom hot pot: boiling purple broth, toadstools bobbing, green fumes
    iron=(62,56,66,255);rim=(108,100,114,255);soup=(118,60,140,255)
    d.rectangle([1,17,5,21],fill=iron);d.rectangle([42,17,46,21],fill=iron)
    d.chord([4,5,43,31],0,180,fill=iron);d.ellipse([4,9,43,28],fill=rim);d.ellipse([6,11,41,26],fill=soup)
    for x,y,r in((9,18,2),(36,16,2),(33,22,1),(13,14,1),(27,24,2),(17,23,1)):
        d.ellipse([x-r,y-r,x+r,y+r],fill=(170,110,196,255));d.point((x-r+1,y-r+1),fill=(232,200,244,255))
    def toad(x,y,w,cap):
        d.rectangle([x+w//2-2,y+w//2-1,x+w//2+2,y+w//2+6],fill=(250,238,210,255))
        d.chord([x,y,x+w,y+w],180,360,fill=cap);d.line([(x,y+w//2),(x+w,y+w//2)],fill=(140,30,50,255))
        for a,b in((w//4,w//3),(w//2,w//8),(w*3//4,w//3)):d.rectangle([x+a,y+b,x+a+1,y+b],fill=(255,255,255,255))
    toad(8,11,13,(206,40,60,255));toad(28,12,12,(206,40,60,255));toad(17,7,15,(228,54,62,255))
    d.line([(9,9),(11,7),(9,5),(11,3)],fill=(120,180,70,255));d.line([(38,10),(36,8),(38,6),(36,4)],fill=(120,180,70,255))
    for x,y in((15,22),(31,21)):d.line([(x,y),(x+5,y+1)],fill=(150,200,90,255),width=2)
mk('fail1',plate,f1);mk('fail4',None,f4)
def _kori(d):
    # as in the user's picture: white porcelain bowl with a red rim line, blue waves and 氷; soy soaking down from the top
    base=d._image
    def shade(fill,mask):
        m=Image.new('L',(48,32),0);mask(ImageDraw.Draw(m));l=Image.new('RGBA',(48,32))
        for y in range(32):
            for x in range(48):
                if m.getpixel((x,y)):l.putpixel((x,y),fill(x,y))
        return l
    stops=((2,(34,18,16)),(6,(62,38,32)),(9,(116,92,86)),(12,(182,168,164)),(15,(232,228,228)),(18,(255,255,255)))
    def soy(x,y):
        v=y+(abs(x-24)*.35)+(0,.9,-.6,.4)[(x*3+y)%4]
        for (a,ca),(b,cb) in zip(stops,stops[1:]):
            if v<=b:
                t=max(0,(v-a)/(b-a));t=round(t*2)/2
                return tuple(round(p+(q-p)*t) for p,q in zip(ca,cb))+(255,)
        return (255,255,255,255)
    ice=shade(soy,lambda g:g.polygon([(12,19),(13,15),(12,13),(15,11),(15,8),(18,7),(19,3),(22,3),(24,1),(27,3),(29,5),(31,8),(33,10),(33,13),(36,15),(35,19)],fill=255))
    base.alpha_composite(outline(ice))
    bowl=Image.new('RGBA',(48,32));g=ImageDraw.Draw(bowl)
    W_=(255,255,255,255);red=(214,66,54,255);blue=(58,84,170,255);pale=(148,180,228,255)
    g.rectangle([18,28,30,30],fill=(230,234,242,255))
    g.chord([8,7,40,29],0,180,fill=W_);g.rectangle([8,17,40,18],fill=W_)
    g.line([(8,19),(40,19)],fill=red)
    w=(0,0,1,2,2,2,1,0)
    for x in range(10,39):
        g.point((x,22+w[x%8]),fill=pale)
        for y in(24+w[x%8],25+w[x%8]):
            if bowl.getpixel((x,y))[3]:g.point((x,y),fill=blue)
    g.rectangle([19,20,29,27],fill=W_)
    kanji=["#...#....",".#..#..#.","....#.#..","###.##...","..#.#.#..","..#.#..#.",".#..#...#","#..##...."]
    for j,row in enumerate(kanji):
        for i,c in enumerate(row):
            if c=='#':g.point((20+i,20+j),fill=(206,36,40,255))
    base.alpha_composite(outline(bowl))
    d._image=base
def _mk_kori():
    im,d=new(48,32);d._image=im;_kori(d);D['fail7']=im
_mk_kori()

