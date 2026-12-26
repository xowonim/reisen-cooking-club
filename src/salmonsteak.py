from PIL import Image,ImageDraw
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def ol(im):
    a=im.load();o=im.copy();b=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):b[x,y]=K
    return o
def salmonsteak():
    im=Image.new('RGBA',(48,32))
    def add(fn):
        l=Image.new('RGBA',(48,32));fn(ImageDraw.Draw(l));im.alpha_composite(ol(l))
    add(lambda d:(d.ellipse([2,16,45,30],fill=C('ffffff')),d.ellipse([8,19,39,28],fill=C('e1e8f5'))))
    add(lambda d:(d.line([(29,14),(44,5)],fill=C('3e7a34'),width=2),[d.line([(x,y),(x+1,y-3)],fill=C('5a9c48')) for x,y in((32,12),(35,10),(38,9),(41,7))],[d.line([(x,y),(x+3,y+1)],fill=C('5a9c48')) for x,y in((33,13),(36,11),(39,9))]))
    def fish(d):
        d.polygon([(8,15),(13,9),(31,9),(35,13),(35,19),(29,25),(12,25),(8,21)],fill=C('f4a888'))     # cooked, opaque flank
        for y in(21,23):d.line([(10,y),(14,y+1),(27,y+1),(34,y-4)],fill=C('ffd4c0'))                  # flakes
        d.line([(12,25),(29,25),(35,19)],fill=C('b8642c'))
        d.polygon([(8,15),(13,9),(31,9),(35,13),(29,20),(12,20)],fill=C('d8742c'))                    # golden seared top
        d.polygon([(12,14),(15,11),(29,11),(31,13),(27,17),(14,17)],fill=C('ec9438'))
        for x in(13,19,25):d.line([(x,19),(x+7,10)],fill=C('6a2c10'),width=2)                         # grill marks
        d.line([(12,20),(29,20),(34,15)],fill=C('8a3c14'));d.line([(8,16),(12,20)],fill=C('8a3c14'))
        for p in((11,15),(17,11),(18,17),(24,12),(23,18),(31,11),(30,16)):d.point(p,fill=C('ffd070'))
    add(fish)
    add(lambda d:(d.ellipse([30,17,41,26],fill=C('ffd84a')),d.ellipse([32,18,39,25],fill=C('fff3a0')),[d.line([(35,21),p],fill=C('ffd84a')) for p in((35,18),(39,21),(35,25),(32,21))]))
    for x,y in((9,24),(14,26),(20,26)):add(lambda d:(d.ellipse([x,y-2,x+4,y+1],fill=C('78b850')),d.point((x+2,y-1),fill=C('c0e890'))))
    add(lambda d:(d.ellipse([18,11,23,14],fill=C('ffe478')),d.point((19,12),fill=C('fff8c0'))))
    return im
