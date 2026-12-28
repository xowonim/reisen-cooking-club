exec(open('choco3.py').read().split("def dark():")[0])
RICE=[C(x) for x in('ffffff','fbf8ee','e2ddcc','bcb4a0')]
NORI=[C(x) for x in('5a7860','34503e','22382c','14241c')]
UME=[C(x) for x in('f89088','e04c58','b02c3c','78182a')]
TAKU=[C(x) for x in('fff0a0','ffd458','eca830','b87820')]
ONI=[".......KKKKK.......",
     "......KwwwwwK......",
     ".....KwwwwwwwK.....",
     "....KwwwwwwwwsK....",
     "...KwwwwwwwwwwsK...",
     "...KwwwwwwwwwwsK...",
     "..KwwwwwwwwwwwwsK..",
     ".KwwwwwwwwwwwwwssK.",
     ".KwwwwKKKKKKKwwssK.",
     "KwwwwwKGnnnnKwwsssK",
     "KwwwwwKGnnnnKwwsssK",
     "KwwwwwKnnnnnKwssssK",
     "KswwwwKnnnnnKssssdK",
     ".KsssdKnnnnnKddddK.",
     "..KKKKKKKKKKKKKKK.."]
def onigiri():
    im=plate();p=im.load()
    pal={'w':C('fffdf4'),'s':C('efe6d0'),'d':C('dccfb2'),'n':C('254432'),'G':C('4c7a58'),'K':K}
    for ox,oy in((14,2),(4,12),(25,12)):
        for j,row in enumerate(ONI):
            for i,c in enumerate(row):
                if c!='.':p[ox+i,oy+j]=pal[c]
        for a,b in((8,4),(5,8),(12,6)):p[ox+a,oy+b]=pal['s']
    return im
# a whole moulded bar, half out of its wrapper
def bar(tone,wrap,band):
    im=blank()
    def P(u,v):
        l,b,f=(5,17),(27,5),(19,25)
        return (round(l[0]+(b[0]-l[0])*u+(f[0]-l[0])*v),round(l[1]+(b[1]-l[1])*u+(f[1]-l[1])*v))
    def poly(u0,u1,v0,v1):return [P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)]
    def side(q,t,tn):
        solid(im,lambda d:d.polygon([q[0],q[1],q[2],(q[2][0],q[2][1]+t),(q[3][0],q[3][1]+t),(q[0][0],q[0][1]+t)],fill=255),[tn[2],tn[2],tn[3],tn[3]],lambda d,m:d.line([q[3],(q[3][0],q[3][1]+t)],fill=tn[3]),1)
    def sq(d,m):
        for i in range(2):
            for j in range(2):
                q=poly(i*.32+.05,i*.32+.29,j*.5+.09,j*.5+.41)
                d.polygon(q,fill=tone[1]);d.line([q[3],q[0],q[1]],fill=tone[0]);d.line([q[1],q[2],q[3]],fill=tone[3])
    q=poly(0,.72,0,1);side(q,3,tone)
    solid(im,lambda d:d.polygon(q,fill=255),[tone[0],tone[1],tone[1],tone[3]],sq,1)
    w=poly(.62,1.12,-.04,1.04);side(w,4,wrap)
    def label(d,m):
        d.polygon(poly(.80,.94,-.04,1.04),fill=band)
    solid(im,lambda d:d.polygon(w,fill=255),[wrap[0],wrap[1],wrap[1],wrap[3]],label,1)
    silver=[C(x) for x in('ffffff','e4e8f4','bcc2d8','8c92ac')]
    a,b,c,e=P(.62,-.04),P(.62,1.04),P(.55,.82),P(.66,.64)
    z=[a,P(.66,.16),P(.56,.32),P(.66,.48),P(.56,.66),P(.66,.84),b,P(.70,1.04),P(.70,-.04)]
    solid(im,lambda d:d.polygon(z,fill=255),silver,None,1)
    return im
BASIC=[C(x) for x in('c08460','96583c','74402c','52281c')]
MT=[C(x) for x in('d8ec9c','a8c864','80a44c','587830')]
RW=[C(x) for x in('ff98a0','ee5c70','c03c54','882438')]
BW=[C(x) for x in('d0ecff','9cd0f4','70a8d8','4878ac')]
CW=[C(x) for x in('fffaec','fbe8c0','e8ca94','c8a068')]
NW=[C(x) for x in('7884b0','4c5888','384270','242c50')]
def bare(f):
    a=f();box=a.getbbox();c=blank();c.alpha_composite(a.crop(box),((48-box[2]+box[0])//2,(32-box[3]+box[1])//2));return c
DISH={'chocobar':lambda:bar(BASIC,RW,C('fff0d0')),'chocomilk':lambda:bar(MILK,BW,C('ffffff')),
      'chocomatcha':lambda:bar(MT,CW,C('80a44c')),'chocodark':lambda:bar(DARK,NW,C('f2c66a')),'onigiri':onigiri}
for k,f in DISH.items():(f() if k=='onigiri' else bare(f)).save(f'new_{k}.png')
# ingredients
def icon():return Image.new('RGBA',(18,18))
def line_(im):
    p=im.load();o=im.copy();q=o.load()
    for y in range(18):
        for x in range(18):
            if not p[x,y][3] and any(0<=x+a<18 and 0<=y+b<18 and p[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=K
    return o
def pix(rows,pal,path):
    im=icon();p=im.load()
    top=(18-len(rows))//2
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c!='.':p[i,top+j]=K if c=='K' else C(pal[c])
    im.save(path)
# just the pickled plum: squat, lumpy, puckered all over
pix(["..................",
     "......KKK.KKK.....",
     "....KKrLrKrrrKK...",
     "...KrLLrrdrrLrrK..",
     "..KrLrrddrrrddrrK.",
     ".KrLrddrrrLrrrdrK.",
     ".KrrrrrrLddrrrrDK.",
     "KrLrddrrrrrrLddrDK",
     "KrrdrrrLrrrddrrrDK",
     ".KrrrrddrrrrrrDDK.",
     ".KDrrrrrrLddrrDK..",
     "..KDDrdrrrrrdDDK..",
     "...KKDDDDDDDDKK...",
     ".....KKKKKKKK....."],{'r':'b83a4a','L':'e4808a','d':'7a1e32','D':'922a40'},'ing_umeboshi.png')
# silicone spatula with chocolate still on it
def ladle():
    S=16;W_=18*S
    def layer(fn):
        m=Image.new('L',(W_,W_));fn(ImageDraw.Draw(m));return m.rotate(-40,center=(9*S,9*S),resample=Image.BICUBIC).resize((18,18),Image.LANCZOS).load()
    def head(g):g.rounded_rectangle([4.5*S,0,13.5*S,9.5*S],2*S,fill=255);g.rectangle([4.5*S,3*S,8*S,9.5*S],fill=255)
    h=layer(head)
    st=layer(lambda g:g.rectangle([7.6*S,9*S,10.4*S,18.5*S],fill=255))
    ch=layer(lambda g:(g.rectangle([0,0,W_,4.6*S],fill=255),g.ellipse([5*S,3*S,8.6*S,7*S],fill=255),g.ellipse([9.5*S,2.6*S,12.5*S,6*S],fill=255)))
    im=icon();p=im.load()
    on=lambda m,x,y:0<x<17 and 0<y<17 and m[x,y]>120
    for y in range(18):
        for x in range(18):
            if on(h,x,y):
                choc=ch[x,y]>120
                edge=not on(h,x+1,y+1)
                p[x,y]=C(('4a2416' if edge else '7a4230') if choc else ('c85068' if edge else 'f0788c'))
            elif on(st,x,y):p[x,y]=C('b88444' if not on(st,x+1,y+1) else 'e8c07c')
    for q in((9,3),(10,3),(8,4)):
        if p[q][3]:p[q]=C('b47860')
    line_(im).save('ing_ladle.png')
ladle()
# cacao mass: a heap of the flat round buttons it is sold as
def coins():
    im=icon()
    for x,y in((1,9),(8,10),(7,5),(2,3),(4,7)):
        l=icon();g=ImageDraw.Draw(l)
        g.ellipse([x,y+2,x+8,y+6],fill=C('3a1a10'));g.rectangle([x,y+2,x+8,y+4],fill=C('3a1a10'))
        g.ellipse([x,y,x+8,y+4],fill=C('87503c'));g.line([(x+2,y+1),(x+4,y+1)],fill=C('c08a72'))
        im.alpha_composite(line_(l))
    im.save('ing_cacaomass.png')
coins()
# a tea tin with a heap of matcha and its bamboo scoop
TIN=["...KKKKKKKK.......",
     "..KYYYYYYYYK......",
     "..KyyyyyyyyK......",
     "..KKKKKKKKKK......",
     "..KgGggggggK......",
     "..KgGggggggK......",
     "..KwwwwwwwwK......",
     "..KwwwmmwwwK....bK",
     "..KwwmmmwKKKK..bbK",
     "..KwwwwwKMMmmKKbK.",
     "..KgGgggKMmmmmbK..",
     "..KgGggKMmmmmbmmK.",
     "..KGGGGKmmmmmmmmnK",
     "...KKKKKKKKKKKKKK."]
MC={'Y':'f2c66a','y':'c89440','g':'3e7a3c','G':'68a458','w':'fbf4dc','m':'90bc40','M':'bcdc68','n':'6c9430','b':'d8ac6c'}
pix(TIN,MC,'ing_matcha.png')
pix(TIN,{**MC,'g':'6a3826','G':'8a4e34','m':'8a5038','M':'b07050','n':'623424'},'ing_cacaopowder_new.png')
c=Image.new('RGBA',(48*5*6,32*6+20*6),(255,240,200,255))
for n,k in enumerate(['onigiri','chocobar','chocomilk','chocomatcha','chocodark']):c.alpha_composite(Image.open(f'new_{k}.png').resize((288,192),0),(n*288,0))
for n,k in enumerate(['umeboshi','matcha']):c.alpha_composite(Image.open(f'ing_{k}.png').resize((108,108),0),(n*130+20,200))
c.crop((0,0,1440,312)).save('new_dishes.png')
