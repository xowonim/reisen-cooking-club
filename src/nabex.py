from PIL import Image,ImageDraw
import base64,io,colorsys
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['nabe']).split(',')[1]))).convert('RGBA')
def food(x,y,c):   # pixels inside the pot (not the grey iron)
    if not c[3] or not(7<=x<=41 and 2<=y<=24):return False
    h,s,v=colorsys.rgb_to_hsv(*[q/255 for q in c[:3]]);return (s>.25 or v>.8) and not(.6<h<.95)
def soup(c):
    h,s,v=colorsys.rgb_to_hsv(*[q/255 for q in c[:3]]);return .025<h<.1 and s>.6 and v>.6
TINT={'curry':('e8a400',.9,.7),'chunjang':('5c3420',.95,.6),'miso':('d8a058',.9,.3),'sauce':('6c2c10',.95,.6),'gochujang':('d81808',.95,.55),
      'chili':('e83010',.8,.45),'ketchup':('e83020',.9,.35),'sesameoil':('f0c020',.8,.2),'syrup':('e89000',.8,.2),'butter':('ffe060',.8,.15),'wasabi':('a8d848',.9,.25)}
def _ol(l,col=K):
    a=l.load();o=l.copy();q=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=col
    return o
def stamp(im,rows,pal,x,y,line):
    l=Image.new('RGBA',(48,32))
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.':l.putpixel((x+i,y+j),C(pal[ch]))
    im.alpha_composite(_ol(l,C(line)))
SH={'cube':['.bbbb.','baaaac','aaaacc','aaaacc','.cccc.'],'slice':['.bbbb.','baaaab','aadaaa','aaaada','.cccc.'],
    'ball':['.aaa.','abaaa','aaaaa','aaaac','.ccc.'],'ring':['.aaaa.','a.bb.a','a.bb.a','.aaaa.'],
    'leaf':['..aaa.','.abaaa','aabaac','aabac.','.cc...'],'shrimp':['.aaaa..','abbabb.','aa..aa.','a..cc..','.cc....'],
    'noodle':['.aba.ab','a.a.a.a','ab.aba.','a.a.a.b','.ab.ab.'],'mound':['..bbbb..','.babaaab','aaabaaaa','.cccccc.'],
    'sheet':['abaaa','aaaac','aaaaa','abaac','aaaaa'],'flakes':['.a..b.','abaa.a','.aaaab','a.ab.a','.b..a.']}
# key: (shape, main, light, dark, outline, extra)
F={'rice':('mound','fffdf4','ffffff','d8ccb8','8c7c68'),'onion':('ring','b878b8','fff6fa','8c5090','6c3870'),'carrot':('cube','ff7c14','ffb860','d85c08','8c3808'),
 'ham':('slice','f89098','ffc0c4','d86878','9c3c48'),'potato':('cube','f8d050','fff0a0','d09c28','8c6418'),'salmon':('slice','ff7c44','ffc8a8','d85020','9c3410'),
 'shrimp':('shrimp','ff6030','ffd8c8','d83818','8c2008'),'tuna':('cube','c83848','f07880','901c30','601020'),'nori':('sheet','1c3424','3c6444','102018','081008'),
 'furikake':('flakes','1c3424','ffd830','e03828','fff4d8'),'rosemary':('leaf','3c7438','88b868','285428','183818'),'bonito':('flakes','d89070','f8c8a8','b06048','7c4030'),
 'crumbs':('flakes','e8a848','ffe098','b87820','6c4410'),'noodle':('noodle','ffd040','fff0a0','d89818','8c5c08'),'ramenmen':('noodle','ffe070','fff8c0','e0a830','8c5c08'),
 'tomato':('ball','e83428','ff9080','a81c14','701008'),'basil':('leaf','48ac48','98e080','2c7c30','184c18'),'danmuji':('slice','ffd808','fff470','d8a800','8c6c00'),
 'spinach':('leaf','287030','58a848','184c20','0c3010'),'ginger':('cube','e8b868','fff0c8','b88840','785420'),'ricecake':('cube','fff8ec','ffffff','e0d0b8','9c8868'),
 'fishcake':('slice','e8a850','ffdc9c','b87828','7c4c10'),'bread':('cube','f0b860','ffe8b8','b87420','7c4808'),'lettuce':('leaf','88cc48','d8f4a0','589c28','305c14'),
 'perilla':('leaf','4c8840','88bc68','306028','183c14'),'flour':('mound','f4ecdc','ffffff','d0c0a0','8c7c60'),'sugar':('cube','ffffff','ffffff','d8e0ec','8c98ac'),
 'berry':('ball','e42a3c','ffb0b8','a81828','60101c'),'blueberry':('ball','4c5cb0','b8c8f8','2c3070','181c48'),'muscat':('ball','a8d850','ecfcc0','6c9c28','3c5c10')}
BROTH={'curry':('e8a812','ffd44c','b87800'),'chunjang':('4c2814','7c4c30','2c1408'),'miso':('cc9450','f0c888','a06c30'),
 'sauce':('80341a','b05c30','541c0c'),'gochujang':('cc1c10','f4543c','8c0c04'),'chili':('e84018','ff8454','a82000'),'ketchup':('ec3c2c','ff7c68','b01c14'),
 'sesameoil':('e8a420','ffe070','b87808'),'syrup':('c87408','ffbc40','904c00'),'butter':('f4c458','ffe8a0','cc9428'),'wasabi':('98c440','d0ec88','689420')}
def make(k):
    im=BASE.copy();p=im.load()
    if k in TINT:
        # palette swap: only the broth dots change colour (flat shades, the toppings keep their own)
        base,light,dark=BROTH[k]
        for y in range(32):
            for x in range(48):
                if p[x,y]==C('d67838'):
                    p[x,y]=C(light if (x+2*y)%11==0 else dark if (x*3+y)%13==0 or p[x,y+1][:3]==(108,100,114) else base)
        d=ImageDraw.Draw(im)
        if k=='butter':stamp(im,SH['cube'],{'a':'ffe458','b':'fff8b0','c':'e8b820'},21,9,'a87c10')
        if k=='sesameoil':
            for x,y in((14,14),(19,18),(24,11),(29,16),(33,13),(22,15),(27,19),(17,10)):d.point((x,y),fill=C('fff8d0'));d.point((x+1,y),fill=C('b88820'))
        if k=='chili':
            for x,y in((13,13),(17,17),(21,10),(25,15),(29,11),(32,17),(20,20),(27,19),(35,13)):d.point((x,y),fill=C('901000'));d.point((x+1,y),fill=C('ff9060'))
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((9,9,39,17),(12,5,36,13),(16,2,33,9)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(21,3),(23,1),(28,0),(26,1),(28,3)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,3),(27,3)],fill=C('fff2bc'))
        return im
    sh,a,b,c,o=F[k];pal={'a':a,'b':b,'c':c,'d':b}
    if k in('berry','blueberry','muscat'):        # fruit sits beside the pot
        for x,y in((1,23),(6,25),(38,24),(42,22)):stamp(im,SH['ball'],pal,x,y,o)
        return im
    # simmered in: small pieces half under the broth, tucked between what is already in the pot
    def sink(rows,x,y):
        h=len(rows)
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                q=(x+i,y+j)
                if ch=='.' or not food(*q,p[q]):continue
                col=C(pal[ch]);u=p[q]
                w=.95 if j<h-2 else .6 if j==h-2 else .35          # lower rows are under the soup
                p[q]=tuple(int(u[n]*(1-w)+col[n]*w) for n in range(3))+(255,)
        for i in range(len(rows[0])):                               # broth line under the piece
            q=(x+i,y+h-1)
            if rows[-2][i]!='.' and food(*q,p[q]):p[q]=tuple(int(p[q][n]*.6+(255,150,60)[n]*.4) for n in range(3))+(255,)
    MINI={'cube':['bba.','baac','aacc','.cc.'],'slice':['.bb.','baab','aada','.cc.'],'ball':['.aa.','abaa','aaac','.cc.'],
          'ring':['.aa.','a..a','a..a','.aa.'],'leaf':['..aa','.aba','aac.','ac..'],'shrimp':['.aaa.','abbaa','aa..a','.c...'],
          'noodle':['a.ab.a.','.a.a.ab','ab.a.a.','.a.ab.a'],'mound':['.bbb.','baaaa','aaaac','.ccc.'],
          'sheet':['aab.','aaaa','abaa','aaaa'],'flakes':['a..b.','..a..a','.b..a.','a..a..']}
    spots=((16,12),(27,10),(22,17),(32,15))
    if sh in('noodle','flakes'):spots=((14,12),(23,10),(27,16))
    for x,y in spots:sink(MINI[sh],x,y)
    return im
F_ALL=list(F)+list(TINT)+['mayo']
