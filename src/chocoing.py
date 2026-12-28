# chocolate-making ingredients, 18x18 like the other ingredient sprites
from PIL import Image,ImageDraw
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
def outline(im):
    p=im.load();o=im.copy();q=o.load()
    for y in range(18):
        for x in range(18):
            if not p[x,y][3] and any(0<=x+a<18 and 0<=y+b<18 and p[x+a,y+b][3] for a,b in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=K
    return o
def new():
    im=Image.new('RGBA',(18,18));return im,ImageDraw.Draw(im)
def put(im,layers):
    for f in layers:
        l,d=new();f(d);im.alpha_composite(outline(l))
    return im
def cacao():
    im,_=new()
    return put(im,[lambda d:(d.ellipse([3,2,13,16],fill=C('a85c38')),d.line([(8,3),(8,15)],fill=C('7c3c24')),d.line([(5,5),(5,12)],fill=C('d08860')),d.line([(11,5),(11,13)],fill=C('7c3c24'))),
                   lambda d:d.polygon([(9,3),(13,1),(16,2),(13,5),(10,5)],fill=C('80a048'))])
def cbutter():
    im,_=new()
    return put(im,[lambda d:(d.rectangle([2,7,12,14],fill=C('f4dc90')),d.polygon([(2,7),(5,4),(15,4),(12,7)],fill=C('fff0b8')),d.polygon([(12,7),(15,4),(15,11),(12,14)],fill=C('d8b860')),d.line([(4,9),(8,9)],fill=C('fff8d8')))])
def mpowder():
    im,_=new()
    return put(im,[lambda d:(d.rectangle([4,5,13,16],fill=C('a4ccec')),d.rectangle([4,9,13,13],fill=C('ffffff')),d.point([(8,11),(9,11),(8,10),(9,12)],fill=C('7ca4cc'))),
                   lambda d:d.rectangle([3,2,14,4],fill=C('e0505c'))])
def vanilla():
    im,_=new()
    return put(im,[lambda d:d.line([(3,15),(6,11),(9,8),(14,3)],fill=C('5c3424'),width=2),lambda d:d.line([(6,16),(9,13),(13,11),(16,7)],fill=C('6e4030'),width=2),
                   lambda d:(d.ellipse([3,3,7,7],fill=C('fffaec')),d.point((5,5),fill=C('f2c66a')))])
def cacaopowder():
    im,_=new()
    return put(im,[lambda d:(d.chord([2,5,15,16],0,180,fill=C('a4ccec')),d.line([(4,13),(6,15)],fill=C('ffffff'))),
                   lambda d:(d.polygon([(3,10),(6,6),(9,3),(12,6),(15,10)],fill=C('8a5238')),d.point([(9,5),(7,8),(11,8),(8,10),(12,9)],fill=C('a87058')),d.point([(10,7),(6,9)],fill=C('5c342a')))])
def goldleaf():
    im,_=new()
    put(im,[lambda d:(d.polygon([(3,6),(8,2),(13,5),(15,11),(9,15),(4,12)],fill=C('f2c66a')),d.line([(8,3),(9,9),(14,11)],fill=C('c89440')),d.line([(4,7),(9,9),(8,14)],fill=C('fff0b0')))])
    d=ImageDraw.Draw(im);d.point([(15,2),(14,3),(15,3),(16,3),(15,4)],fill=C('c89440'));return im
def cracker():
    im,_=new()
    return put(im,[lambda d:(d.rounded_rectangle([2,3,15,15],2,fill=C('eebc6c')),d.line([(3,14),(14,14)],fill=C('cc9044')),d.line([(3,4),(14,4)],fill=C('fcdc98')),
                              d.point([(5,6),(9,6),(12,6),(7,9),(11,9),(5,12),(9,12),(12,12)],fill=C('9c6830')))])
def mold(inner):
    im,_=new()
    def f(d):
        d.rounded_rectangle([1,3,16,15],3,fill=C('f590a4'));d.line([(3,4),(14,4)],fill=C('ffc4d0'));inner(d)
    return put(im,[f])
def heartmold():
    c=C('c0485c')
    return mold(lambda d:(d.ellipse([4,6,9,10],fill=c),d.ellipse([8,6,13,10],fill=c),d.polygon([(4,9),(13,9),(9,13),(8,13)],fill=c)))
def animalmold():
    c=C('c0485c')
    return mold(lambda d:(d.ellipse([4,5,7,8],fill=c),d.ellipse([10,5,13,8],fill=c),d.ellipse([5,7,12,13],fill=c),d.point([(7,9),(10,9),(8,11),(9,11)],fill=C('ffc4d0'))))
ALL=dict(cacao=cacao,cbutter=cbutter,mpowder=mpowder,vanilla=vanilla,cacaopowder=cacaopowder,goldleaf=goldleaf,cracker=cracker,heartmold=heartmold,animalmold=animalmold)
if __name__=='__main__':
    S=Image.new('RGB',(5*180,2*180),(255,240,244))
    for i,(k,f) in enumerate(ALL.items()):
        im=f();im.save(f'ing_{k}.png');b=im.resize((144,144),0);S.paste(b,((i%5)*180+18,(i//5)*180+18),b)
    S.save('ings.png')
