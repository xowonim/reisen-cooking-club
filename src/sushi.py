from PIL import Image,ImageDraw
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def outline(im):
    a=im.load();o=im.copy();p=o.load();w,h=im.size
    for y in range(h):
        for x in range(w):
            if not a[x,y][3] and any(0<=x+i<w and 0<=y+j<h and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def sprite(rows,pal):
    im=Image.new('RGBA',(len(rows[0])+2,len(rows)+2))
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.':im.putpixel((i+1,j+1),C(pal[ch]))
    return outline(im)
RICE=['.rrrrrrrrr.','rrsrrrrsrrr','.sssssssss.']
P={'r':'fffdf6','s':'e2d6c2','n':'243a2c','a':None}
def nigiri(kind):
    top={'salmon':(['...aaaaaaa..','.aawaaawaaa.','aawaaawaaawa','abbwbbbwbbba'],'ff8a52','ffd8c0','e8642c'),
         'tuna':  (['...aaaaaaa..','.aawwaaaaaa.','aaaaaaaaaaaa','abbbbbbbbbba'],'d8303c','f4808c','a81828'),
         'shrimp':(['t..aaaaaaa..','tt.awwaawwa.','.ttwwaawwaaa','ttbwbbbwbbba'],'ff7444','fff4ea','e05430'),
         'egg':   (['.wwwwnnwwww.','aaaaannaaaaa','aaaaannaaaaa','bbbbbnnbbbbb'],'ffd43c','fff098','eaa818')}[kind]
    rows,a,w,b=top
    pal=dict(a=a,w=w,b=b,n='243a2c',t='e0301c',r='fffdf6',s='e2d6c2')
    return sprite(rows+['.'+r for r in RICE],pal)
# nigiri lying at a slant: a plump slice draped over the rice
NG=['......tttt.','....ttttttt','...tttttttt','..ttttttttd','.ttttttttdd','ttttttttddr','tttttttddrr','dttttddrrr.','.ddddrrrrs.','..rrrrrss..','...ssss....']
def piece(kind):
    base,hi,lo={'toro':('f0707c','ffd0d4','c84458'),'tuna':('c81c34','ec6470','8c1024'),'salmon':('ff8848','ffd4b4','dc5c28'),
                'shrimp':('ff7c4c','fff2e6','d8502c'),'white':('f8ece2','ffffff','d4b4ac'),'egg':('ffcc30','fff0a0','d89410')}[kind]
    im=Image.new('RGBA',(13,13))
    for j,row in enumerate(NG):
        for i,ch in enumerate(row):
            if ch=='.':continue
            col={'t':base,'d':lo,'r':'fffdf6','s':'ddd0bc'}[ch]
            if ch=='t':
                if (i,j) in((7,1),(8,1),(6,2),(5,3)):col=hi                      # gloss
                elif kind=='toro' and (i*2+j*3)%7==0:col=hi
                elif kind=='salmon' and (i+j)%4==0 and j>2:col=hi
                elif kind=='shrimp' and (i-j)%4==0:col=hi
                elif kind=='white' and (i+j)%5==0:col='ecc8c0'
            if kind=='egg' and ch in'td' and j-int((i-5)*.5+100.5)+100 in(4,5):col='1c3424'            # nori band
            im.putpixel((i+1,j+1),C(col))
    return outline(im)
def sushi():
    im=Image.new('RGBA',(48,32))
    l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)          # black lacquer tray with a gold rim
    d.polygon([(5,13),(42,13),(46,27),(1,27)],fill=C('2a2228'));d.rectangle([1,28,46,29],fill=C('171216'))
    d.line([(1,27),(46,27)],fill=C('e8c060'));d.line([(5,13),(42,13)],fill=C('a8843c'))
    d.line([(8,16),(14,16)],fill=C('4a3c46'));d.line([(31,25),(40,25)],fill=C('4a3c46'))
    im.alpha_composite(outline(l))
    l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)          # shiso leaf behind
    d.polygon([(2,19),(3,11),(6,13),(8,8),(11,13),(14,11),(13,19),(7,22)],fill=C('3c9044'));d.line([(7,21),(8,10)],fill=C('8ccc68'))
    im.alpha_composite(outline(l))
    for i,kind in enumerate(('toro','salmon','egg','shrimp','white')):
        x=1+i*8;y=10
        if kind=='shrimp':
            t=Image.new('RGBA',(48,32));d=ImageDraw.Draw(t);d.polygon([(x+9,y+1),(x+10,y-2),(x+11,y),(x+13,y-2),(x+12,y+2)],fill=C('e0341c'));im.alpha_composite(outline(t))
        im.alpha_composite(piece(kind),(x,y))
    l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)          # wasabi and ginger at the front
    d.polygon([(38,26),(40,22),(43,23),(44,26)],fill=C('98d058'));d.point((41,23),fill=C('e0fcb8'))
    d.polygon([(3,26),(5,22),(8,24),(10,23),(11,26)],fill=C('ffb0c0'));d.line([(5,24),(8,26)],fill=C('ffe0e6'))
    im.alpha_composite(outline(l))
    for x,y in((13,13),(15,12)):im.putpixel((x,y),C('ffe478'))   # gold leaf on the fatty tuna
    return im
def fil(base,hi,line,lo,skin=None):   # the same cut as the salmon icon
    rows=['.........aa...','....aaaaaaaaaa','...ahaalaalaaa','..ahaalaalaala','.alaalaalaalaa','aalaalaalaaaa.','aaalaalaaaaa..','aaaalaaaaaa...','dddddddddd....','.ddddddddd....']
    im=Image.new('RGBA',(18,18))
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch=='.':continue
            col={'a':base,'h':hi,'l':line,'d':lo}[ch]
            if skin and ch=='d':col=skin
            im.putpixel((i+2,j+3),C(col))
    return outline(im)
def a1():return fil('c8203c','f07c88','e86878','8c1028')
def tuna():
    a=a1();o=Image.new('RGBA',(18,18));p=a.load()
    body=Image.new('RGBA',(18,18));b=body.load()
    for y in range(18):
        for x in range(18):
            if p[x,y][3] and p[x,y]!=K:b[x,y]=p[x,y]
    side=Image.new('RGBA',(18,18))
    for dy in(1,):
        for y in range(18-dy):
            for x in range(18):
                if b[x,y][3]:side.putpixel((x,y+dy),C('8c1028'))
    side.alpha_composite(body);return outline(side)

def tray():
    im=Image.new('RGBA',(48,32))
    l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
    d.polygon([(5,13),(42,13),(46,27),(1,27)],fill=C('2a2228'));d.rectangle([1,28,46,29],fill=C('171216'))
    d.line([(1,27),(46,27)],fill=C('e8c060'));d.line([(5,13),(42,13)],fill=C('a8843c'));d.line([(31,25),(40,25)],fill=C('4a3c46'))
    im.alpha_composite(outline(l));return im
def garnish(im):
    l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
    d.polygon([(38,26),(40,22),(43,23),(44,26)],fill=C('98d058'));d.point((41,23),fill=C('e0fcb8'))
    d.polygon([(3,26),(5,22),(8,24),(10,23),(11,26)],fill=C('ffb0c0'));d.line([(5,24),(8,26)],fill=C('ffe0e6'))
    im.alpha_composite(outline(l));return im
def row(kind):
    im=tray()
    for i in range(5):
        x=1+i*8;y=10
        if kind=='shrimp':
            t=Image.new('RGBA',(48,32));d=ImageDraw.Draw(t);d.polygon([(x+9,y+1),(x+10,y-2),(x+11,y),(x+13,y-2),(x+12,y+2)],fill=C('e0341c'));im.alpha_composite(outline(t))
        p=piece(kind)
        def put(pts,c):
            for a,b in pts:
                if p.getpixel((a,b))[3] and p.getpixel((a,b))!=K:p.putpixel((a,b),C(c))
        if kind=='salmon':   # thin onion slivers draped over the fish
            put([(5,5),(6,4),(7,4),(8,4),(9,3)],'fffaf0');put([(4,7),(5,6),(6,6),(7,7)],'ecdcf0')
        if kind=='tuna':     # chopped green onion heaped in the middle
            put([(5,5),(7,4),(6,6),(8,5)],'58b848');put([(6,4),(7,6),(5,6),(9,3)],'b8ec80')
        if kind=='shrimp':   # seared mayo
            put([(3,6),(4,5),(5,6),(6,5),(6,4),(7,3),(8,4),(9,3)],'fff0b4');put([(4,5),(8,4)],'d89030')
        im.alpha_composite(p,(x,y))
    return garnish(im)
def egg():          # thick rolled omelette, layered
    im=tray()
    for x in(4,17,30):
        l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
        d.rounded_rectangle([x+1,19,x+11,24],2,fill=C('fffdf6'));d.line([(x+2,24),(x+10,24)],fill=C('ddd0bc'));im.alpha_composite(outline(l))
        l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
        d.polygon([(x,13),(x+3,10),(x+13,10),(x+10,13)],fill=C('ffe478'));d.rectangle([x,13,x+10,19],fill=C('ffcc30'))
        d.polygon([(x+11,13),(x+13,11),(x+13,17),(x+11,19)],fill=C('e8a818'))
        for yy in(15,17):d.line([(x+1,yy),(x+9,yy)],fill=C('ffe890'))
        d.line([(x+4,11),(x+9,11)],fill=C('e8a030'))
        d.rectangle([x+4,10,x+6,19],fill=C('1c3424'));d.line([(x+4,10),(x+4,19)],fill=C('2c5438'))
        im.alpha_composite(outline(l))
    return garnish(im)
def futomaki():
    im=tray()
    for x,y in((3,11),(17,10),(31,11),(10,17),(24,17)):
        l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
        d.ellipse([x,y+2,x+12,y+11],fill=C('14261a'));d.ellipse([x,y,x+12,y+9],fill=C('2c4c34'))
        d.ellipse([x+1,y+1,x+11,y+8],fill=C('fffdf6'))
        d.rectangle([x+3,y+3,x+5,y+4],fill=C('ffcc30'));d.rectangle([x+6,y+2,x+8,y+4],fill=C('ff8848'))
        d.rectangle([x+3,y+5,x+5,y+6],fill=C('50a848'));d.rectangle([x+6,y+5,x+7,y+6],fill=C('d42c44'));d.rectangle([x+8,y+5,x+9,y+6],fill=C('ffe020'))
        im.alpha_composite(outline(l))
    return im

def egg2():       # fluffy tamago draped thick over the rice, nori belt around both
    im=tray()
    for i in range(5):
        x=1+i*8;y=8
        l=Image.new('RGBA',(48,32));px=l.load()
        top=['......yyyy.','....yyyyyyy','...yyyyyyyy','..yyyyyyyyd','.yyyyyyyydd','yyyyyyyyddd','yyyyyyydddd','ddddyyddd..','mmmddddd...','.mmmmdrrr..','..rrrrrss..','...ssss....']
        for j,r in enumerate(top):
            for a,ch in enumerate(r):
                if ch=='.':continue
                col={'y':'ffd238','d':'eaa41c','m':'ffe47c','r':'fffdf6','s':'ddd0bc'}[ch]
                if ch=='y' and (a,j) in((7,1),(8,1),(6,2),(5,3),(4,4)):col='fff6bc'
                if ch=='y' and (a,j) in((8,3),(9,2),(3,6),(4,6),(2,6)):col='f0a830'   # browned spots
                k=j-int((a-6)*.5+100.5)+100
                if k in(5,6) and ch not in's':col='2c5438' if k==5 else '1c3424'
                px[x+a+1,y+j+1]=C(col)
        im.alpha_composite(outline(l))
    return garnish(im)
def futo2():      # huge seafood rolls, filling heaped out of the top
    im=tray()
    def add(fn):
        l=Image.new('RGBA',(48,32));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
    for x,y in((1,13),(32,13),(16,15)):
        add(lambda d:(d.ellipse([x,y+5,x+14,y+13],fill=C('14241a')),d.rectangle([x,y+3,x+14,y+9],fill=C('1e3626')),d.line([(x+3,y+7),(x+3,y+11)],fill=C('3c5c44'))))
        add(lambda d:(d.ellipse([x,y-1,x+14,y+7],fill=C('fffdf6')),[d.point(p,fill=C('ff7a20')) for p in((x+1,y+2),(x+2,y+5),(x+5,y+6),(x+9,y+6),(x+12,y+5),(x+13,y+2),(x+4,y),(x+10,y))]))
        add(lambda d:d.polygon([(x+9,y),(x+9,y-6),(x+11,y-4),(x+13,y-6),(x+12,y+1)],fill=C('e0341c')))   # prawn tail
        add(lambda d:(d.rectangle([x+3,y-3,x+6,y+2],fill=C('d42c44')),d.line([(x+3,y-3),(x+6,y-3)],fill=C('ff7888'))))
        add(lambda d:(d.rectangle([x+8,y-1,x+11,y+3],fill=C('ffcc30')),d.line([(x+8,y-1),(x+11,y-1)],fill=C('fff0a0'))))
        add(lambda d:(d.rectangle([x+5,y+1,x+8,y+4],fill=C('ff8848')),d.line([(x+5,y+3),(x+7,y+1)],fill=C('ffd4b4'))))
        add(lambda d:(d.rectangle([x+2,y+2,x+4,y+4],fill=C('b8ec80')),d.line([(x+2,y+2),(x+4,y+2)],fill=C('388838'))))
    return im
