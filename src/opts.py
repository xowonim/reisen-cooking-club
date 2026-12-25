import json,base64,io,math
from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255);exec(open('spr.py').read().split('def new(w,h)')[0])
def new():im=Image.new('RGBA',(48,32));return im,ImageDraw.Draw(im)
def outline(im):
    o=im.copy();a=im.load();p=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def plate():
    im,d=new();d.ellipse([2,18,45,30],fill=C('ffffff'));d.ellipse([7,20,40,28],fill=C('e1e8f5'));return outline(im)
def put(base,layer):base.alpha_composite(outline(layer))
PAL={False:dict(rim=C('b96a24'),skin=C('d98c34'),lit=C('f2b256'),dk=C('a75d1e'),sp=C('ffd66e'),cr=C('fffcf2'),crs=C('ecd9c4')),
     True:dict(rim=C('4e2a1a'),skin=C('74422a'),lit=C('99603c'),dk=C('542c1c'),sp=C('8a5034'),cr=C('fffcf2'),crs=C('ecd9c4'))}
def face(base,p,cx,cy,rx,ry):
    l,d=new()
    for x in range(48):
        for y in range(32):
            dx,dy=(x-cx)/(rx+.3),(y-cy)/(ry+.3);r=math.hypot(dx,dy)
            if r>.985:continue
            if r>.84:col=p['rim']
            elif r>.68:col=p['sp']
            else:
                t=(r*2.1-math.atan2(dy,dx)/(2*math.pi)+.2)%1
                col=p['sp'] if t<.33 and r>.14 else (p['cr'] if dy<.3 else p['crs'])
            l.putpixel((x,y),col)
    put(base,l)
def log(base,cols,x0,x1,cy,ry,slope=0,rx=6):
    l,d=new()
    for x in range(x0,x1+1):
        c=cy-(x-x0)*slope;e=1.0
        if x>x1-rx:e=math.sqrt(max(0,1-((x-(x1-rx))/(rx+.5))**2))
        top,bot=round(c-ry*e),round(c+ry*e)
        for y in range(top,bot+1):
            t=(y-top)/max(1,bot-top)
            l.putpixel((x,y),cols[0] if t<.3 else cols[1] if t<.72 else cols[2])
    put(base,l)
def berry(base,x,y):
    g=["..gGg..",".KgggK.","KrrrrrK","KrwrrrK",".KrryK.","..KrK..","...K..."]
    col=dict(K=K,g=C('5ca848'),G=C('3c8434'),r=C('e8404e'),w=C('ffb4b4'),y=C('ffd878'))
    for j,row in enumerate(g):
        for i,ch in enumerate(row):
            if ch!='.':base.putpixel((x+i,y+j),col[ch])
def dollop(base,x,y,p):
    l,d=new();d.ellipse([x,y+2,x+10,y+6],fill=p['cr']);d.ellipse([x+2,y,x+8,y+4],fill=p['cr']);d.line([(x+3,y+5),(x+8,y+5)],fill=p['crs']);put(base,l)
def holly(base,x,y):
    l,d=new();d.polygon([(x,y+2),(x+2,y),(x+3,y+2),(x+5,y+1),(x+4,y+4),(x+2,y+3)],fill=C('3c9450'));put(base,l)
    ImageDraw.Draw(base).rectangle([x+4,y+3,x+5,y+4],fill=C('e8404e'))
# 1: slanted whole roll, one topping in the middle
def one(x_):
    p=PAL[x_];im=plate()
    log(im,[p['lit'],p['skin'],p['dk']],14,42,19,8,.16)
    face(im,p,14,19,8,9)
    dollop(im,24,6,p);berry(im,26,2)
    if x_:holly(im,18,6);holly(im,34,5)
    return im
# 2: roll covered in cream
def two(x_):
    p=PAL[x_];im=plate()
    cols=[p['lit'],p['skin'],p['dk']] if x_ else [C('ffffff'),C('fff6e8'),C('ead6c4')]
    log(im,cols,13,42,19,8)
    d=ImageDraw.Draw(im)
    for x in(23,29,35):d.line([(x+4,13),(x,25)],fill=p['dk'] if x_ else C('e4cbb4'))
    face(im,PAL[x_] if x_ else dict(PAL[False],rim=C('f4e2d0')),13,19,7.5,8.5)
    berry(im,21,6);berry(im,31,6)
    if x_:holly(im,27,8)
    return im
# 3: simple roll with a big swirl
def three(x_):
    p=PAL[x_];im=plate()
    log(im,[p['lit'],p['skin'],p['dk']],17,42,18,8.5)
    face(im,p,16,18,10,10)
    d=ImageDraw.Draw(im)
    for x,y in((28,12),(32,11),(36,13),(30,15),(34,14),(39,15)):d.point((x,y),fill=C('fff6e2'))
    berry(im,35,21)
    if x_:holly(im,30,7)
    return im
