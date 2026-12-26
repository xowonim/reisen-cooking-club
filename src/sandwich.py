import math
from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def new():
    im=Image.new('RGBA',(48,32));return im,ImageDraw.Draw(im)
def outline(im):
    a=im.load();o=im.copy();p=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def plate():
    im,d=new();d.ellipse([2,18,45,30],fill=C('ffffff'));d.ellipse([7,20,40,28],fill=C('e1e8f5'));return outline(im)
def put(base,layer):base.alpha_composite(outline(layer))

def bread(d,x,w,y0,y1,crumb,shade,crust):
    """a bread slice seen edge-on: narrow vertical strip with crust at both ends"""
    d.rectangle([x,y0,x+w-1,y1],fill=C(crumb))
    d.line([(x+w-1,y0),(x+w-1,y1)],fill=C(shade))
    d.rectangle([x,y0,x+w-1,y0+1],fill=C(crust));d.line([(x,y1),(x+w-1,y1)],fill=C(crust))
def ruffle(d,x,w,y0,y1,cols,phase=0):
    """folded ham / lettuce: wavy vertical ribbons"""
    off=(0,0,1,1,1,0,0,-1,-1,-1)
    for y in range(y0,y1+1):
        o=off[(y+phase)%10]
        for i in range(w):
            d.point((x+i+o,y),fill=C(cols[i%len(cols)]))
def sandwich():
    im=plate()
    for x0,top in((4,3),(26,4)):
        l,d=new();y0,y1=top+1,top+22
        d.rectangle([x0+3,y0+2,x0+16,y1-1],fill=C('fff0c8'))
        ruffle(d,x0+4,5,y0+1,y1-1,['e8808c','f8a8ac','ffc8c4','f8a8ac','d86c7c'],x0)
        ruffle(d,x0+12,4,top-1,y1-1,['3c7c2c','68b038','a0d858','4c9030'],x0+3)
        bread(d,x0,4,y0,y1,'e8bc7c','d0a060','9c6028')
        bread(d,x0+8,3,y0+1,y1,'e8bc7c','d0a060','9c6028')
        d.line([(x0+11,y0+3),(x0+11,y1-2)],fill=C('ffd23c'))
        bread(d,x0+15,3,y0,y1,'e8bc7c','d0a060','9c6028')
        put(im,l)
    return im
def fruitsando():
    im=plate()
    for x0,top in((4,3),(26,4)):
        l,d=new();y0,y1=top+1,top+22
        d.rectangle([x0,y0,x0+17,y1],fill=C('fffdf4'))                 # cream
        for y,kind in((y0+3,'s'),(y0+9,'k'),(y0+15,'m')):
            for cx in(x0+5,x0+12):
                if kind=='s':
                    d.ellipse([cx-2,y,cx+2,y+5],fill=C('e42a3c'));d.line([(cx,y+1),(cx,y+4)],fill=C('ffb0a8'))
                elif kind=='k':
                    d.ellipse([cx-2,y,cx+2,y+5],fill=C('74bc3c'));d.line([(cx,y+2),(cx,y+3)],fill=C('f4fcd0'))
                    for p in((cx-1,y+1),(cx+1,y+4)):d.point(p,fill=C('2e4a1c'))
                else:
                    d.ellipse([cx-2,y,cx+2,y+5],fill=C('ff9c1c'));d.line([(cx,y+1),(cx,y+4)],fill=C('ffd060'))
        for bx in(x0,x0+8,x0+15):bread(d,bx,3,y0,y1,'fff0cc','f0dca8','dcb474')
        put(im,l)
    return im
def toast():
    im=plate()
    for x0,top in((4,3),(26,4)):
        l,d=new();y0,y1=top+1,top+22
        d.rectangle([x0+2,y0+1,x0+15,y1-1],fill=C('ffd21c'))           # melted cheese
        ruffle(d,x0+4,4,y0+1,y1-1,['e86c7c','f898a0','ffc0c4','f898a0'],x0)
        ruffle(d,x0+11,4,y0+1,y1-1,['e86c7c','f898a0','ffc0c4','f898a0'],x0+4)
        for y in range(y0+3,y1-1,5):d.point([(x0+9,y),(x0+9,y+1),(x0+16-1,y+2)],fill=C('fff29a'))
        for bx in(x0,x0+8,x0+15):bread(d,bx,3,y0,y1,'ffcc6c','e89c34','a85c14')
        put(im,l)
    return im
L={'sand':[(2,'ffeac2',None,0),(2.4,'68b038','b0e468',1),(1.8,'e8403a','ff9484',0),(2,'ffc428','ffe070',0),(1.6,'ffffff',None,0),(2.4,'f49aa4','ffc8cc',1),(2,'ffeac2',None,0)],
   'fruit':[(2.5,'fff0d0',None,0),(10,'fffdf6',None,0),(2.5,'fff0d0',None,0)],
   'shrimpw':[(2,'ffeac2',None,0),(2.4,'68b038','b0e468',1),(7.2,'fff6d0',None,0),(2.4,'68b038','b0e468',1),(2,'ffeac2',None,0)],
   'salmonw':[(2,'ffeac2',None,0),(2.2,'68b038','b0e468',1),(1.8,'fffdf4',None,0),(5,'ff8a50','ffd2b4',1),(1.4,'fffdf4',None,0),(1.8,'68b038','b0e468',1),(2,'ffeac2',None,0)],
   'exbfw':[(2.5,'ffd47c',None,0),(3.6,'fffdf4',None,0),(4.2,'7a3a94','a85cb4',1),(3.6,'fffdf4',None,0),(2.5,'ffd47c',None,0)],
   'cheesew':[(2,'ffeac2',None,0),(2.4,'68b038','b0e468',1),(3.2,'ffc428','ffe680',0),(2,'f49aa4','ffc8cc',1),(3.2,'ffc428','ffe680',0),(2,'ffeac2',None,0)],
   'toast':[(2.5,'ffd47c',None,0),(2.5,'ffd21c','fff29a',0),(4,'f48c98','ffb8bc',1),(2.5,'ffd21c','fff29a',0),(2.5,'ffd47c',None,0)]}
def cut(d,kind,O,A,Bv,crust):
    lay=L[kind];tot=sum(w for w,*_ in lay);det=A[0]*Bv[1]-Bv[0]*A[1]
    for y in range(32):
        for x in range(48):
            px,py=x-O[0],y-O[1]
            s=(px*Bv[1]-Bv[0]*py)/det;t=(A[0]*py-px*A[1])/det
            if not(-.01<=s<=1.01 and -.01<=t<=1.01):continue
            u=min(max(t,0),.999)*tot;a=0
            for i,(w,c,h,wav) in enumerate(lay):
                if u<a+w+(0.7*math.sin(s*20+i) if wav else 0) or i==len(lay)-1:break
                a+=w
            col=h if h and int(s*9+i*2)%4==0 else c
            if (s<.03 or s>.97) and i in(0,len(lay)-1):col=crust
            d.point((x,y),fill=C(col))
def half(kind,x0,dy):
    l,d=new()
    top,crust={'sand':('fff3d8','b87830'),'fruit':('fffaf0','d0a058'),'toast':('e09430','9a5412'),'shrimpw':('fff3d8','b87830'),'salmonw':('fff3d8','b87830'),'exbfw':('e09430','9a5412'),'cheesew':('fff3d8','b87830')}[kind]
    Lt,P_,R=(x0,9+dy),(x0,26+dy),(x0+15,27+dy);e=(7,-4)
    Le,Re=(Lt[0]+e[0],Lt[1]+e[1]),(R[0]+e[0],R[1]+e[1])
    d.polygon([Lt,P_,R],fill=C(top))
    cut(d,kind,Lt,(R[0]-Lt[0],R[1]-Lt[1]),e,crust)
    d.line([Lt,P_,R,Lt],fill=C(crust));d.line([Lt,Le,Re,R],fill=C(crust))
    if kind=='exbfw':
        for k in range(3):d.line([(x0+2+k*2,20+dy+k*2),(x0+4+k*2,16+dy+k*2)],fill=C('a85c14'))
        for s in(.16,.39,.62,.85):
            cx=round(Lt[0]+(R[0]-Lt[0])*s+e[0]*.5);cy=round(Lt[1]+(R[1]-Lt[1])*s+e[1]*.5)
            d.ellipse([cx-2,cy-2,cx+1,cy+1],fill=C('3c4a9c'),outline=C('28286a'));d.point((cx-1,cy-1),fill=C('b4c6ff'))
    if kind=='toast':
        for k in range(3):d.line([(x0+2+k*2,20+dy+k*2),(x0+4+k*2,16+dy+k*2)],fill=C('a85c14'))
    if kind=='fruit':
        def at(s):return round(Lt[0]+(R[0]-Lt[0])*s+e[0]*.5),round(Lt[1]+(R[1]-Lt[1])*s+e[1]*.5)
        x,y=at(.18)
        d.polygon([(x-3,y-2),(x-1,y-3),(x+1,y-3),(x+3,y-2),(x+3,y),(x,y+3),(x-3,y)],fill=C('e42c3e'))
        d.polygon([(x-1,y-1),(x+1,y-1),(x,y+2)],fill=C('ff9890'));d.line([(x,y-2),(x,y)],fill=C('ffe8e2'))
        x,y=at(.5)
        d.ellipse([x-3,y-3,x+3,y+3],fill=C('78bc3c'));d.ellipse([x-1,y-1,x+1,y+1],fill=C('f2fac8'))
        for p in((x-2,y),(x+2,y),(x,y-2),(x,y+2)):d.point(p,fill=C('2e4a1c'))
        x,y=at(.82)
        d.ellipse([x-3,y-3,x+3,y+3],fill=C('ffa01c'));d.line([(x,y-2),(x,y+2)],fill=C('ffd870'));d.line([(x-2,y),(x+2,y)],fill=C('ffd870'))
    if kind=='shrimpw':
        pal={'o':'a8321c','p':'ff8a64','w':'fff0e4','r':'f2542c'}
        art=['.ooooo.','opwpwpo','opooopr','orp..or','.orr...']
        for s,dx in((.2,0),(.52,0),(.83,0)):
            cx=round(Lt[0]+(R[0]-Lt[0])*s+e[0]*.5);cy=round(Lt[1]+(R[1]-Lt[1])*s+e[1]*.5)
            for j,row in enumerate(art):
                for i,ch in enumerate(row):
                    if ch!='.':d.point((cx-3+i,cy-2+j),fill=C(pal[ch]))
    return l
def draw(kind):
    im=plate();put(im,half(kind,17,-4));put(im,half(kind,10,0));return im

def _icon(fn):
    im=Image.new('RGBA',(18,18));fn(ImageDraw.Draw(im));a=im.load();o=im.copy();p=o.load()
    for y in range(18):
        for x in range(18):
            if not a[x,y][3] and any(0<=x+i<18 and 0<=y+j<18 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def _bread(d):
    d.ellipse([2,2,9,9],fill=C('b87830'));d.ellipse([8,2,15,9],fill=C('b87830'));d.rectangle([3,6,14,15],fill=C('b87830'))
    d.ellipse([4,4,9,8],fill=C('ffeac2'));d.ellipse([8,4,13,8],fill=C('ffeac2'));d.rectangle([5,7,12,13],fill=C('ffeac2'))
def _lettuce(d):
    d.polygon([(2,6),(4,3),(7,4),(9,2),(12,4),(15,4),(14,8),(16,11),(13,12),(12,15),(9,14),(6,16),(5,12),(2,11),(3,8)],fill=C('68b038'))
    d.polygon([(5,6),(9,5),(13,7),(11,11),(7,12),(5,9)],fill=C('a0d858'));d.line([(9,6),(9,14)],fill=C('e4f6b8'));d.line([(9,9),(6,7)],fill=C('e4f6b8'));d.line([(9,11),(12,9)],fill=C('e4f6b8'))
ART={'sandwich':draw('sand'),'fruitsando':draw('fruit'),'hamtoast':draw('toast'),'cheesesand':draw('cheesew'),'exbftoast':draw('exbfw'),'shrimpsand':draw('shrimpw'),'salmonsand':draw('salmonw'),'bread':_icon(_bread),'lettuce':_icon(_lettuce)}
