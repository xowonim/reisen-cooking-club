import json,base64,io,colorsys
from PIL import Image,ImageDraw
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
BASE=Image.open(io.BytesIO(base64.b64decode(json.load(open('a.json'))['friedrice'].split(',')[1]))).convert('RGBA')
def is_plate(c):return c[:3] in((255,255,255),(225,232,245),(215,228,248),(74,46,38))
def yellowish(c):
    h,s,v=colorsys.rgb_to_hsv(*[q/255 for q in c[:3]]);return .07<h<.19 and v>.75
def fried(k):
    im=BASE.copy();p=im.load();d=ImageDraw.Draw(im)
    body=[(x,y) for y in range(32) for x in range(48) if p[x,y][3] and not is_plate(p[x,y])]
    inside=set(body)
    def tint(col,amt):
        c=C(col)
        for q in body:
            o=p[q]
            if yellowish(o):p[q]=tuple(int(o[i]*(1-amt)+o[i]*c[i]/255*amt) for i in range(3))+(255,)
    def dot(x,y,col):
        if (x,y) in inside:p[x,y]=C(col)
    def stamp(x,y,rows,pal):
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':dot(x+i,y+j,pal[ch])
    def drizzle(col,hi,y0=8):
        pts=[(14,y0+6),(19,y0),(23,y0+6),(28,y0),(32,y0+6),(36,y0+3)]
        for off,c in((0,col),(1,col)):
            for a,b in zip(pts,pts[1:]):
                n=max(abs(b[0]-a[0]),abs(b[1]-a[1]))
                for t in range(n+1):dot(round(a[0]+(b[0]-a[0])*t/n),round(a[1]+(b[1]-a[1])*t/n)+off,c)
        for q in((18,y0+1),(27,y0+1),(33,y0+5)):dot(*q,hi)
    spots=((15,15),(22,9),(29,13),(20,19),(33,19),(26,18))
    if k=='curry':
        tint('e8a000',.85)
        for x,y in spots[:4]:stamp(x,y,['.aa','abb','.b.'],{'a':'ffb050','b':'e8701c'})
    elif k=='chunjang':
        tint('7a4a30',.92)
        for x,y in spots:stamp(x,y,['a.','.a'],{'a':'b08060'})
        for x,y in((18,12),(27,9),(31,16),(14,20)):stamp(x,y,['aa'],{'a':'2c160c'})
    elif k=='miso':
        tint('e0a860',.7)
        for x,y in spots:stamp(x,y,['aa.','.aa'],{'a':'b87028'})
    elif k=='sauce':
        # demi-glace poured over the top and running down
        top={}
        for x,y in body:top[x]=min(y,top.get(x,99))
        for x in range(13,36):
            depth=6+(3 if x%7 in(2,3) else 0)-abs(x-24)//4
            for y in range(top.get(x,99),top.get(x,99)+depth):dot(x,y,'7c3416')
            dot(x,top.get(x,99)+depth,'5c2410')
        for x,y in((18,9),(19,9),(20,8),(27,8),(28,9)):dot(x,y,'c87040')
    elif k=='mayo':
        # mayoler style: a huge coiled tower of mayonnaise squeezed on top
        def coil(box):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'))
            m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        coil([8,13,40,22]);coil([11,8,37,17]);coil([15,4,34,12])
        d.polygon([(21,5),(23,2),(28,0),(26,2),(28,5)],fill=C('fff2bc'),outline=C('b88428'))
        d.line([(22,5),(27,5)],fill=C('fff2bc'))
    elif k=='syrup':drizzle('d88008','ffe890')
    elif k=='butter':
        for x,y in body:
            if ((x-24)/11)**2+((y-12)/6)**2<1 and yellowish(p[x,y]):p[x,y]=C('ffe46c')
        d.polygon([(19,8),(22,5),(30,5),(27,8)],fill=C('fff8c0'),outline=C('e0a820'))
        d.rectangle([19,8,27,12],fill=C('ffe04c'),outline=C('e0a820'));d.polygon([(27,8),(30,5),(30,9),(27,12)],fill=C('f4c030'),outline=C('e0a820'))
    elif k=='sesameoil':
        tint('f0b020',.45)
        for i,(x,y) in enumerate(body):
            if (x*7+y*13)%29==0:p[x,y]=C('8c5a20')
            elif (x*5+y*11)%31==0:p[x,y]=C('fffef0')
    elif k=='tuna':
        for x,y in spots:stamp(x,y,['.aa.','abaa','.aac'],{'a':'e8b890','b':'ffdcc0','c':'b87c58'})
    elif k=='potato':
        for x,y in spots:stamp(x,y,['bbb','baa','.cc'],{'a':'ffd860','b':'fff0a8','c':'d89c2c'})
    elif k=='broth':
        for x,y in body:
            if y>=20:p[x,y]=C('e8a838') if y>22 else C('f4c058')
        for x in(14,15,16,30,31):dot(x,22,'fff0b8')
    return im
F={'curry':'카레','chunjang':'춘장','miso':'미소','sauce':'데미글라스','mayo':'마요','syrup':'시럽','butter':'버터','sesameoil':'참기름','tuna':'참치','potato':'감자','broth':'국물'}
