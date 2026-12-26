import base64,io,json
from PIL import Image,ImageDraw
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
A=json.load(open('a.json'))
BASE=Image.open(io.BytesIO(base64.b64decode(A['cake'].split(',')[1]))).convert('RGBA')
def cream(c):return c[3] and c[0]>225 and c[1]>200 and c[2]>190
S={'curry':('c8860c','ffc838'),'soy':('5c2c10','a06030'),'ketchup':('c81c14','ff6858'),'sauce':('5c2410','a85830'),'syrup':('c87800','ffd050'),
   'chunjang':('2c180c','6c4430'),'miso':('a86818','e0a850'),'gochujang':('941408','e04828'),'sesameoil':('a87808','ffe060'),'broth':('c89848','ffe0a0')}
def cake(k):
    im=BASE.copy();p=im.load()
    top={}
    for x in range(48):
        for y in range(32):
            if cream(p[x,y]) and y<22:top[x]=y;break
    xs=[x for x in top if 10<=x<=38]
    a,b=S[k]
    for x in xs:
        depth=5+(0,0,1,4,5,2,0,1,3,1)[x%10]
        for y in range(top[x],min(top[x]+depth,26)):
            if cream(p[x,y]):p[x,y]=C(a)
        if (x%10 in(3,4)) and cream(p[x,min(top[x]+depth-1,31)]) is False:pass
        if x%7==2 and p[x,top[x]+1]==C(a):p[x,top[x]+1]=C(b);p[x,top[x]+2]=C(b)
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
F=list(S)+['mayo']
def make(k):return mayo() if k=='mayo' else cake(k)
