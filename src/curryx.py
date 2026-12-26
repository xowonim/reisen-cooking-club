from PIL import Image,ImageDraw
import base64,io
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['currydish']).split(',')[1]))).convert('RGBA')
S={'soy':('4c2008','8c5028'),'ketchup':('d02018','ff7060'),'sauce':('4c1c0c','9c4c24'),'syrup':('d08000','ffd860'),'chunjang':('241408','644030'),
   'miso':('a86410','e0a850'),'gochujang':('941004','e04828'),'sesameoil':('b08808','ffe860'),'butter':('e8b818','fff080'),'broth':('c89040','f8dca0')}
def _ol(l,col=K):
    a=l.load();o=l.copy();q=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=col
    return o
def sauce(k):       # squeezed back and forth over the rice
    im=BASE.copy();a,b=S[k];d=ImageDraw.Draw(im)
    pts=[(11,19),(14,11),(17,17),(20,8),(23,17),(26,11),(29,16)]
    d.line(pts,fill=C(a),width=2)
    for x,y in pts[1::2]:d.point((x,y),fill=C(b));d.point((x+1,y+1),fill=C(b))
    return im
def mayo():
    im=BASE.copy();d=ImageDraw.Draw(im)
    for box in((9,9,39,17),(12,5,36,13),(16,2,33,9)):
        l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
        m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
        m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
        im.alpha_composite(l)
    d.polygon([(21,3),(23,1),(28,0),(26,1),(28,3)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,3),(27,3)],fill=C('fff2bc'))
    return im
def fruit(k):
    im=BASE.copy()
    def add(rows,pal,x,y):
        l=Image.new('RGBA',(48,32))
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':l.putpixel((x+i,y+j),C(pal[ch]))
        im.alpha_composite(_ol(l))
    if k=='berry':
        for x,y in((36,20),(41,19),(5,21)):add(['.ggg.','rrgrr','rsrrr','rrrsr','.rrr.','..r..'],{'r':'e42a3c','s':'ffd0c8','g':'4c9c38'},x,y)
    if k=='blueberry':
        for x,y in((36,21),(40,23),(41,19),(5,22),(8,24)):add(['.bb.','bhbb','bbbd','.dd.'],{'b':'4c5cb0','h':'b8c8f8','d':'2c3070'},x,y)
    if k=='muscat':
        for x,y in((35,22),(39,23),(38,19),(42,20),(5,22)):add(['.gg.','ghgg','gggd','.dd.'],{'g':'a8d850','h':'ecfcc0','d':'6c9c28'},x,y)
    return im
def tuna():
    im=BASE.copy()
    for x,y in((12,12),(18,9),(16,17),(23,14)):
        l=Image.new('RGBA',(48,32))
        for j,r in enumerate(['.aab.','abaaa','.aac.']):
            for i,ch in enumerate(r):
                if ch!='.':l.putpixel((x+i,y+j),C({'a':'e0a880','b':'ffd8bc','c':'b07450'}[ch]))
        im.alpha_composite(_ol(l,C('8c5838')))
    return im
F=list(S)+['mayo','berry','blueberry','muscat','tuna']
def make(k):return mayo() if k=='mayo' else tuna() if k=='tuna' else fruit(k) if k in('berry','blueberry','muscat') else sauce(k)
