# 24x24 ingredient/tool icons, drawn after reference shapes
import random
def C(h,a=255): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(a,)
INK=C('4a2e26')
W_,W2,SH=C('ffffff'),C('e6e6ee'),C('b9bccb')
S_=0.73
def _s(v): return int(v*S_+0.5)
def _c(x):
    if isinstance(x,(list,tuple)):
        if x and isinstance(x[0],(list,tuple)): return [tuple(_s(v) for v in p) for p in x]
        return [_s(v) for v in x]
    return _s(x)
class _Draw:
    def __init__(s,im): s.d=ImageDraw.Draw(im)
    def __getattr__(s,n):
        f=getattr(s.d,n)
        def g(xy,*a,**k):
            if 'width' in k: k['width']=max(1,_s(k['width']))
            f(_c(xy),*a,**k)
        return g
def icon(name):
    def f(fn):
        im=Image.new('RGBA',(18,18));fn(_Draw(im));I[name]=outline(im);return fn
    return f
def P(d,c,pts): d.polygon(pts,fill=C(c))
def E(d,c,b): d.ellipse(b,fill=C(c))
def R_(d,c,b): d.rectangle(b,fill=C(c))
def L(d,c,pts,w=1): d.line(pts,fill=C(c),width=w)
def D_(d,c,pts): d.point(pts,fill=C(c))

@icon('rice')
def _(d):
    E(d,'ffffff',[3,3,20,15]); 
    for x,y in((6,6),(10,4),(14,7),(17,6),(8,9),(12,8),(15,10),(5,10),(19,10)): L(d,'d8dae6',[(x,y),(x+1,y)])
    d.chord([2,3,21,21],0,180,fill=C('5f9fe0')); R_(d,'ffffff',[2,11,21,12]); R_(d,'4a80c4',[8,21,15,22]); L(d,'8ec2f2',[(5,15),(7,18)])
@icon('egg')
def _(d):
    E(d,'f6dcb8',[5,5,18,21]); P(d,'f6dcb8',[(5,13),(8,5),(11,2),(13,2),(16,6),(18,13)])
    L(d,'fff4e2',[(8,8),(8,11)],2); D_(d,'fff4e2',[(10,5)]); L(d,'e0bc90',[(16,16),(13,20)],2)
@icon('onion')
def _(d):
    P(d,'e8963c',[(11,3),(12,3),(13,6),(19,10),(21,14),(19,19),(15,21),(8,21),(4,19),(2,14),(4,10),(10,6)])
    L(d,'b8661e',[(11,6),(7,11),(6,16),(8,21)]); L(d,'b8661e',[(12,6),(12,21)]); L(d,'b8661e',[(12,6),(16,11),(17,16),(15,21)])
    L(d,'ffc878',[(9,10),(8,13),(8,16)]); L(d,'c89858',[(11,2),(10,1)]); L(d,'e8d0a0',[(9,22),(14,22)])
@icon('carrot')
def _(d):
    P(d,'f58a2c',[(13,6),(18,8),(19,11),(5,21),(3,22),(2,21),(4,17),(9,9)])
    L(d,'ffb05c',[(12,8),(5,17)]); 
    for p in([(9,11),(11,13)],[(14,9),(16,11)],[(7,16),(8,17)],[(13,13),(14,14)]): L(d,'c8601a',p)
    P(d,'57a846',[(15,8),(13,2),(16,4),(18,1),(19,5),(23,4),(21,8),(22,11),(17,9)]); L(d,'357a30',[(16,8),(18,4)]); L(d,'357a30',[(17,8),(21,6)])
@icon('ham')
def _(d):
    E(d,'e8838c',[2,8,19,20]); E(d,'f7aeb2',[4,9,18,17]); E(d,'fbd0d0',[7,11,10,13]); E(d,'fbd0d0',[13,13,15,14])
    E(d,'e8838c',[6,3,22,14]); E(d,'f7aeb2',[8,4,20,12]); E(d,'fbd0d0',[11,6,14,8]); D_(d,'fbd0d0',[(17,9),(16,10),(10,9)])
@icon('butter')
def _(d):
    P(d,'ffe782',[(3,11),(8,6),(21,6),(16,11)]); R_(d,'ffd23c',[3,12,16,18]); P(d,'e0a81c',[(17,11),(21,7),(21,14),(17,18)])
    R_(d,'e8ecf4',[9,12,16,19]); P(d,'ffffff',[(9,11),(14,6),(21,6),(16,11)]); P(d,'c4c9da',[(17,11),(21,7),(21,15),(17,19)]); L(d,'e05050',[(12,14),(12,17)],2)
@icon('ketchup')
def _(d):
    P(d,'e03c3c',[(10,6),(13,6),(17,10),(17,21),(15,22),(8,22),(6,21),(6,10)]); R_(d,'ffffff',[10,2,13,5]); R_(d,'c4c9da',[13,2,13,5])
    R_(d,'fff0d0',[7,12,16,18]); E(d,'e03c3c',[9,13,14,17]); L(d,'3f8c3c',[(10,13),(13,13)]); L(d,'ff8a80',[(8,9),(8,10)])
@icon('pan')
def _(d):
    E(d,'3c3a46',[1,7,17,22]); E(d,'777a8c',[3,9,15,19]); L(d,'a8acbc',[(5,12),(7,10)])
    L(d,'3c3a46',[(14,10),(17,7)],3); L(d,'8a5a3a',[(16,8),(21,3)],3); L(d,'b47a50',[(17,6),(20,3)])
@icon('flour')
def _(d):
    P(d,'f4e2bc',[(5,7),(18,7),(21,21),(19,22),(4,22),(2,21)]); P(d,'fff2d6',[(5,7),(7,2),(16,2),(18,7)]); L(d,'d8be8c',[(5,7),(18,7)],2)
    L(d,'b08850',[(11,19),(11,11)]); 
    for y in(11,13,15): P(d,'e8a82c',[(11,y),(8,y-1),(9,y+1)]); P(d,'e8a82c',[(12,y),(15,y-1),(14,y+1)])
    E(d,'e8a82c',[10,9,12,11])
@icon('sugar')
def _(d):
    R_(d,'ffffff',[4,6,19,21]); P(d,'e6e6ee',[(4,6),(6,2),(17,2),(19,6)]); L(d,'b9bccb',[(4,6),(19,6)]); R_(d,'ff9ab4',[4,10,19,16])
    for x in(7,13): R_(d,'ffffff',[x,11,x+3,15]); R_(d,'ffd8e2',[x,11,x+3,11])
    D_(d,'b9bccb',[(7,19),(10,18),(15,20),(17,18)])
@icon('milk')
def _(d):
    P(d,'ffffff',[(5,9),(9,4),(15,4),(18,8),(18,22),(5,22)]); R_(d,'5f9fe0',[9,1,15,4]); P(d,'d8dcea',[(14,9),(15,4),(18,8),(18,22),(14,22)])
    L(d,'b9bccb',[(5,9),(14,9)]); R_(d,'5f9fe0',[5,13,13,19]); E(d,'ffffff',[7,14,11,18]); R_(d,'4a80c4',[14,13,18,19])
@icon('cream')
def _(d):
    P(d,'ffffff',[(3,9),(20,9),(13,22),(10,22)]); P(d,'e4e6f0',[(15,9),(20,9),(13,22),(12,22)])
    E(d,'ffffff',[3,5,11,11]); E(d,'ffffff',[11,5,20,11]); E(d,'ffffff',[7,2,16,9]); L(d,'d8dae6',[(7,7),(13,5),(17,8)]); R_(d,'ff9ab4',[9,21,14,23]); L(d,'ff9ab4',[(6,13),(16,13)])
@icon('berry')
def _(d):
    P(d,'ec4050',[(3,9),(7,6),(16,6),(20,9),(19,15),(14,21),(11,22),(8,20),(4,15)])
    P(d,'55a446',[(4,6),(9,6),(11,2),(13,6),(19,5),(16,9),(12,7),(8,10),(8,8)]); L(d,'357a30',[(11,3),(13,1)])
    for p in((7,11),(11,12),(15,11),(9,15),(13,15),(17,13),(11,18)): D_(d,'ffd860',[p])
    L(d,'ff8890',[(5,10),(5,13)])
@icon('whisk')
def _(d):
    for b in([5,1,18,15],[8,1,15,15],[10,1,13,15]): d.ellipse(b,outline=C('9298ac'))
    R_(d,'c4c9da',[9,13,14,15]); R_(d,'ff9ab4',[10,15,13,22]); L(d,'ffc4d4',[(10,16),(10,21)])
@icon('oven')
def _(d):
    R_(d,'c4c9da',[1,4,22,21]); R_(d,'9298ac',[1,4,22,7]); 
    for x in(4,8): E(d,'ffffff',[x,4,x+2,6])
    R_(d,'e0404c',[17,5,20,6]); R_(d,'ffffff',[4,9,19,10]); R_(d,'4a3438',[4,12,19,19]); E(d,'ffb43c',[7,14,16,18]); R_(d,'4a3438',[7,17,16,19]); R_(d,'ffd870',[8,16,15,16])
@icon('potato')
def _(d):
    P(d,'c89656',[(3,11),(7,6),(12,5),(19,5),(22,9),(21,15),(16,19),(9,20),(4,18),(2,15)])
    L(d,'e4bc80',[(6,9),(10,7),(14,7)],2); L(d,'a87438',[(8,19),(16,18),(20,14)],2)
    for x,y in((8,12),(15,10),(13,15),(18,13)): L(d,'7c5024',[(x,y),(x+1,y)]); D_(d,'e4bc80',[(x,y+1)])
@icon('meat')
def _(d):
    P(d,'f7e0d0',[(2,13),(4,8),(10,7),(14,3),(20,3),(23,8),(21,15),(16,19),(8,21),(4,19)])
    P(d,'d84850',[(4,13),(6,10),(11,9),(15,5),(19,5),(21,9),(19,14),(15,17),(8,19),(5,17)])
    L(d,'f7b8b0',[(7,15),(10,13),(13,14),(16,11)]); L(d,'f7b8b0',[(10,17),(12,16)]); E(d,'f7e0d0',[16,7,19,10]); D_(d,'d8b8a8',[(17,8)])
@icon('curry')
def _(d):
    R_(d,'f0b828',[3,4,20,21]); R_(d,'c8342c',[3,4,20,9]); R_(d,'ffe8a0',[6,6,17,7])
    d.chord([5,8,18,20],0,180,fill=C('ffffff')); E(d,'a86420',[5,12,18,16]); R_(d,'e8e8ee',[6,19,17,20]); E(d,'ffffff',[6,11,11,15]); D_(d,'f58a2c',[(14,13),(15,14)])
@icon('pot')
def _(d):
    R_(d,'ff8fa8',[4,10,19,20]); P(d,'ff8fa8',[(4,20),(19,20),(17,22),(6,22)]); R_(d,'c4c9da',[3,8,20,9])
    d.chord([4,4,19,13],180,360,fill=C('dfe2ec')); R_(d,'4a3438',[10,2,13,3]); R_(d,'9298ac',[1,12,3,14]); R_(d,'9298ac',[20,12,22,14])
    L(d,'ffc4d4',[(6,12),(6,18)]); L(d,'d85c7c',[(17,12),(17,20)],2)
@icon('mush')
def _(d):
    R_(d,'f4e4c4',[9,13,14,21]); R_(d,'d8c094',[13,13,14,21])
    d.chord([2,4,21,22],180,360,fill=C('7c4a2c')); R_(d,'b98858',[3,13,20,14])
    L(d,'f6e2bc',[(8,8),(15,8)]); L(d,'f6e2bc',[(11,6),(12,11)],2); L(d,'f6e2bc',[(7,11),(9,9)]); L(d,'f6e2bc',[(15,9),(17,11)])
@icon('toad')
def _(d):
    R_(d,'f8ecd0',[9,12,14,21]); R_(d,'d8c094',[13,12,14,21])
    d.chord([2,3,21,23],180,360,fill=C('e8303c'))
    for b in([5,8,8,11],[10,4,13,6],[15,7,18,10],[11,10,13,12]): E(d,'ffffff',b)
    R_(d,'ffffff',[7,16,16,17])
@icon('tofu')
def _(d):
    P(d,'fffdf2',[(2,9),(9,4),(21,6),(15,11)]); P(d,'f4eeda',[(2,10),(15,12),(15,21),(2,18)]); P(d,'d8d0b8',[(16,12),(21,7),(21,16),(16,21)])
@icon('cabbage')
def _(d):
    P(d,'b8dc68',[(5,8),(4,4),(7,4),(8,1),(11,3),(13,1),(15,3),(18,2),(18,5),(21,7),(19,10),(20,15),(17,20),(14,22),(9,22),(6,19),(3,14),(4,11)])
    P(d,'e8f2a0',[(7,8),(9,4),(12,6),(15,4),(17,9),(16,18),(8,18),(6,13)])
    P(d,'fbfbee',[(9,22),(8,18),(10,13),(8,9),(11,11),(12,6),(13,11),(16,9),(14,14),(15,18),(14,22)])
    L(d,'d4dcb8',[(11,13),(11,21)]); L(d,'d4dcb8',[(13,15),(13,21)])
    P(d,'8cc050',[(3,12),(6,13),(9,19),(10,22),(6,19),(4,16)]); P(d,'8cc050',[(20,11),(18,14),(15,19),(14,22),(17,20),(19,17)])
    L(d,'e8f2a0',[(4,13),(8,19)]); L(d,'e8f2a0',[(19,13),(16,19)])
@icon('leek')
def _(d):
    L(d,'ffffff',[(3,20),(12,11)],4); L(d,'d8dcc8',[(5,21),(13,13)]); L(d,'b8dc78',[(11,12),(14,9)],4)
    L(d,'58a040',[(13,10),(20,2)],3); L(d,'3c8030',[(14,11),(22,8)],3); L(d,'6cb450',[(12,9),(13,2)],3)
    L(d,'e8d0a0',[(2,20),(1,22)]); L(d,'e8d0a0',[(3,21),(3,23)]); L(d,'e8d0a0',[(2,22),(4,21)])
@icon('garlic')
def _(d):
    P(d,'fbf4e6',[(11,2),(13,2),(13,7),(18,10),(21,14),(20,18),(16,21),(8,21),(4,18),(3,14),(6,10),(11,7)])
    L(d,'d4c0a8',[(11,7),(8,12),(8,17),(10,21)]); L(d,'d4c0a8',[(13,7),(16,12),(16,17),(14,21)]); L(d,'c8a0b8',[(5,14),(5,17)]); L(d,'c8a0b8',[(19,14),(19,17)])
    for x in(9,12,15): L(d,'b89870',[(x,22),(x,23)])
@icon('broth')
def _(d):
    P(d,'f2f4fa',[(9,6),(14,6),(18,10),(18,22),(5,22),(5,10)]); R_(d,'e0404c',[9,2,14,5]); P(d,'e8b860',[(6,11),(17,11),(17,21),(6,21)])
    R_(d,'fff6dc',[6,13,17,18]); d.chord([8,12,15,18],0,180,fill=C('a86830')); L(d,'e8b860',[(9,14),(14,14)]); L(d,'ffe0a0',[(7,11),(7,12)])
@icon('soy')
def _(d):
    P(d,'3a2420',[(10,6),(13,6),(13,8),(17,12),(18,22),(5,22),(6,12),(10,8)]); R_(d,'e0404c',[8,2,15,5]); R_(d,'ff7878',[8,2,15,2])
    R_(d,'fff0d0',[7,13,16,18]); E(d,'c8342c',[9,13,14,18]); L(d,'fff0d0',[(10,15),(13,15)]); L(d,'8c5a48',[(8,10),(7,12)])
@icon('salmon')
def _(d):
    P(d,'f8845c',[(2,14),(8,7),(17,5),(22,8),(21,13),(14,19),(6,20),(2,18)])
    for p in([(7,10),(10,17)],[(11,7),(15,15)],[(15,6),(19,12)],[(3,15),(5,19)]): L(d,'ffd4c0',p)
    L(d,'c85838',[(3,19),(13,19),(21,13)])
@icon('tea')
def _(d):
    R_(d,'f4f4fa',[4,9,17,20]); P(d,'f4f4fa',[(4,20),(17,20),(15,22),(6,22)]); d.arc([14,11,22,18],270,90,fill=C('c4c9da'),width=2)
    E(d,'9cc848',[4,7,17,11]); L(d,'d0e890',[(7,8),(10,8)]); R_(d,'6a98d0',[4,15,17,16])
    L(d,'b9bccb',[(8,1),(7,3),(9,5)]); L(d,'b9bccb',[(13,1),(12,3),(14,5)])
@icon('nori')
def _(d):
    P(d,'1e4030',[(4,3),(20,4),(19,21),(3,20)]); 
    for x,y in((6,6),(10,5),(14,8),(17,6),(8,10),(12,12),(16,14),(5,14),(9,16),(13,18),(17,18),(7,19),(15,4),(11,9)): D_(d,'3c6c4c',[(x,y)])
    L(d,'5c8c6c',[(5,5),(8,4)])
@icon('sesame')
def _(d):
    d.chord([2,5,21,22],0,180,fill=C('f4f4fa')); R_(d,'8a5a3a',[7,21,16,22]); E(d,'d8c8b0',[2,10,21,17]); E(d,'e8c890',[4,7,19,15])
    for x,y in((7,10),(10,8),(13,10),(9,12),(15,11),(12,13),(17,12),(6,12),(14,8)): L(d,'fff4dc',[(x,y),(x+1,y)]); D_(d,'a87840',[(x,y+1)])
@icon('wasabi')
def _(d):
    E(d,'eceef6',[1,15,22,22]); P(d,'9ccc58',[(5,18),(7,13),(9,13),(10,8),(12,6),(14,9),(16,11),(17,14),(19,18),(12,20)])
    L(d,'c8e890',[(11,9),(10,13),(8,16)]); L(d,'74a838',[(14,11),(15,15),(17,18)]); D_(d,'74a838',[(11,15),(13,17),(9,18)])
@icon('kettle')
def _(d):
    d.arc([6,2,17,14],180,360,fill=C('4a3438'),width=2); E(d,'c4c9da',[4,8,19,22]); R_(d,'c4c9da',[5,19,18,21])
    P(d,'c4c9da',[(5,15),(1,8),(3,7),(7,11)]); R_(d,'9298ac',[7,8,16,9]); E(d,'4a3438',[10,5,13,8]); L(d,'ffffff',[(7,12),(6,16)],2); L(d,'9298ac',[(17,12),(17,19)],2)
@icon('salt')
def _(d):
    P(d,'eef2fa',[(7,8),(16,8),(18,22),(5,22)]); R_(d,'c4c9da',[7,3,16,8]); L(d,'ffffff',[(8,4),(8,6)])
    for x in(9,11,13,15): D_(d,'4a3438',[(x,4)])
    R_(d,'5f9fe0',[6,13,17,17]); L(d,'ffffff',[(9,15),(14,15)]); D_(d,'b9bccb',[(8,20),(11,19),(14,20)])
@icon('pepper')
def _(d):
    R_(d,'c4c9da',[10,1,13,3]); E(d,'8a4c28',[7,3,16,10]); P(d,'8a4c28',[(9,8),(14,8),(13,12),(16,19),(16,21),(7,21),(7,19),(10,12)])
    R_(d,'5c3018',[7,21,16,22]); R_(d,'c4c9da',[9,11,14,12]); L(d,'c88858',[(9,5),(9,7)]); L(d,'c88858',[(9,17),(9,19)])
@icon('oil')
def _(d):
    R_(d,'3c6c30',[9,1,14,4]); P(d,'e8c830',[(10,5),(13,5),(13,8),(17,11),(17,22),(6,22),(6,11),(10,8)])
    R_(d,'f8f4d8',[7,13,16,19]); E(d,'6c9c38',[9,14,12,18]); E(d,'3c6c30',[12,14,15,17]); L(d,'fff0a0',[(8,10),(7,12)])
@icon('rosemary')
def _(d):
    L(d,'7c5c38',[(3,22),(13,11),(18,3)])
    for x,y in((6,19),(8,16),(11,13),(13,10),(15,8),(17,5)):
        L(d,'3c7c40',[(x,y),(x-4,y-3)],2); L(d,'58985c',[(x,y),(x+4,y-1)],2)
    L(d,'58985c',[(18,3),(19,1)],2)
@icon('tongs')
def _(d):
    L(d,'c4c9da',[(10,3),(5,18)],2); L(d,'9298ac',[(13,3),(18,18)],2); E(d,'c4c9da',[8,1,15,6]); E(d,'777a8c',[10,3,13,5])
    E(d,'dfe2ec',[2,17,8,22]); E(d,'c4c9da',[15,17,21,22]); D_(d,'777a8c',[(3,22),(5,22),(17,22),(19,22)])
@icon('sauce')
def _(d):
    P(d,'6c3420',[(10,6),(13,6),(17,11),(18,22),(5,22),(6,11)]); R_(d,'e8a828',[9,2,14,5])
    R_(d,'fff0d0',[7,12,16,19]); E(d,'c8342c',[8,13,15,18]); L(d,'fff0d0',[(10,15),(13,15)]); L(d,'b06848',[(8,9),(7,11)])
@icon('mayo')
def _(d):
    P(d,'fff0b8',[(10,7),(13,7),(17,12),(18,17),(16,22),(7,22),(5,17),(6,12)]); P(d,'e0404c',[(9,7),(14,7),(13,4),(12,1),(11,1),(10,4)])
    R_(d,'e0404c',[7,13,16,17]); E(d,'fff0b8',[9,13,14,17]); L(d,'ffffff',[(8,9),(7,11)])
@icon('bonito')
def _(d):
    rnd=random.Random(3)
    E(d,'eceef6',[1,15,22,22])
    for cx,cy,c in((7,15,'d89070'),(15,15,'c87c5c'),(11,12,'eca888'),(16,9,'e09878'),(7,10,'f0b898'),(12,7,'f4c4a4'),(11,16,'e8a080')):
        P(d,c,[(cx-5,cy),(cx-2,cy-3),(cx+1,cy-1),(cx+4,cy-4),(cx+4,cy),(cx+1,cy+2),(cx-2,cy+1)]); L(d,'ffe0cc',[(cx-2,cy-1),(cx+1,cy)])
I['spatula24']=I.get('spatula')
@icon('crumbs')
def _(d):
    P(d,'eab868',[(1,21),(4,16),(7,14),(10,10),(13,11),(16,14),(19,16),(22,21),(20,22),(3,22)])
    rnd=random.Random(5)
    for i in range(34):
        y=rnd.randint(12,20);x=rnd.randint(12-(y-9),12+(y-9))
        x=max(3,min(20,x)); R_(d,rnd.choice(['f8d898','c88c40','ffe8b8']),[x,y,x+1,y])
    for x,y in((4,8),(18,7),(12,4),(20,12),(2,13)): R_(d,'d8a050',[x,y,x+1,y+1])
@icon('noodle')
def _(d):
    for i,x in enumerate(range(7,17,2)):
        L(d,'f4cc50',[(x,2),(x,22)]); L(d,'d8a428',[(x+1,2+i%2),(x+1,21+i%2)])
    R_(d,'2c6c48',[6,10,17,14]); R_(d,'ffffff',[9,11,14,13])
@icon('tomato')
def _(d):
    E(d,'ec4438',[2,7,21,22]); P(d,'4c9c40',[(5,7),(10,7),(10,3),(13,6),(17,4),(15,8),(19,10),(13,9),(12,12),(10,9),(5,11),(8,8)]); L(d,'357a30',[(12,6),(13,2)],2)
    E(d,'ff9080',[5,11,8,14]); d.arc([3,7,20,21],10,80,fill=C('b82c28'),width=2)
@icon('basil')
def _(d):
    L(d,'3c7c30',[(12,23),(12,12)],2)
    P(d,'4ca03c',[(11,17),(4,16),(1,10),(4,8),(9,10),(12,15)]); P(d,'58b444',[(13,15),(15,9),(20,8),(23,11),(20,16),(13,18)])
    P(d,'6cc454',[(12,13),(8,8),(9,3),(13,1),(16,4),(16,9)])
    L(d,'a8e088',[(12,12),(12,4)]); L(d,'a8e088',[(10,15),(4,11)]); L(d,'a8e088',[(14,15),(20,11)])
@icon('danmuji')
def _(d):
    L(d,'ffd420',[(5,17),(19,3)],5); L(d,'fff080',[(4,16),(18,2)]); L(d,'e0a800',[(7,18),(20,5)])
    for x,y in((5,19),(9,21)): E(d,'ffd420',[x-3,y-3,x+3,y+2]); E(d,'fff080',[x-1,y-1,x+1,y])
@icon('spinach')
def _(d):
    for p in([(12,19),(5,13),(2,6),(5,4),(9,7),(12,13)],[(12,19),(12,8),(9,3),(12,1),(16,2),(16,8),(14,15)],[(13,19),(16,11),(20,7),(22,9),(21,15),(17,18)]): P(d,'2f7c38',p)
    L(d,'8cc870',[(11,17),(5,7)]); L(d,'8cc870',[(12,16),(12,4)]); L(d,'8cc870',[(13,17),(20,10)])
    for p in([(10,23),(11,17)],[(12,23),(12,17)],[(15,23),(13,17)]): L(d,'b8dc88',p,2)
    R_(d,'e88090',[10,22,15,23])
@icon('sesameoil')
def _(d):
    R_(d,'e8b830',[10,1,13,4]); P(d,'9c5418',[(10,5),(13,5),(13,9),(16,12),(16,22),(7,22),(7,12),(10,9)])
    R_(d,'fff0c0',[8,13,15,19]); 
    for x,y in((10,15),(12,17),(13,14)): R_(d,'c89848',[x,y,x+1,y])
    L(d,'d89850',[(8,11),(8,12)])
@icon('mat')
def _(d):
    R_(d,'c8cc70',[2,4,21,20])
    for x in range(3,22,3): L(d,'8c9c40',[(x,4),(x,20)]); L(d,'e8ec9c',[(x-1,4),(x-1,20)])
    for y in(7,12,17): L(d,'f8f0d0',[(2,y),(21,y)])
@icon('syrup')
def _(d):
    d.arc([13,9,21,18],270,90,fill=C('e0a060'),width=2); P(d,'c8741c',[(8,7),(14,7),(17,11),(17,21),(15,22),(6,22),(5,20),(5,11)])
    R_(d,'e8ecf4',[8,3,14,6]); R_(d,'c4c9da',[6,2,9,3]); R_(d,'fff0d0',[7,12,15,18])
    P(d,'d8481c',[(11,13),(12,15),(14,14),(13,16),(11,17),(9,16),(8,14),(10,15)]); L(d,'f0a850',[(7,9),(6,11)])
@icon('powder')
def _(d):
    R_(d,'e0404c',[6,5,17,21]); E(d,'c4c9da',[6,2,17,7]); E(d,'dfe2ec',[8,3,15,6]); E(d,'9298ac',[6,19,17,22])
    E(d,'ffffff',[8,9,15,17]); d.chord([9,10,14,16],180,360,fill=C('e8a850')); R_(d,'e8a850',[9,13,14,14])
@icon('ricecake')
def _(d):
    for x0,y0,x1,y1 in((3,9,13,3),(5,16,19,7),(10,21,21,13)):
        L(d,'f8f2e4',[(x0,y0),(x1,y1)],5); E(d,'f8f2e4',[x0-2,y0-2,x0+2,y0+2]); E(d,'ffffff',[x1-2,y1-2,x1+2,y1+2]); d.ellipse([x1-2,y1-2,x1+2,y1+2],outline=C('c8b8a0')); L(d,'d8ccb8',[(x0+1,y0+2),(x1,y1+2)])
@icon('fishcake')
def _(d):
    L(d,'c89860',[(3,23),(20,2)]); 
    for pts in([(8,5),(17,4),(19,10),(10,11)],[(5,11),(15,10),(16,16),(7,17)],[(3,16),(11,15),(13,20),(5,22)]):
        P(d,'e0a458',pts); L(d,'f4cc88',[pts[0],pts[1]]); L(d,'b47430',[pts[3],pts[2]])
    for x,y in((11,7),(15,8),(9,13),(12,15),(7,19)): D_(d,'b47430',[(x,y)])
    L(d,'c89860',[(17,6),(21,1)])
@icon('gochujang')
def _(d):
    P(d,'d8282c',[(3,8),(20,8),(19,22),(4,22)]); R_(d,'a81820',[2,3,21,7]); L(d,'ff6860',[(3,4),(20,4)])
    R_(d,'fff0d0',[6,11,17,19]); P(d,'e8383c',[(8,13),(11,12),(13,15),(16,17),(12,18),(9,16)]); L(d,'3f8c3c',[(8,13),(7,11)],2)
@icon('chili')
def _(d):
    P(d,'d83030',[(3,6),(10,3),(19,6),(22,12),(20,19),(12,22),(4,19),(2,13)])
    rnd=random.Random(9)
    for i in range(30):
        x,y=rnd.randint(5,18),rnd.randint(7,18); R_(d,rnd.choice(['ff6848','a81818','f89048']),[x,y,x+1,y])
    for x,y in((8,9),(14,13),(10,16),(17,10)): D_(d,'ffe8b0',[(x,y)])
@icon('blueberry')
def _(d):
    for b in([2,10,13,21],[11,9,22,20],[7,3,17,13]):
        E(d,'3c4c9c',b); cx,cy=(b[0]+b[2])//2,(b[1]+b[3])//2
        d.ellipse(b,outline=C('2a3470')); R_(d,'8c9cdc',[b[0]+2,b[1]+3,b[0]+3,b[1]+4]); 
        for p in((cx,cy-2),(cx-2,cy),(cx+2,cy),(cx-1,cy+2),(cx+1,cy+2)): D_(d,'1c2250',[p])
@icon('sock')
def _(d):
    P(d,'8cc4a0',[(10,2),(19,2),(18,15),(14,19),(9,22),(4,21),(2,18),(4,15),(10,12)])
    R_(d,'ffffff',[10,2,19,5]); L(d,'e0505c',[(10,3),(19,3)]); P(d,'5c9878',[(2,18),(4,15),(8,19),(7,22),(4,21)]); P(d,'5c9878',[(13,13),(18,12),(18,15),(14,18)])
@icon('bone')
def _(d):
    L(d,'f4f0e4',[(3,12),(18,12)],2); P(d,'f4f0e4',[(16,12),(17,6),(23,12),(17,18)]); D_(d,'4a2e26',[(19,10),(19,11)])
    for x in(7,10,13): L(d,'f4f0e4',[(x+1,6),(x,12),(x+1,18)],2)
    P(d,'f4f0e4',[(1,6),(4,11),(4,13),(1,18),(2,12)])
@icon('slipper')
def _(d):
    P(d,'8890d0',[(2,16),(4,12),(12,9),(19,11),(22,15),(22,18),(18,21),(6,21),(2,19)])
    R_(d,'c8b090',[3,19,21,20]); P(d,'ff9ab4',[(10,10),(14,5),(19,6),(22,14),(18,16),(13,14)]); L(d,'ffc4d4',[(13,8),(18,8)],2); L(d,'6870b0',[(3,16),(9,14)])
@icon('soap')
def _(d):
    P(d,'ff9ab8',[(3,13),(6,11),(19,11),(22,13),(22,19),(19,22),(6,22),(3,20)]); L(d,'ffd0dc',[(6,13),(18,13)],2); L(d,'d86888',[(7,18),(17,18)])
    for b in([4,4,10,10],[11,2,15,6],[14,6,19,11],[9,8,13,12]): E(d,'d8f4ff',b); D_(d,'ffffff',[(b[0]+2,b[1]+1)]); d.arc(b,0,100,fill=C('90c8e8'))

@icon('chili')
def _(d):
    d.chord([2,6,21,22],0,180,fill=C('f4f4fa')); R_(d,'9298ac',[7,21,16,22]); E(d,'c4c9da',[2,11,21,17])
    P(d,'d82c28',[(4,14),(8,10),(11,7),(15,10),(19,14),(15,16),(8,16)])
    for x,y in((8,13),(11,10),(13,13),(10,15),(15,14),(12,8)): R_(d,'ff7848',[x,y,x+1,y]); D_(d,'a01414',[(x,y+1)])
    P(d,'d83030',[(17,5),(20,3),(22,6),(19,10),(15,11),(18,8)]); L(d,'3f8c3c',[(20,3),(21,1)],2)
@icon('cream')
def _(d):
    P(d,'ffffff',[(5,8),(16,8),(16,22),(5,22)]); P(d,'d8dcea',[(16,8),(19,6),(19,20),(16,22)])
    P(d,'ffffff',[(5,8),(8,4),(16,4),(16,8)]); P(d,'d8dcea',[(16,8),(16,4),(19,6)]); R_(d,'ff9ab4',[8,2,16,4])
    R_(d,'ff9ab4',[5,16,16,19]); E(d,'fff0d0',[7,10,14,15]); E(d,'fff0d0',[9,8,12,12]); L(d,'e8c890',[(8,13),(13,11)])
@icon('knife')
def _(d):
    P(d,'c4c9da',[(9,8),(17,8),(22,11),(18,14),(13,16),(9,17)]); L(d,'f6f9fd',[(10,8),(17,8),(22,11)]); L(d,'9298ac',[(10,16),(13,15),(18,13),(21,11)])
    R_(d,'2e282c',[1,8,8,12]); L(d,'5c5258',[(1,8),(8,8)]); D_(d,'e4e7ee',[(3,10),(6,10)])
@icon('spatula')
def _(d):
    P(d,'c4c9da',[(4,2),(19,2),(18,11),(14,13),(9,13),(5,11)]); L(d,'f6f9fd',[(4,2),(19,2)])
    for x in(8,12,15): L(d,'4a2e26',[(x,4),(x,9)])
    R_(d,'9298ac',[11,13,12,16]); P(d,'ce8e42',[(10,15),(13,15),(14,21),(13,22),(10,22),(9,21)])

# hand placed pixel grids
def grid(name,pal,rows):
    w=max(len(r) for r in rows)
    im=Image.new('RGBA',(w+2,18))
    for y,r in enumerate(rows):
        for x,ch in enumerate(r):
            if ch in pal: im.putpixel((x+1,y+(18-len(rows))//2),C(pal[ch]))
    I[name]=outline(im)
grid('spinach',{'d':'23662e','g':'3c9440','l':'8fcb6c','s':'c4e294','p':'d8607a'},[
"......dggd......",
".....dgggggd....",
".ddd.dgglggd.dd.",
"dggggdgglggddggd",
"dgglggdglggdgggd",
".dgglgdglgdgglgd",
".dggglggllgglgd.",
"..dggglgllglggd.",
"...ddgglsllgdd..",
".....dsslssd....",
"......sslss.....",
"......slsls.....",
".......ppp......",
"........p......."])
grid('egg',{'o':'eab47c','l':'f8d8ac','w':'fff4e4','d':'c98c56'},[
"....ooo....",
"...llooo...",
"..lwwlooo..",
".lwwlloooo.",
".lwlllooooo",
"llwllooooood",
"llllloooood",
"lllloooooodd",
"ollooooooodd",
".oooooooodd.",
"..oooooodd..",
"....dddd...."])
grid('sesameoil',{'y':'f0c030','k':'a87810','b':'7a3c0c','m':'a85c14','h':'d89440','c':'ffe468','r':'d03028','w':'fff6d0'},[
".....yyyk.....",
".....yyyk.....",
"......mb......",
"......hb......",
".....hmmb.....",
"....hmmmmb....",
"...hmmmmmmb...",
"...cccccccc...",
"...ccrrrrcc...",
"...cwrrrrwc...",
"...ccrrrrcc...",
"...cccccccc...",
"...hmmmmmmb...",
"....bbbbbb...."])
grid('danmuji',{'y':'ffd21c','l':'fff07c','d':'e0a400','w':'fff8c0'},[
"...........lyy..",
".........llyyyd.",
".......llyyyyyd.",
".....llyyyyyydd.",
"...llyyyyyydd...",
"..lyyyyyydd.....",
".lyyyyydd.......",
".yyyydd..llll...",
".dyydd.llwwwwll.",
"..dd..lwwyyyywwl",
"......lwyyllyywl",
"......ywwyyyywwy",
"......dyywwwwyyd",
"........dddddd.."])
grid('mush',{'b':'6e3c20','m':'8e5430','h':'ac7048','c':'f6e6c4','s':'e8cc98','d':'c8a470','g':'d8b888'},[
".....mmmmmm.....",
"...hhmmccmmmm...",
"..hhmmmccmmmmm..",
".hhmcccmcmcccmm.",
".hmmmccccccmmmbb",
"hmmmmmmccmmmmmbb",
"mmmmmcccmcccmbbb",
"bmmmmmmmmmmmbbbb",
".gggggggggggggg.",
"..dddscccssddd..",
".....sccssd.....",
".....cccssd.....",
".....cccsdd.....",
"......sssd......"])
grid('tofu',{'t':'ffffff','l':'f6f0da','r':'ddd2ae','e':'c4b690'},[
".......tttt.....",
"....tttttttttt..",
".ttttttttttttttt",
"eeetttttttttteee",
"llleeetttteeerrr",
"llllllleeerrrrrr",
"lllllllleerrrrrr",
"lllllllleerrrrrr",
"lllllllleerrrrrr",
"llllllllee rrrrr".replace(' ','r'),
".llllllleerrrrr.",
"....llllee rr...".replace(' ','r')])
# original pot, only a little wider
def _widen(im,cols):
    px=[]
    for x in range(im.width): px+= [x]*(2 if x in cols else 1)
    o=Image.new('RGBA',(len(px),im.height))
    for i,x in enumerate(px): o.paste(im.crop((x,0,x+1,im.height)),(i,0))
    return o
_b=I['pot'].getbbox();_m=(_b[0]+_b[2])//2
I['pot']=_widen(I['pot'],{_m-4,_m-3,_m+2,_m+3})
grid('meat',{'r':'c83440','m':'e05058','d':'96202c','f':'fff0e4','g':'e8c8b4'},[
"......ffffff....",
"....ffmmmmmmff..",
"..ffmmmfmmmmmmf.",
".fmmmffmmmfmmmmf",
"fmmmmmmmfffmmmmf",
"fmfmmmmfmmmmffmf",
"fmmfffffmmmfmmrf",
"fmmmmfmmmffmmrrf",
"gfmmmmmmfmmmrrfg",
"dgffmmmmmmrrffg.",
"ddggffrrrrffgg..",
".dddggffffgg....",
"...dddgggg......"])
grid('pepper',{'k':'2c2428','g':'686068','j':'e8ecf6','s':'b8c0d4','c':'4a3628','b':'2e2018','h':'8a6c50','w':'fff6e0'},[
"....gggggg......",
"....kkkkkk......",
"....kkkkkk......",
"...jjssssss.....",
"..jchcbchcbs....",
"..jwwwwwwwws....",
"..jwbbwwbbws....",
"..jwwwwwwwws....",
"..jhcbchcbcs....",
"..jcbchcbchs.bh.",
"..jbchcbchcsbcbb",
"...ssssssss..bbh",
])
@icon('cheese')
def _(d):
    P(d,'ffd850',[(2,13),(19,4),(22,10),(22,19),(2,21)]); P(d,'fff090',[(2,13),(19,4),(22,10)]); L(d,'e0a81c',[(2,13),(22,10)])
    for b in([5,15,9,19],[14,13,18,17],[11,18,13,20]): E(d,'d89810',b)
grid('spinach',{'d':'1f5c2a','g':'37903c','l':'9cd676','s':'d0ea9c','p':'d8506e'},[
".......ddd......",
"......dgggd.....",
".dd...dglgd..dd.",
"dgggd.dglgd.dggd",
"dgglgddglgddlggd",
".dgglgdglgdglgd.",
"..dgglg.l.glgd..",
"...ddgl.l.lgd...",
"......l.l.l.....",
"......sslss.....",
".......sss......",
".......sss......",
"......pppps.....",
".......pp......."])
grid('egg',{'o':'eab47c','l':'f8d8ac','w':'fff4e4','d':'c98c56'},[
".....oo.....",
"....llooo...",
"...lwwlooo..",
"..llwlooooo.",
"..lwllooooo.",
".llwlloooooo",
".llllooooooo",
".lllooooooo d".replace(' ','o')[:12],
".olloooooood",
".ooooooooood",
"..oooooooodd"[:12],
"...oooooodd.",
".....dddd..."])
grid('pepper',{'k':'2c2428','g':'686068','j':'e8ecf6','s':'b8c0d4','c':'4a3628','b':'2e2018','h':'8a6c50','w':'fff6e0','r':'c8342c'},[
"....gggggg......",
"....kkkkkk......",
"....kkkkkk......",
"...jjssssss.....",
"..jchcbchcbs....",
"..jbcbhcbhcs....",
"..jwwwwwwwws....",
"..jwrrrrrrws....",
"..jwwwwwwwws....",
"..jcbchcbchs.bh.",
"..jbchcbchcsbcbb",
"...ssssssss..bbh",
])
grid('tofu',{'t':'ffffff','l':'f8f3e0','r':'ddd3b0','e':'c2b48c'},[
".......tt.......",
".....tttttt.....",
"...tttttttttt...",
".tttttttttttttt.",
"leetttttttttteer",
"llleetttttteerrr",
"llllleettteerrrr",
"llllllleeerrrrrr",
"lllllllleerrrrrr",
"lllllllleerrrrrr",
"lllllllleerrrrrr",
".lllllllleerrrr.",
"...llllllerrr...",
".....llller.....",
])
grid('knife',{'h':'f8fbff','s':'c6ccdc','e':'8e98b0','g':'a8aec0','b':'2e282c','l':'6a5c60','r':'e8ebf2','w':'8a5434','n':'b87c4c'},[
"...................hh.",
"................hhhse.",
".............hhhssse..",
"..........hhhsssssse..",
"........ghssssssssee..",
"......gggsssssssee....",
"....lbbggsssssee......",
"..llbrbbgssee.........",
".lbrbbbb.ee...........",
"lbbbbb................",
"bbbb..................",
])
grid('sugar',{'w':'ffffff','s':'e4e7f0','d':'bcc2d4','p':'ff8fa8','q':'d8607c'},[
"...wwwwwwwww....",
"...sdsdsdsds....",
"..wwwwwwwwwss...",
"..wwwwwwwwwsd...",
"..pppppppppqq...",
"..pwwpwwpwpqq...",
"..pwppwpwwpqq...",
"..pppppppppqq...",
"..wwwwwwwwwsd...",
"..wwwwwwwwwsdwww",
"..wwwwwwkwwwwsdd".replace('k','d'),
"..ssssssdwsdwsdd",
"........dwsddsdd",
"........ddd.ddd.",
])
grid('flour',{'k':'d8a860','l':'f0cc8c','d':'b0803c','w':'ffffff','s':'e2e4ec','y':'e89c1c','b':'8c5c24'},[
"...llllllllk....",
"...kdkdkdkdd....",
"....lkkkkkd.....",
"...llkkkkkkd....",
"..llwwwwwwkkd...",
"..lwwwyywwwkd...",
"..lwyywywyywd...",
"..lwwyybyywwd...",
"..lwyywbwyywd...",
"..lwwyybyywwd...",
"..lwwwwbwwwkd...",
"..llwwwwwwkkd.w.",
"..lkkkkkkkkkdwws",
"...dddddddddwwss",
])
grid('powder',{'r':'d8343c','d':'a81c28','h':'ff6c68','s':'c4c9da','l':'f0f2f8','g':'9298ac','w':'ffffff','y':'ffd860','b':'c88838','o':'e8a850'},[
"....llllll......",
"..llssssssss....",
"..gggggggggg....",
"..hrrrrrrrrd....",
"..hrwwwwwwrd....",
"..hwwooowwwd....",
"..hwoooooowd....",
"..hwbbbbbbwd....",
"..hwwwwwwwwd....",
"..hrwwwwwwrd.ww.",
"..hrrrrrrrrdwwws",
"..gssssssssgssss",
"...gggggggg..gg.",
])
grid('knife',{'h':'f8fbff','s':'c6ccdc','e':'8e98b0','g':'a8aec0','b':'2e282c','l':'6a5c60','r':'e8ebf2'},[
"........ghhhhhhhhh......",
"llllllllgsssssssssshh...",
"bbrbbrbbgsssssssssssshh.",
"bbbbbbbbgssssssssssssssh",
"bbbbbbbbgsssssssssssee..",
".bbbbbb.gssssssssseee...",
"........gsssssseee......",
"........geeeeee.........",
])
grid('sugar',{'w':'ffffff','s':'e4e7f0','d':'aab2c8','p':'ff8fa8','q':'d8607c','k':'4a2e26'},[
"..wwwwwwwww.....",
"..sdsdsdsds.....",
".wwwwwwwwwss....",
".wwwwwwwwwsd....",
".pppppppppqq....",
".pwwpwwpwpqq....",
".pwppwpwwpqq....",
".pppppppppqq....",
".wwwwwwwkkkkkk..",
".wwwwwwwkwwwsk..",
".wwwwwwwkwwwdk..",
".sssskkkkkksdkkk",
".....kwwskkkkwwk",
".....ksddk..ksdk",
".....kkkkk..kkkk",
])
grid('knife',{'h':'f8fbff','s':'c6ccdc','e':'8e98b0','g':'a8aec0','b':'2e282c','l':'6a5c60','r':'e8ebf2'},[
"llllllllghhhhhhhhhh.....",
"bbrbbrbbgsssssssssshhhh.",
"bbbbbbbbgssssssssssssssh",
"bbbbbbbbgssssssssssseee.",
".bbbbbb.gsssssssseee....",
"........gssssseee.......",
"........geeeee..........",
])
grid('sugar',{'w':'ffffff','s':'e4e7f0','d':'aab2c8','p':'ff8fa8','q':'d8607c'},[
"..wwwwwwwww.....",
"..sdsdsdsds.....",
".wwwwwwwwwss....",
".wwwwwwwwwsd....",
".pppppppppqq....",
".pwwpwwpwpqq....",
".pwppwpwwpqq....",
".pppppppppqq....",
".wwwwwwwwwsd....",
".wwwwwwwwwsd....",
".sssssssssd.....",
"................",
])
# two sugar cubes standing in front, each with its own outline
def _cube(im,x,y):
    d=ImageDraw.Draw(im);d.rectangle([x,y,x+5,y+5],fill=INK)
    d.rectangle([x+1,y+1,x+4,y+4],fill=C('ffffff'));d.line([(x+4,y+1),(x+4,y+4)],fill=C('c4cade'));d.line([(x+1,y+4),(x+4,y+4)],fill=C('c4cade'))
_cube(I['sugar'],8,11);_cube(I['sugar'],12,12)
def canvas(name,w=18):
    def f(fn):
        im=Image.new('RGBA',(w,18));fn(ImageDraw.Draw(im),im);I[name]=im;return fn
    return f
# tteok: three short rice cakes stacked, round cut face on the right
@canvas('ricecake')
def _(d,im):
    def rod(x,y):
        d.rectangle([x+1,y,x+10,y+5],fill=INK);d.rectangle([x,y+1,x+11,y+4],fill=INK)
        d.rectangle([x+1,y+1,x+8,y+4],fill=C('fbf6ea'));d.line([(x+2,y+4),(x+8,y+4)],fill=C('d9ccb2'));d.line([(x+2,y+1),(x+7,y+1)],fill=C('ffffff'))
        d.rectangle([x+9,y+1,x+10,y+4],fill=C('ebe0c8'));d.line([(x+9,y+2),(x+9,y+3)],fill=C('ffffff'))
    rod(0,10);rod(6,11);rod(3,5)
grid('fishcake',{'o':'e2a050','l':'f8cc80','d':'b06c28','s':'c8a070','t':'8a6038'},[
".......ss.......",
"...llloosooo....",
"..loooooooooo...",
"...dddoooooood..",
".......lloooooo.",
"...llooooooodd..",
"..loooooooddd...",
"..odooooo.......",
"...dddooooool...",
"......lloooooo..",
"....lloooooodd..",
"...loooooddd....",
"...dddssdd......",
".......ss.......",
".......tt.......",
])
grid('gochujang',{'r':'d4262c','d':'a01420','h':'ff6860','w':'fff2d8','g':'3f8c3c','c':'e8383c','y':'ffd860'},[
"..hhhhhhhhhhhhhhhh..",
".rrrrrrrrrrrrrrrrrr.",
".dddddddddddddddddd.",
"..rrrrrrrrrrrrrrrd..",
"..rhwwwwwwwwwwwwrd..",
"..rhwwwwwwggwwwwrd..",
"..rhwwwwwccgwwwwrd..",
"..rhwwwwcccwwwwwrd..",
"..rhwwccccwwwwwwrd..",
"..rhwccwwwwwwwwwrd..",
"..rhyyyyyyyyyyyyrd..",
"...rrrrrrrrrrrrdd...",
"...dddddddddddddd...",
])
grid('sugar',{'w':'ffffff','s':'e6e9f4','d':'bcc3da','k':'4a2e26','y':'ffe27a'},[
".....kkkkkk.....",
".....kwwwsk...y.",
".....kwwwdk..yyy",
".....kwsddk...y.",
".....ksdddk.....",
".kkkkkkkkkkkkk..",
".kwwwwsk.kwwwsk.",
".kwwwwdk.kwwwdk.",
".kwwwsdk.kwwsdk.",
".kwwsddk.kwsddk.",
".ksddddk.ksdddk.",
".kkkkkkk.kkkkkk.",
])
grid('broth',{'g':'e8f4fa','h':'ffffff','e':'a8c4d4','o':'e8a838','l':'f8cc60','d':'c07c18','r':'d8404c'},[
"..hhhhhhhhhhh...",
"..gggggggggggee.",
"..hggggggggge.e.",
"..hllllllllle..e",
"..hoorrrooooe..e",
"..hoooooooooe..e",
"..hoorrooooooe.e",
"..hoooooooooeee.",
"..hoorrrooooe...",
"..hoooooooooe...",
"..hddddddddde...",
"...eeeeeeeee....",
])
grid('chili',{'r':'d8242c','h':'f8603c','d':'a0141c','w':'c88850','l':'e8b074','b':'8c5428','g':'3f8c3c'},[
"..............g.",
".......hh....gg.",
"......hrrr..hr..",
".....rhrrrr.rr..",
"....hrrrdrrrrd..",
"...rrrhrrrrhr...",
"..rrdrrrrdrrrrd.",
".llllllllllllll.",
".wwwwwwwwwwwwww.",
"..wwwwwwwwwwwb..",
"...wwwwwwwwwb...",
"....bbbbbbbb....",
])
grid('soy',{'k':'2a1814','b':'4a261c','h':'8c5444','r':'d8303c','q':'ff7070','w':'fff2d8','c':'c8342c','s':'eef0f6','e':'b8bed0'},[
"....qqrr........",
"....rrrr........",
".....bk.........",
".....bk.........",
"....hbbk........",
"...hbbbbk.......",
"..hbbbbbbk......",
"..wwwwwwww......",
"..wccccccw......",
"..wcwwwwcw......",
"..wccccccw......",
"..wwwwwwww......",
"..hbbbbbbkssssss",
"..hbbbbbbkskkkks",
"..bbbbbbbk.eeee.",
])
# outline the ones drawn pixel by pixel above
