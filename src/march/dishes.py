from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def outline(im,col=K):
    o=im.copy();p=im.load();q=o.load()
    for y in range(32):
        for x in range(48):
            if not p[x,y][3] and any(0<=x+a<48 and 0<=y+b<32 and p[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=col
    return o
def on(im,fn,col):
    l=Image.new('RGBA',(48,32));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l,C(col)))
def bowl(body,shade,dark,hi,rim,rimhi,soup,soup2,pattern):
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.chord([5,4,42,30],0,180,fill=C(body));d.chord([5,4,42,30],10,75,fill=C(shade));d.rectangle([16,30,31,30],fill=C(dark));d.rectangle([17,29,30,29],fill=C(shade))
    d.arc([7,4,40,28],108,160,fill=C(hi))
    pattern(d)
    d.ellipse([4,9,43,23],fill=C(rim));d.arc([4,9,43,23],185,300,fill=C(rimhi))
    d.ellipse([7,10,40,21],fill=C(soup2));d.ellipse([8,12,39,21],fill=C(soup))
    return im
def gold(d):
    for x in(12,19,26,33):d.point([(x,25),(x+1,24),(x+1,26),(x+2,25)],fill=C('f2c858'))
def stripes(d):
    for x,y in((9,22),(13,25),(18,27),(24,27),(30,26),(35,23)):d.line([(x,y),(x+1,y+1)],fill=C('e8c890'))
def waves(d):
    for x in(9,16,23,30):
        d.arc([x,23,x+7,29],180,360,fill=C('ffffff'));d.arc([x+2,25,x+5,28],180,360,fill=C('cfe0ff'))
def tofu(x,y):
    def f(d):
        d.polygon([(x,y+2),(x+4,y),(x+9,y+1),(x+5,y+3)],fill=C('fffdf6'))
        d.polygon([(x,y+2),(x+5,y+3),(x+5,y+7),(x,y+6)],fill=C('f8eed8'));d.polygon([(x+5,y+3),(x+9,y+1),(x+9,y+5),(x+5,y+7)],fill=C('e4d0a8'))
    return f
def wakame(x,y):
    def f(d):
        d.polygon([(x,y+4),(x+1,y+1),(x+3,y+2),(x+5,y),(x+7,y+2),(x+10,y+1),(x+9,y+5),(x+6,y+4),(x+4,y+6),(x+2,y+4)],fill=C('2f6444'))
        d.line([(x+2,y+3),(x+5,y+2),(x+8,y+3)],fill=C('62a268'))
    return f
def sprinkle(im,*pts):   # thin sliced scallion: little slanted slivers, no heavy outline
    d=ImageDraw.Draw(im)
    for n,(x,y) in enumerate(pts):
        dy=1 if n%2 else -1
        d.line([(x,y),(x+1,y),(x+2,y+dy)],fill=C('4f9a30'));d.point((x+1,y-1 if dy<0 else y+1),fill=C('b8e478'))
def leaf(x,y):
    def f(d):
        for a,b in((0,2),(5,0),(5,5)):d.polygon([(x+4,y+4),(x+a,y+b+1),(x+a+1,y+b),(x+a+3,y+b)],fill=C('5aa442'));d.line([(x+4,y+4),(x+a+1,y+b+1)],fill=C('a4d470'))
    return f
def miso():
    im=bowl('b83430','8e2024','6a161c','f07868','2c1c1c','6a4a48','e0a44c','b87a2c',gold)
    ImageDraw.Draw(im).arc([11,13,34,20],20,150,fill=C('f6cc7c'))
    on(im,wakame(8,9),'18321c');on(im,wakame(28,8),'18321c')
    on(im,tofu(17,6),'a87c40');on(im,tofu(10,13),'a87c40');on(im,tofu(27,13),'a87c40')
    sprinkle(im,(23,15),(33,13),(22,19),(14,12),(19,18))
    return outline(im)
def tonjiru():
    im=bowl('9c6440','74442a','52301e','d09868','4a2c1e','8a5c40','d08c3c','9c6024',stripes)
    def pork(x,y):
        def f(d):
            d.polygon([(x,y+4),(x+2,y+1),(x+5,y+2),(x+8,y),(x+11,y+2),(x+10,y+5),(x+7,y+4),(x+4,y+7),(x+1,y+6)],fill=C('e0a080'))
            d.line([(x+1,y+4),(x+3,y+3),(x+5,y+4),(x+8,y+2),(x+10,y+3)],fill=C('fce4d0'));d.point([(x+3,y+5),(x+8,y+4)],fill=C('b86c54'))
        return f
    def carrot(x,y):
        def f(d):d.chord([x,y-4,x+8,y+5],0,180,fill=C('f47c28'));d.line([(x+1,y+1),(x+7,y+1)],fill=C('ffb058'));d.point([(x+4,y+3),(x+3,y+2),(x+5,y+2)],fill=C('ffc878'))
        return f
    def daikon(x,y):
        def f(d):d.chord([x,y-5,x+9,y+5],0,180,fill=C('faf0d4'));d.line([(x+1,y+1),(x+8,y+1)],fill=C('fffdf0'));d.arc([x+2,y-3,x+7,y+3],30,150,fill=C('e0cc9c'))
        return f
    def gobo(x,y):
        def f(d):d.ellipse([x,y,x+5,y+4],fill=C('8a5c38'));d.ellipse([x+1,y+1,x+4,y+3],fill=C('e8cc98'))
        return f
    on(im,daikon(12,10),'a8803c');on(im,carrot(26,9),'a8440c');on(im,pork(17,7),'8c4830')
    on(im,pork(9,13),'8c4830');on(im,carrot(18,17),'a8440c');on(im,pork(25,13),'8c4830');on(im,gobo(34,13),'4c301c');on(im,daikon(31,18),'a8803c')
    sprinkle(im,(22,13),(16,11),(28,17),(26,7),(15,19),(33,18))
    return outline(im)
def sumashi():
    im=bowl('3c2e36','281e26','1a121a','7c6874','221820','6c5868','f4da84','d0ac50',gold)
    d=ImageDraw.Draw(im);d.arc([11,13,35,20],20,160,fill=C('fff0b8'));d.arc([14,12,26,17],190,290,fill=C('fff8d8'))
    def flower(x,y):
        def f(g):
            for a,b in((3,0),(0,2),(6,2),(1,5),(5,5)):g.ellipse([x+a,y+b,x+a+4,y+b+4],fill=C('ffaabc'))
            g.ellipse([x+3,y+3,x+7,y+6],fill=C('ffe0e6'));g.point([(x+5,y+4),(x+5,y+5)],fill=C('f4b830'))
        return f
    def kama(x,y):
        def f(g):
            g.chord([x,y,x+11,y+11],180,360,fill=C('fffaf4'));g.rectangle([x,y+5,x+11,y+6],fill=C('f4e4d0'))
            g.arc([x,y,x+11,y+11],180,360,fill=C('f47c94'));g.arc([x+1,y+1,x+10,y+10],185,355,fill=C('f47c94'))
        return f
    def yuzu(g):g.line([(19,19),(22,17),(26,18)],fill=C('ffd020'),width=2)
    on(im,flower(12,8),'b85068');on(im,kama(25,9),'a4645c');on(im,leaf(22,6),'2c5c20');on(im,yuzu,'b08418')
    return outline(im)
def ushio():
    im=bowl('4c74bc','345490','243c6c','9cc0f4','e8f0fc','ffffff','dcece4','aac8c4',waves)
    d=ImageDraw.Draw(im);d.arc([11,13,35,20],20,160,fill=C('ffffff'))
    def clam(x,y):
        def f(g):
            g.chord([x,y,x+13,y+13],180,360,fill=C('d8b890'))
            for a in(2,5,8,11):g.line([(x+6,y+6),(x+a,y+2 if a in(5,8) else y+4)],fill=C('a07c64'))
            g.arc([x,y,x+13,y+13],180,280,fill=C('f4e0c0'))
            g.chord([x,y+1,x+13,y+11],0,180,fill=C('a88470'));g.ellipse([x+2,y+6,x+11,y+9],fill=C('ffd8a8'));g.line([(x+4,y+7),(x+7,y+7)],fill=C('fff0d8'));g.point([(x+8,y+8),(x+9,y+8)],fill=C('f09060'))
        return f
    on(im,clam(9,8),'6c4c3c');on(im,clam(26,9),'6c4c3c');on(im,clam(17,11),'6c4c3c');on(im,leaf(21,5),'2c5c20')
    sprinkle(im,(12,18),(33,18),(22,20),(16,19))
    return outline(im)
def tomato():
    im=bowl('b83430','8e2024','6a161c','f07868','2c1c1c','6a4a48','a82c30','78182c',gold)
    def tom(g):
        g.ellipse([17,5,31,18],fill=C('e83c30'));g.arc([17,5,31,18],30,140,fill=C('b01c24'));g.arc([19,7,29,16],190,260,fill=C('ffb0a0'))
    def stem(g):
        g.polygon([(24,7),(19,5),(22,9),(21,12),(24,9),(27,11),(27,8),(30,6),(25,6),(24,3)],fill=C('4a903c'))
    def pink(x,y):
        def f(g):
            g.polygon([(x,y+2),(x+4,y),(x+8,y+1),(x+5,y+3)],fill=C('ffd8d0'));g.polygon([(x,y+2),(x+5,y+3),(x+5,y+6),(x,y+5)],fill=C('f4a8a0'));g.polygon([(x+5,y+3),(x+8,y+1),(x+8,y+4),(x+5,y+6)],fill=C('d87874'))
        return f
    on(im,wakame(8,11),'18321c');on(im,tom,'6c1018');on(im,stem,'244c1c');on(im,pink(30,12),'8c3438');on(im,pink(12,15),'8c3438')
    d=ImageDraw.Draw(im)
    for x,y,r in((25,18,2),(30,19,1),(35,16,1),(21,19,1)):d.ellipse([x-r,y-r,x+r,y+r],fill=C('d85458'),outline=C('f4a0a0'))
    d.point([(23,1),(36,8),(36,7),(12,7),(12,6),(37,6),(13,5)],fill=C('9c6ca8'))
    return outline(im)
D=[('miso_soup','미소시루',miso),('tonjiru','돈지루',tonjiru),('sumashi','스마시지루',sumashi),('ushio','우시오지루',ushio),('tomato_shiru','토마토시루',tomato)]
c=Image.new('RGBA',(320*5,280),(255,240,200,255));d=ImageDraw.Draw(c);f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',28,index=1)
for n,(k,name,fn) in enumerate(D):
    im=fn();im.save(f'march/{k}.png');c.alpha_composite(im.resize((288,192),0),(n*320+16,16));d.text((n*320+160,240),name,font=f,fill=K,anchor='mm')
c.save('march/dishes.png')
