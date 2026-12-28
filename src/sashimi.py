# no rice: the same tray and garnish, with the toppings alone
exec(open('sushi.py').read())
def add(im,fn):
    l=Image.new('RGBA',(48,32));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
def base():
    im=tray()
    add(im,lambda d:(d.polygon([(3,20),(4,11),(7,14),(10,9),(13,14),(16,12),(15,21),(8,23)],fill=C('3c9044')),d.line([(9,22),(10,12)],fill=C('8ccc68'))))
    add(im,lambda d:(d.polygon([(30,19),(33,13),(37,16),(40,11),(43,15),(45,20),(36,22)],fill=C('eef6f0')),[d.line([(x,19),(x+3,14)],fill=C('c4dcd0')) for x in(32,36,40)]))
    return im
SLICE=['......aaaa..','....aahhaaa.','...ahhaaaaa.','..aaaaaaaaaa','..aaaaaaaaaa','.aaaaaaaaaa.','.aaaaaaaaad.','aaaaaaaaadd.','aaaaaaadddd.','daaaadddd...','.ddddd......']
# the white seams of each fish: two gentle curves (salmon), one soft one (the others)
SEAM={'salmon':[(8,2),(9,3),(9,4),(9,5),(8,6),(7,7),(5,3),(6,4),(6,5),(5,6),(4,7),(3,8)],'toro':[(8,3),(8,4),(7,6),(5,5),(5,6),(4,7)],
      'tuna':[],'white':[(8,3),(8,4),(7,5),(6,6),(5,7)]}
def cut(kind):            # one thick slice: a soft, curved tongue of fish leaning on its neighbour
    a,h,lo,sm={'tuna':('c81c34','ec6470','8c1024','c81c34'),'toro':('f0707c','ffc4c8','c84458','ffd0d4'),
               'salmon':('ff8848','ffc09c','dc5c28','ffdcc4'),'white':('f8ece2','ffffff','d4b4ac','ecc8c0')}[kind]
    im=Image.new('RGBA',(14,13))
    for j,r in enumerate(SLICE):
        for i,ch in enumerate(r):
            if ch=='.':continue
            col={'a':a,'h':h,'d':lo}[ch]
            if ch!='d' and (i,j) in SEAM[kind]:col=sm
            im.putpixel((i+1,j+1),C(col))
    return outline(im)
def fan(im,kind,x,y,n=3,step=7):
    for i in range(n):im.alpha_composite(cut(kind),(x+i*step,y-(1 if 0<i<n-1 else 0)))
def prawn(im,x,y):
    add(im,lambda d:d.polygon([(x+7,y+2),(x+10,y-2),(x+10,y+1),(x+12,y+1),(x+9,y+4)],fill=C('e0341c')))
    add(im,lambda d:(d.polygon([(x+1,y+8),(x,y+5),(x+2,y+2),(x+6,y),(x+9,y+2),(x+8,y+4),(x+5,y+4),(x+4,y+6),(x+4,y+8)],fill=C('ff7c4c')),
        [d.line(s,fill=C('fff2e6')) for s in([(x+1,y+6),(x+3,y+6)],[(x+2,y+3),(x+4,y+4)],[(x+5,y+1),(x+6,y+3)])]))
def tamago(im,x,y):       # the very omelette that drapes the egg sushi, just without the rice
    top=['......yyyy.','....yyyyyyy','...yyyyyyyy','..yyyyyyyyd','.yyyyyyyydd','yyyyyyyyddd','yyyyyyydddd','ddddyyddd..','...ddddd...']
    l=Image.new('RGBA',(48,32));px=l.load()
    for j,r in enumerate(top):
        for a,ch in enumerate(r):
            if ch=='.':continue
            col={'y':'ffd238','d':'eaa41c'}[ch]
            if ch=='y' and (a,j) in((7,1),(8,1),(6,2),(5,3),(4,4)):col='fff6bc'
            if ch=='y' and (a,j) in((8,3),(9,2),(3,6),(4,6),(2,6)):col='f0a830'
            px[x+a+1,y+j+1]=C(col)
    im.alpha_composite(outline(l))
def assorted(miss=()):
    im=base()
    if 'tuna' not in miss:fan(im,'toro',2,8,2,7)
    if 'salmon' not in miss:fan(im,'salmon',17,7,2,7)
    fan(im,'white',31,9,1)
    if 'shrimp' not in miss:prawn(im,3,18);prawn(im,15,17)
    if 'egg' not in miss:tamago(im,27,16)
    return garnish(im)
def one(kind):
    im=base();fan(im,kind,5,9,4,8);fan(im,kind,9,17,3,9)
    top={'salmon':('fffaf0','ecdcf0'),'tuna':('58b848','b8ec80')}[kind]
    for x,y in((21,20),(23,19),(25,21),(30,20),(32,19)):add(im,lambda d:d.line([(x,y),(x+1,y-1)],fill=C(top[x%2])))
    return garnish(im)
def shrimp():
    im=base()
    for x,y in((5,11),(19,10),(33,12),(11,19),(26,19)):prawn(im,x,y)
    return garnish(im)
def eggroll():
    im=base()
    for x,y in((3,9),(17,8),(31,9),(9,17),(24,17)):tamago(im,x,y)
    return garnish(im)
def norimaki():           # the game's own futomaki with the rice taken out
    src=open('sushi.py').read();body=src[src.index('def futo2():'):]
    body=body.split('\ndef ')[0]
    a=body.index('        add(lambda d:(d.ellipse([x,y-1,x+14,y+7]');b=body.index('        add(lambda d:d.polygon([(x+9,y),(x+9,y-6)')
    body=body[:a]+"        add(lambda d:(d.ellipse([x,y-1,x+14,y+7],fill=C('2c4c34')),d.ellipse([x+2,y+1,x+12,y+5],fill=C('14241a'))))\n"+body[b:]
    ns=dict(globals());exec(body.replace('def futo2','def bare'),ns);return ns['bare']()
