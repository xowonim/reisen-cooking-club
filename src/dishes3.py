def f0(d):
    # trip steak: charred cracked meat on a perilla leaf, a fat dab of doenjang, a little smoke
    leaf=(70,140,60,255);vein=(150,200,100,255)
    d.polygon([(5,22),(9,16),(16,14),(30,13),(40,15),(45,19),(40,21),(43,24),(34,27),(20,28),(10,26)],fill=leaf)
    d.line([(7,22),(43,19)],fill=vein)
    for x in(14,22,30):d.line([(x,21),(x+5,15)],fill=vein);d.line([(x,22),(x+5,27)],fill=vein)
    d.polygon([(10,17),(15,11),(27,10),(33,15),(31,23),(20,26),(12,23)],fill=(34,26,26,255))
    d.polygon([(12,17),(16,13),(26,12),(31,15),(27,19),(15,20)],fill=(62,46,42,255))
    for p in([(15,14),(19,18),(17,21)],[(23,13),(22,16),(27,20),(25,24)],[(28,14),(30,18)]):d.line(p,fill=(190,80,40,255))
    for x,y in((18,15),(25,14),(14,19),(21,22),(29,21)):d.point([(x,y),(x+1,y)],fill=(120,112,112,255))
    d.ellipse([33,16,42,23],fill=(150,92,24,255));d.ellipse([34,15,41,20],fill=(190,128,40,255));d.point([(36,17),(38,18),(37,21)],fill=(232,184,90,255))
    for x in(17,25):d.line([(x,9),(x+2,7),(x,5),(x+2,3)],fill=(150,142,142,255))
def f6(d):
    # curry with whole berries in it: rice on the left, muddy purple roux on the right
    d.ellipse([18,14,42,28],fill=(120,70,48,255));d.ellipse([20,15,40,25],fill=(148,86,52,255))
    d.chord([6,9,24,35],180,360,fill=(255,252,240,255));d.ellipse([6,19,24,26],fill=(255,252,240,255))
    for x,y in((10,14),(15,12),(18,18),(9,20),(14,22)):d.point([(x,y),(x+1,y)],fill=(214,208,190,255))
    for x,y in((25,13),(34,17),(28,21)):
        d.polygon([(x,y+1),(x+6,y+1),(x+3,y+7)],fill=(214,38,56,255));d.line([(x+1,y),(x+5,y)],fill=(84,160,70,255))
        d.point([(x+2,y+3),(x+4,y+3),(x+3,y+5)],fill=(255,214,110,255))
    for x,y in((32,12),(24,20),(37,22),(22,15)):
        d.ellipse([x,y,x+4,y+4],fill=(70,62,140,255));d.point((x+1,y+1),fill=(168,170,230,255))
def f2(d):
    # alulose aglio olio: limp spaghetti adrift in a lake of clear syrupy oil, garlic slices
    d.ellipse([6,13,42,29],fill=(226,180,40,255));d.ellipse([8,14,40,27],fill=(250,212,70,255))
    y1=(255,244,180,255);y2=(176,118,30,255)
    for box,a,b,c in(([13,12,35,25],0,360,y2),([15,11,33,22],0,360,y1),([11,16,29,26],20,300,y1),([20,14,37,25],200,120,y1),([18,9,30,18],120,420,y1),([17,15,31,23],0,360,y2),([21,12,27,19],0,360,y1)):
        d.arc([box[0],box[1]+1,box[2],box[3]+1],a,b,fill=y2);d.arc(box,a,b,fill=y1)
    d.arc([2,18,22,28],40,170,fill=y1);d.arc([27,19,45,30],10,140,fill=y1)
    for x,y in((15,14),(29,12),(24,21),(34,19),(12,21)):
        d.ellipse([x,y,x+4,y+2],fill=(255,250,224,255));d.point([(x+1,y+1),(x+2,y+1)],fill=(226,200,130,255))
    for x,y in((19,17),(31,16),(22,11),(27,24)):d.point((x,y),fill=(200,40,30,255))
    d.line([(9,23),(13,26)],fill=(255,255,240,255));d.line([(36,16),(39,18)],fill=(255,255,240,255))
def hamburg(d):
    # thick browned patty with one piece cut off, showing the juicy inside, demi-glace ladled over
    sa=(104,34,20,255);sh=(160,64,36,255);ed=(84,40,20,255);br=(150,78,34,255);lt=(184,106,48,255)
    d.ellipse([5,18,43,29],fill=sa);d.arc([7,19,41,28],30,100,fill=sh)
    d.ellipse([6,11,33,26],fill=ed);d.ellipse([6,7,33,21],fill=br);d.ellipse([9,8,30,18],fill=lt)
    for x,y in((9,17),(13,20),(19,22),(26,20),(29,16),(11,12),(17,19),(24,18)):d.point([(x,y),(x+1,y)],fill=(98,46,22,255))
    d.polygon([(11,10),(17,7),(25,8),(29,11),(27,15),(24,13),(22,18),(20,13),(16,14),(14,19),(12,14)],fill=sa)
    d.line([(15,9),(21,8)],fill=sh);d.point([(17,9),(18,9),(25,10)],fill=(244,166,120,255))
    # cut wedge
    d.polygon([(30,17),(40,14),(44,21),(34,26)],fill=ed)
    d.polygon([(31,18),(39,16),(42,21),(34,24)],fill=(196,128,92,255))
    for x,y in((34,19),(38,18),(36,22),(39,20),(33,21)):d.point((x,y),fill=(240,196,150,255))
    for x,y in((35,21),(37,20),(40,21)):d.point((x,y),fill=(140,78,52,255))
    d.line([(31,17),(39,15)],fill=br,width=2)
def gnocchi(d):
    # small pale oblong dumplings, each with fork ridges, lying apart in cream sauce
    d.ellipse([6,11,42,29],fill=(236,214,160,255));d.ellipse([8,12,40,27],fill=(255,246,214,255))
    def one(x,y,w,h):
        d.ellipse([x-1,y-1,x+w+1,y+h+2],fill=(166,116,60,255));d.ellipse([x,y,x+w,y+h],fill=(250,218,140,255))
        d.line([(x+2,y+1),(x+w-3,y+1)],fill=(255,242,192,255))
        for i in range(3,w-1,2):d.line([(x+i,y+2),(x+i-1,y+h-1)],fill=(212,164,88,255))
    for a in((12,12,8,5),(23,10,8,5),(31,15,8,5),(8,18,8,5),(19,16,9,6),(28,21,8,5),(14,22,9,5)):one(*a)
    for x,y in((21,14),(30,13),(17,20),(27,18),(37,21),(24,24)):d.point([(x,y),(x+1,y)],fill=(255,255,250,255))
for n,fn in(('fail0',f0),('fail2',f2),('fail6',f6)):mk(n,plate,fn)
D['hamburg']=dish(hamburg);D['gnocchi']=dish(gnocchi)
def f0(d):
    # trip steak: a flat charred steak, doenjang smeared over it, a whole perilla leaf tucked beside
    d.polygon([(2,20),(4,14),(8,12),(10,9),(13,13),(19,14),(18,19),(20,22),(14,23),(12,27),(8,24),(4,25)],fill=(70,140,60,255))
    d.line([(10,11),(10,25)],fill=(170,216,120,255))
    for y in(16,20):d.line([(10,y+2),(5,y-1)],fill=(150,200,100,255));d.line([(10,y+2),(16,y-1)],fill=(150,200,100,255))
    d.polygon([(14,17),(18,12),(28,10),(39,12),(44,17),(42,23),(33,27),(21,27),(15,23)],fill=(30,22,22,255))
    d.polygon([(15,17),(19,12),(28,11),(38,13),(42,17),(38,21),(27,23),(18,21)],fill=(84,52,40,255))
    for x in(19,25,31,37):d.line([(x,13),(x+3,21)],fill=(34,22,20,255),width=2)
    for x in(20,36):d.line([(x,9),(x+2,7),(x,5),(x+2,3)],fill=(160,152,152,255))
    d.ellipse([13,21,23,29],fill=(150,92,24,255));d.ellipse([14,20,22,26],fill=(190,128,40,255))
    d.point([(16,22),(18,23),(17,25)],fill=(232,184,90,255));d.point([(20,24),(15,24)],fill=(120,76,20,255))

def hamburg(d):
    # oval hamburg steak in demi-glace with a sunny-side egg on top
    sa=(112,38,20,255);sh=(176,76,40,255);ed=(92,44,20,255);br=(150,80,34,255);lt=(188,112,48,255)
    d.ellipse([4,17,44,29],fill=sa);d.arc([7,18,41,28],20,100,fill=sh)
    d.ellipse([8,13,40,27],fill=ed);d.ellipse([8,10,40,23],fill=br);d.ellipse([10,11,38,21],fill=lt)
    for x,y in((11,19),(14,21),(33,21),(36,18),(19,23),(28,23)):d.point([(x,y),(x+1,y)],fill=(100,48,22,255))
    d.polygon([(11,15),(16,11),(32,11),(37,15),(35,21),(32,18),(28,22),(20,20),(16,23),(14,18)],fill=sa)
    d.polygon([(13,12),(17,7),(23,8),(29,6),(34,10),(35,15),(30,17),(25,19),(18,17),(13,16)],fill=(255,252,240,255))
    d.line([(15,16),(20,17),(25,18),(30,16),(34,14)],fill=(222,210,190,255))
    d.ellipse([19,7,28,15],fill=(255,170,24,255));d.ellipse([20,8,26,12],fill=(255,204,48,255));d.point([(21,9),(22,9),(21,10)],fill=(255,250,210,255))
for n,fn in(('fail0',f0),):mk(n,plate,fn)
D['hamburg']=dish(hamburg)
def _ramen(d,soup,hi):
    red=(206,46,46,255);dk=(146,28,32,255);rim=(255,238,214,255)
    d.rectangle([17,28,30,30],fill=dk)
    d.chord([4,3,43,30],0,180,fill=red);d.arc([4,3,43,30],15,65,fill=dk,width=3)
    for x in(10,17,24,31):d.line([(x,23),(x+3,23),(x+3,25),(x+1,25)],fill=rim)
    d.ellipse([4,8,43,24],fill=rim);d.ellipse([6,9,41,22],fill=soup);d.arc([8,11,39,21],40,140,fill=hi)
    # nori standing at the back, noodles, chashu, soft egg, scallion
    d.polygon([(28,3),(36,4),(35,15),(27,14)],fill=(28,48,36,255));d.line([(30,5),(29,12)],fill=(70,104,80,255))
    for y in(16,18,20):d.line([(18,y),(22,y-1),(26,y),(30,y-1),(33,y)],fill=(255,226,130,255))
    for x,y in((8,11),(13,9)):
        d.ellipse([x,y,x+10,y+7],fill=(150,82,52,255));d.ellipse([x+1,y+1,x+9,y+6],fill=(214,138,104,255))
        d.arc([x+2,y+2,x+8,y+5],180,360,fill=(250,214,190,255));d.point([(x+4,y+4),(x+6,y+4)],fill=(250,214,190,255))
    d.ellipse([29,12,39,20],fill=(255,252,240,255));d.ellipse([31,14,36,18],fill=(255,164,24,255));d.point((32,15),fill=(255,230,140,255))
    for x,y in((22,12),(24,14),(20,13),(23,10),(26,12),(12,19),(24,21)):
        d.rectangle([x,y,x+1,y+1],fill=(84,164,64,255));d.point((x,y),fill=(196,232,150,255))
for n,soup,hi in(('ramen',(238,214,168,255),(255,240,208,255)),('ramen_shoyu',(140,76,32,255),(188,116,52,255)),
                 ('ramen_miso',(206,128,44,255),(240,172,76,255)),('ramen_shio',(246,226,130,255),(255,246,190,255))):
    mk(n,None,lambda d,s=soup,h=hi:_ramen(d,s,h))
def souffle(d):
    # two tall, jiggly souffle pancakes with powdered sugar
    for x,y in((7,9),(23,11)):
        d.ellipse([x,y+9,x+18,y+17],fill=(214,150,70,255));d.rectangle([x,y+4,x+18,y+13],fill=(255,226,148,255))
        d.ellipse([x,y-2,x+18,y+9],fill=(206,128,52,255));d.ellipse([x+2,y-1,x+16,y+7],fill=(232,164,76,255))
        d.line([(x+2,y+11),(x+4,y+14)],fill=(255,244,196,255),width=2)
    d.rectangle([20,6,25,9],fill=(255,208,70,255));d.line([(20,6),(25,6)],fill=(255,242,160,255))
def _man(d,x,y,body,icing,face,tilt=0):
    d.ellipse([x+3,y,x+11,y+8],fill=body);d.polygon([(x+4,y+7),(x+10,y+7),(x+14,y+9),(x+13,y+12),(x+10,y+11),(x+11,y+17),(x+8,y+18),(x+7,y+15),(x+6,y+18),(x+3,y+17),(x+4,y+11),(x+1,y+12),(x,y+9)],fill=body)
    d.point([(x+5,y+3),(x+9,y+3)],fill=face);d.line([(x+6,y+5),(x+8,y+5)],fill=face)
    d.point([(x+7,y+10),(x+7,y+13),(x+1,y+10),(x+13,y+10),(x+4,y+16),(x+10,y+16)],fill=icing)
def gingerbread(d):
    br=(196,124,58,255);base=d._image
    # each cookie on its own layer so it keeps its own outline
    for x,y in((1,6),(33,6),(17,9)):
        layer=Image.new('RGBA',(48,32));l=ImageDraw.Draw(layer)
        _man(l,x,y,br,(255,255,255,255),(74,46,38,255));l.point([(x+4,y+5),(x+10,y+5)],fill=(240,128,120,255))
        base.alpha_composite(outline(layer))
def cookiefail(d):
    # Reisen's: black, lopsided, one arm snapped off, purple icing leaking
    bk=(52,36,34,255);pu=(148,88,168,255)
    _man(d,8,8,bk,pu,(230,80,70,255))
    d.polygon([(25,14),(31,10),(38,13),(40,19),(36,24),(29,25),(24,20)],fill=(70,48,42,255))
    d.point([(29,15),(34,16)],fill=(230,80,70,255));d.line([(28,20),(30,18),(32,20),(34,18),(36,20)],fill=(230,80,70,255))
    for x,y in((26,23),(33,23),(16,24),(41,22),(6,23)):d.rectangle([x,y,x+2,y+1],fill=bk)
    d.line([(31,11),(31,17)],fill=pu,width=2)
    for x in(16,33):d.line([(x,7),(x+2,5),(x,3)],fill=(150,142,142,255))
def siryu(d):
    # Siryu's animal cookies: bunny, bear and cat with icing faces
    k=(84,52,36,255);w=(255,255,255,255);p=(255,142,160,255)
    # bunny
    b=(250,208,140,255)
    d.ellipse([7,3,11,15],fill=b);d.ellipse([13,3,17,15],fill=b);d.line([(9,6),(9,11)],fill=p);d.line([(15,6),(15,11)],fill=p);d.ellipse([5,11,19,23],fill=b)
    d.point([(9,16),(15,16)],fill=k);d.line([(11,19),(13,19)],fill=k);d.point((12,18),fill=p);d.point([(7,18),(8,18),(16,18),(17,18)],fill=p)
    # bear
    b=(204,134,68,255)
    d.ellipse([28,8,33,13],fill=b);d.ellipse([38,8,43,13],fill=b);d.point([(30,10),(41,10)],fill=p);d.ellipse([28,10,43,24],fill=b)
    d.ellipse([32,17,39,22],fill=(250,224,180,255));d.point([(32,15),(39,15)],fill=k);d.rectangle([35,18,36,19],fill=k);d.point([(30,19),(31,19),(40,19),(41,19)],fill=p)
    # cat in front
    b=(255,232,176,255)
    d.polygon([(17,19),(17,12),(22,16)],fill=b);d.polygon([(31,19),(31,12),(26,16)],fill=b);d.ellipse([16,15,32,28],fill=b)
    d.point([(20,20),(28,20)],fill=k);d.point([(20,21),(28,21)],fill=k);d.point([(23,23),(24,24),(25,23)],fill=k)
    d.point([(18,23),(19,23),(29,23),(30,23)],fill=p);d.line([(22,17),(26,17)],fill=(240,160,70,255))
for n,fn in(('souffle',souffle),('gingerbread',gingerbread),('cookiefail',cookiefail),('siryu',siryu)):mk(n,plate,fn)
