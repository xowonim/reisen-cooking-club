import colorsys,base64,io,json
from PIL import Image,ImageDraw
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def load(u):return Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')
BASE=load(uri(A['om']))
def red(c):
    if not c[3]:return False
    h,s,v=colorsys.rgb_to_hsv(*[q/255 for q in c[:3]]);return (h<.035 or h>.96) and s>.6 and v>.55
# sauces replace the ketchup on top
S={'soy':('6a3416','a86434'),'chunjang':('3a2012','7c4c30'),'miso':('b0701c','e0a850'),'gochujang':('a01808','e04828'),
   'wasabi':('68a830','b8e070'),'syrup':('c87800','ffd050'),'sesameoil':('a86c08','ffe070'),'sugar':('ffffff','f0e4d8')}
# everything else shows up in the rice where the omelette is cut open: (shape, main, light)
F={'leek':('ring','3c9c40','b8e8a0'),'potato':('cube','f4c850','fff0a8'),'meat':('cube','8c4a24','c87c40'),'mush':('mush','a0703c','f0d4a8'),
 'onion':('ring','c890c4','fff8f4'),'cabbage':('shred','88c058','e4f8b8'),'carrot':('cube','ff7c1c','ffb060'),'spinach':('leaf','2c7434','60b050'),
 'tofu':('cube','e8d8b0','fffdf4'),'garlic':('cube','e0b860','fff8d8'),'broth':('soup','e8a030','ffd870'),'salmon':('cube','ff7a40','ffc0a0'),
 'nori':('shred','1c3424','3c6444'),'furikake':('grain','1c3424','e83c34'),'rosemary':('leaf','2c5c34','78a860'),'bonito':('shred','c87858','f0b898'),
 'tomato':('cube','e8302c','ff7c60'),'basil':('leaf','3c9c40','90d470'),'danmuji':('cube','ffd010','fff070'),'ramenmen':('noodle','e0a830','fff0a0'),
 'ginger':('shred','e8a860','ffe4b4'),'ricecake':('cube','e8dcc8','ffffff'),'fishcake':('cube','d89040','fce0a8'),'bread':('cube','d89c50','ffe8b8'),
 'lettuce':('leaf','68b038','c0e888'),'shrimp':('shrimp','f2542c','ffc4a8'),'tuna':('cube','b87c58','f4ccb0'),'perilla':('leaf','3c7438','84b864'),
 'berry':('cube','e42a3c','ff9098'),'blueberry':('ball','3c4a9c','9cb0f0'),'muscat':('ball','78b830','dcf898')}
def om(k):
    im=BASE.copy();p=im.load()
    if k in S:
        a,b=S[k];n=0
        for y in range(32):
            for x in range(48):
                if red(p[x,y]):p[x,y]=C(b if (x+y)%5==0 else a)
        return im
    kind,m,hi=F[k]
    pts=[(15,19),(18,14),(23,12),(29,13),(34,17),(33,21),(27,23),(19,22)]
    mk=Image.new('L',(48,32));ImageDraw.Draw(mk).polygon(pts,fill=1);M={(x,y) for y in range(32) for x in range(48) if mk.getpixel((x,y))}
    for x,y in M:p[x,y]=C('ffb03c' if (x*3+y*5)%7==0 else 'ffd888' if (x+y*2)%5==0 else 'fff0c4')     # seasoned rice inside
    if kind=='soup':
        for x,y in M:
            if y>=18:p[x,y]=C(hi if (x+y)%7==0 else m)
    def stamp(cx,cy,rows):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                q=(cx+i-len(r)//2,cy+j-len(rows)//2)
                if ch!='.' and q in M:p[q]=C(m if ch=='a' else hi)
    P={'cube':['bba','baa','aaa'],'mush':['.aa.','aaaa','.bb.','.bb.'],'ring':['.aa.','a..a','a..a','.aa.'],'leaf':['.aa.','abaa','aab.','.a..'],
       'shrimp':['.aaa.','abbba','aa..a','.a...'],'ball':['.aa.','abaa','aaaa','.aa.'],'soup':['bb','bb']}
    if kind=='onion':pass
    if kind in P:
        spots=((20,16),(27,15),(31,19),(23,20)) if kind!='soup' else ((21,19),(29,20))
        for i,(x,y) in enumerate(spots):
            if kind=='ring' and k=='onion':stamp(x,y,['.aa.','abba','abba','.aa.'])
            else:stamp(x,y,P[kind])
    elif kind=='shred':
        for x,y in((19,16),(24,14),(29,16),(22,19),(27,20),(31,18),(26,17),(18,19)):stamp(x,y,['..a','.ab','a..'])
    elif kind=='noodle':
        for x,y in M:
            v=(y+(0,1,1,0,-1,-1)[x%6])%3
            if v==0:p[x,y]=C(m)
            elif v==1 and x%3==0:p[x,y]=C(hi)
    elif kind=='grain':
        for x,y in M:
            if (x*2+y*3)%7==0:p[x,y]=C(m)
            elif (x*3+y)%11==0:p[x,y]=C(hi)
    d=ImageDraw.Draw(im)
    d.line(pts+[pts[0]],fill=C('e08c10'));d.line(pts[:5],fill=C('fff098'))     # soft lip of the split omelette
    return im

def _ol(l):
    a=l.load();o=l.copy();q=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=K
    return o
def fruit(k):          # fruit set beside the omurice on the plate
    im=BASE.copy()
    def add(rows,pal,x,y):
        l=Image.new('RGBA',(48,32))
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':l.putpixel((x+i,y+j),C(pal[ch]))
        im.alpha_composite(_ol(l))
    if k=='berry':
        for x,y in((35,19),(40,21),(5,21)):add(['.ggg.','rrgrr','rsrrr','rrrsr','.rrr.','..r..'],{'r':'e42a3c','s':'ffd0c8','g':'4c9c38'},x,y)
    if k=='blueberry':
        for x,y in((35,20),(39,23),(41,19),(6,23),(9,21)):add(['.bb.','bhbb','bbbd','.dd.'],{'b':'4c5cb0','h':'b8c8f8','d':'2c3070'},x,y)
    if k=='muscat':
        for x,y in((34,22),(38,24),(36,18),(40,20),(6,22)):add(['.gg.','ghgg','gggd','.dd.'],{'g':'a8d850','h':'ecfcc0','d':'6c9c28'},x,y)
        add(['s','s'],{'s':'7c5c30'},39,16)
    return im
def mayo():
    im=BASE.copy();d=ImageDraw.Draw(im)
    for x0,y0,x1,y1 in((8,14,40,23),(11,9,37,18),(15,5,34,13)):
        l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l)
        m.ellipse((x0,y0,x1,y1),fill=C('fff2bc'),outline=C('b88428'))
        m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
        im.alpha_composite(l)
    d.polygon([(21,6),(23,3),(28,1),(26,3),(28,6)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,6),(27,6)],fill=C('fff2bc'))
    return im
