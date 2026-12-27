# Missing-ingredient dishes, redrawn from the original drawing code (nothing is erased afterwards).
# draw(dish, missing) -> 48x32 sprite; with nothing missing it matches the game's art.
import json,base64,io,random,math,re
from PIL import Image,ImageDraw
K=(74,46,38,255);W=(255,255,255,255);PL=(225,232,245,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
def new(w=48,h=32):
    im=Image.new("RGBA",(w,h));return im,ImageDraw.Draw(im)
def outline(im,col=K):
    a=im.load();o=im.copy();p=o.load()
    for y in range(32):
        for x in range(48):
            if not a[x,y][3] and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=col
    return o
def plated(fn,plate=True):
    im,d=new()
    if plate:d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=PL)
    fn(d);return outline(im)
def on(im,fn,edge=K):
    l,d=new();fn(d);im.alpha_composite(outline(l,edge))
A=json.load(open('a.json'))
def art(k):return Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[-1]))).convert('RGBA')
def patched(file,reps,ns=None):
    s=open(file).read()
    for a,b in reps:
        assert a in s,(file,a)
        s=s.replace(a,b,1)
    ns={} if ns is None else ns;exec(s,ns);return ns
def pyfunc(file,name,last=True):
    s=open(file).read();i=(s.rindex if last else s.index)('def '+name+'(')
    m=re.compile(r'\n(?=\S)').search(s,i+4);return s[i:m.start() if m else len(s)]
def redo(file,name,reps,env=None):
    s=pyfunc(file,name)
    for a,b in reps:
        assert a in s,(name,a)
        s=s.replace(a,b,1)
    ns={'Image':Image,'ImageDraw':ImageDraw,'random':random,'math':math,'W':W,'K':K};ns.update(env or {});exec(s,ns);return ns[name]

def friedrice(m):
    reps=[]
    if 'ham' in m:reps.append(("bit(x,y,(232,104,118,255),(255,170,176,255))","pass"))
    if 'carrot' in m:reps.append(("bit(x,y,(238,116,34,255),(255,176,96,255))","pass"))
    if 'egg' in m:reps.append(("        d.ellipse([x,y,x+4,y+2],fill=(255,196,30,255));d.line([(x+1,y),(x+2,y)],fill=(255,236,120,255))","        pass"))
    if 'leek' in m:reps.append(("d.point([(x,y),(x+1,y)],fill=(86,158,62,255));d.point((x+1,y+1),fill=(150,204,100,255))","pass"))
    f=redo('dishes2.py','friedrice',reps)
    im,d=new();d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=PL)
    # egg fried rice turns pale without the egg
    f(d)
    if 'egg' in m:
        sw={(255,238,170,255):C('fffaf0'),(250,214,112,255):C('f2e8d4'),(228,176,78,255):C('d8c8a8'),(255,250,214,255):C('ffffff'),(255,232,160,255):C('fff6e4'),(198,142,58,255):C('c4b490')}
        im.putdata([sw.get(p,p) for p in im.getdata()])
    return outline(im)

def om(m):
    f=redo('spr.py','om',[] if 'ketchup' not in m else [
     ("d.line([(14,20),(18,15),(21,19),(25,13),(28,18),(32,14),(35,19)],fill=(216,36,36,255),width=2)",
      "d.arc([13,11,34,24],20,80,fill=(255,222,80,255));d.arc([11,9,37,27],130,170,fill=(255,236,130,255))"),
     ("d.line([(18,15),(19,16)],fill=(255,120,100,255));d.line([(25,13),(26,14)],fill=(255,120,100,255))","pass")])
    return plated(f)

def cake(m):
    src=open('cakes3.py').read().split("A['cake']=")[0]
    if 'cream' in m:   # bare sponge, strawberries straight on top
        src=src.replace("'berry':('fffcf8','f2e2e4','d0a8ac','e8404e')","'berry':('ffdc8c','eab860','c88c40','e8404e')")
        src=src.replace("for x in range(10,39,4):   # bead border round the bottom","for x in ():")
        src=src.replace("        swirl(x,y)\n","")
        src=src.replace("    part_ = None","")
        src=src.replace("    c.arc([8,9,39,20],0,180,fill=C(edge))\n","    c.ellipse([10,10,37,18],fill=C('f4bc62'));c.arc([8,9,39,20],0,180,fill=C(edge));c.line([(9,20),(16,23),(31,23),(38,20)],fill=C('fff0c0'))\n")
    if 'berry' in m:
        src=src.replace("        top[i](x,y-3 if top[i] is berry else y-2)","        pass")
    ns={'W':W,'K':K,'Image':Image,'ImageDraw':ImageDraw,'outline':lambda im,c=K:outline(im,c),'new':new}
    exec(src,ns);return ns['_cake3']('berry')

def currydish(m):
    cols={'potato':((232,190,96,255),(252,224,150,255),(180,132,52,255)),'carrot':((236,112,34,255),(255,160,80,255),(176,72,20,255)),'meat':((120,62,34,255),(160,96,56,255),(84,40,24,255))}
    order=['potato','potato','carrot','carrot','meat','meat']
    have=[k for k in cols if k not in m]
    shapes=[[(24,14),(29,13),(30,18),(25,19)],[(32,18),(37,17),(37,21),(33,22)],[(31,13),(35,14),(34,17),(30,16)],[(25,20),(29,20),(29,23),(26,23)],[(31,21),(34,23),(31,24),(29,23)],[(36,15),(39,18),(37,19),(35,17)]]
    def fn(d):
        rice='rice' not in m
        if rice:
            d.ellipse([18,13,41,26],fill=(150,92,26,255));d.ellipse([19,13,40,24],fill=(184,122,34,255));d.arc([21,15,38,23],20,150,fill=(214,158,58,255))
            r=random.Random(4);d.ellipse([6,13,26,26],fill=(250,248,238,255));d.ellipse([9,9,23,20],fill=(250,248,238,255))
            for i in range(34):
                x,y=r.randint(9,23),r.randint(11,23);d.line([(x,y),(x+1,y)],fill=(222,218,200,255))
            for x,y in((11,12),(14,11),(9,17),(16,15)):d.point((x,y),fill=(255,255,255,255))
            pos=shapes
        else:      # a whole plate of curry, chunks spread across it
            d.ellipse([7,11,40,27],fill=(150,92,26,255));d.ellipse([9,11,38,25],fill=(184,122,34,255))
            d.arc([11,13,35,23],20,150,fill=(214,158,58,255));d.arc([14,13,30,19],200,300,fill=(214,158,58,255))
            pos=[[(x+dx,y+dy) for x,y in p] for p,(dx,dy) in zip(shapes,((-13,0),(-9,-2),(-9,0),(-10,-1),(-4,-1),(-1,2)))]
        for i,p in enumerate(pos):
            k=order[i]
            if k in m:
                if not have:continue
                k=have[i%len(have)]
            c,h,s=cols[k];d.polygon(p,fill=c);d.line(p[:2],fill=h);d.line(p[2:4],fill=s)
    return plated(fn)

# ---- hot pot: whatever is left is laid out again so the pot is always full
def _p_cabbage(d,x,y):
    d.ellipse([x,y,x+9,y+5],fill=C('b2d66c'));d.ellipse([x+1,y,x+8,y+3],fill=C('c8e488'));d.line([(x+2,y+3),(x+7,y+1)],fill=C('f8fae0'),width=2)
def _p_meat(d,x,y):
    d.ellipse([x,y,x+8,y+5],fill=C('b84846'));d.line([(x+2,y+1),(x+6,y+1)],fill=C('e07870'));d.line([(x+1,y+3),(x+6,y+2)],fill=C('f8b0a8'))
def _p_tofu(d,x,y):
    d.rectangle([x+1,y,x+7,y+5],fill=C('fffcec'));d.line([(x+1,y+5),(x+7,y+5)],fill=C('dccea8'));d.line([(x+7,y+1),(x+7,y+4)],fill=C('eee4c4'))
def _p_mush(d,x,y):
    d.ellipse([x,y-1,x+8,y+6],fill=C('7a4622'));d.ellipse([x+1,y-1,x+7,y+4],fill=C('9a5c2e'))
    d.line([(x+2,y),(x+6,y+3)],fill=C('fceac0'));d.line([(x+6,y),(x+2,y+3)],fill=C('fceac0'))
def nabe(m):
    have=[(k,f) for k,f in(('mush',_p_mush),('cabbage',_p_cabbage),('tofu',_p_tofu),('meat',_p_meat)) if k not in m]
    if not({'mush','cabbage','tofu','meat'}&set(m)) and 'leek' not in m:return art('nabe')
    im,d=new();iron=C('3e3842');rim=C('6c6472')
    d.rectangle([1,15,5,19],fill=iron);d.rectangle([42,15,46,19],fill=iron)
    d.chord([4,3,43,31],0,180,fill=iron);d.ellipse([4,6,43,27],fill=rim);d.ellipse([6,8,41,25],fill=C('d6783c'))
    d.arc([8,10,39,23],30,150,fill=C('e89454'))
    im=outline(im)
    # nine seats, filled left to right in groups, one group per remaining ingredient
    seats=[(8,13),(11,8),(11,18),(20,7),(19,13),(21,18),(29,8),(31,13),(29,18)]
    if have:
        n=len(have)
        for i,(x,y) in sorted(enumerate(seats),key=lambda t:t[1][1]):
            f=have[i*n//len(seats)][1];on(im,lambda g:f(g,x,y),C('6a3418'))
    d=ImageDraw.Draw(im)
    if 'leek' not in m:
        for x,y in((18,11),(27,12),(17,18),(28,17)) if have else ((10,14),(16,11),(23,15),(30,12),(19,19),(28,19),(13,19),(33,17),(23,9)):
            d.line([(x,y+2),(x+3,y)],fill=C('eef6c8'),width=2);d.point([(x+3,y),(x+4,y)],fill=C('4e9842'))
    if not have:
        for x,y in((13,12),(26,9),(22,21),(34,15),(10,18)):d.ellipse([x,y,x+2,y+2],fill=C('fff0c8'))
    return im

# ---- ramen: noodles cover the whole bowl, toppings that are left are spread out over them
def ramen(m,soup=C('eed6a8'),hi=C('fff0d0')):
    if not({'egg','meat','leek','nori'}&set(m)):return art('ramen')
    im,d=new();red=C('ce2e2e');dk=C('921c20');rim=C('ffeed6')
    d.rectangle([17,28,30,30],fill=dk);d.chord([4,3,43,30],0,180,fill=red);d.arc([4,3,43,30],15,65,fill=dk,width=3)
    for x in(10,17,24,31):d.line([(x,23),(x+3,23),(x+3,25),(x+1,25)],fill=rim)
    d.ellipse([4,8,43,24],fill=rim);d.ellipse([6,9,41,22],fill=soup);d.arc([8,11,39,21],40,140,fill=hi)
    for y,x0,x1 in((12,13,33),(14,9,37),(16,8,39),(18,10,37),(20,15,33)):
        pts=[(x,y+(0,0,1,1)[(x+y)%4]) for x in range(x0,x1+1)]
        d.line(pts,fill=C('ffe282'))
        d.line([(x,b+1) for x,b in pts[2:-2]],fill=C('e6c06c'))
    if 'nori' not in m:
        d.polygon([(28,3),(36,4),(35,15),(27,14)],fill=C('1c3024'));d.line([(30,5),(29,12)],fill=C('466850'))
    def chashu(g,x,y):
        g.ellipse([x,y,x+10,y+7],fill=C('965234'));g.ellipse([x+1,y+1,x+9,y+6],fill=C('d68a68'))
        g.arc([x+2,y+2,x+8,y+5],180,360,fill=C('fad6be'));g.point([(x+4,y+4),(x+6,y+4)],fill=C('fad6be'))
    def egg(g,x,y):
        g.ellipse([x,y,x+10,y+8],fill=C('fffcf0'));g.ellipse([x+2,y+2,x+7,y+6],fill=C('ffa418'));g.point((x+3,y+3),fill=C('ffe68c'))
    def leek(g,pts):
        for x,y in pts:
            g.rectangle([x,y,x+1,y+1],fill=C('54a440'));g.point((x,y),fill=C('c4e896'))
    meat_ok='meat' not in m;egg_ok='egg' not in m
    if meat_ok and egg_ok:items=[(chashu,8,11),(chashu,13,9),(egg,29,12)]
    elif meat_ok:items=[(chashu,8,11),(chashu,13,9),(chashu,29,13),(chashu,24,15)]
    elif egg_ok:items=[(egg,9,11),(egg,29,12)]
    else:items=[]
    for f,x,y in sorted(items,key=lambda t:t[2]):on(im,lambda g:f(g,x,y),C('a86a3c'))
    d=ImageDraw.Draw(im)
    if 'leek' not in m:
        leek(d,((22,11),(24,13),(20,12),(23,9),(26,11),(12,19),(24,20)))
        if not meat_ok:leek(d,((19,14),(22,16),(25,15),(18,18),(21,19),(27,18)) if egg_ok else ((16,13),(19,15),(22,14),(25,16),(17,17),(21,18),(28,13),(31,16),(14,15),(28,19)))
    return outline(im)

def ocha(m):
    blue=C('486cac');dk=C('304c84');rim=C('f4f6fc');tea=C('b0c054');tl=C('ced87a')
    im,d=new()
    d.rectangle([17,28,30,30],fill=dk);d.chord([6,4,41,29],0,180,fill=blue);d.arc([6,4,41,29],20,70,fill=dk,width=3)
    for x in(11,17,23,29,35):d.line([(x,23),(x+2,26)],fill=rim);d.line([(x+2,23),(x,26)],fill=rim)
    d.ellipse([6,10,41,23],fill=rim)
    dry='tea' in m
    if not dry:d.ellipse([8,11,39,21],fill=tea);d.arc([10,13,37,20],30,150,fill=tl);d.chord([13,8,34,26],180,360,fill=C('fffffa'));d.ellipse([13,15,34,19],fill=C('fffffa'))
    else:d.ellipse([8,11,39,21],fill=C('f4f2e8'));d.chord([10,7,37,27],180,360,fill=C('fffffa'));d.ellipse([10,14,37,20],fill=C('fffffa'))
    for x,y in((16,14),(19,11),(29,13),(31,16),(21,17),(27,17),(15,17),(24,10),(12,16),(35,15)):
        if dry or x not in(12,35):d.point([(x,y),(x+1,y)],fill=C('d6dace'))
    salmon='salmon' not in m
    if salmon:
        d.polygon([(18,10),(22,6),(27,7),(30,11),(26,14),(20,13)],fill=C('f67a54'));d.line([(21,9),(24,12)],fill=C('ffc6aa'));d.line([(25,8),(28,11)],fill=C('ffc6aa'))
    if 'nori' not in m:
        lines=(((14,13),(19,17)),((17,13),(14,17)),((30,10),(33,15)),((33,12),(29,17)),((28,15),(32,18)))
        if not salmon:lines+=(((21,12),(25,15)),((27,11),(23,15)),((19,9),(17,13)))
        for a in lines:d.line(a,fill=C('1e342a'))
    if 'wasabi' not in m:
        y=4 if salmon else 8
        d.ellipse([23,y,27,y+4],fill=C('8ec64c'));d.point((24,y+1),fill=C('ceee8e'))
    if 'furikake' not in m:
        for x,y in((17,15),(23,15),(31,14),(25,17))+(() if salmon else ((21,11),(28,13),(24,13),(19,16))):d.point((x,y),fill=C('e2b258'))
    return outline(im)

def steak(m):
    if 'meat' in m:   # an empty plate with only the sides left on it
        def fn(d):
            if 'butter' not in m:
                d.polygon([(19,19),(24,17),(30,20),(25,22)],fill=C('ffd048'));d.polygon([(20,18),(25,16),(28,18),(23,20)],fill=C('fff096'))
            if 'rosemary' not in m:
                d.line([(29,19),(41,14)],fill=C('4a703a'))
                for x in(31,34,37,40):
                    y=19-(x-29)*5//12;d.line([(x,y),(x,y-3)],fill=C('689c4c'));d.line([(x,y),(x+3,y+1)],fill=C('548640'))
            if 'garlic' not in m:
                for x,y in((8,21),(12,24),(16,21)):
                    d.ellipse([x,y-2,x+4,y+1],fill=C('f6e0aa'));d.point([(x+1,y-1),(x+2,y-1)],fill=C('fff8dc'));d.point((x+3,y+1),fill=C('c48c46'))
        return plated(fn)
    reps=[]
    if 'butter' in m:
        reps+=[("d.polygon([(13,13),(19,11),(24,14),(18,17),(12,15)],fill=(255,208,72,255))","d.line([(12,11),(17,9),(22,10)],fill=hi)"),
               ("d.polygon([(15,10),(21,9),(22,12),(16,13)],fill=(255,240,150,255));d.line([(16,13),(22,12)],fill=(232,176,48,255))","pass")]
    if 'rosemary' in m:
        reps+=[("d.line([(29,13),(42,6)],fill=(74,112,58,255))","pass"),
               ("y=13-(x-29)*7//13;d.line([(x,y),(x,y-3)],fill=(104,156,76,255));d.line([(x,y),(x+3,y+1)],fill=(84,134,64,255))","pass")]
    if 'garlic' in m:reps+=[("((5,22),(10,25),(16,27))","()")]
    return plated(redo('dishes2.py','steak',reps))

def okono(m):
    def fn(d):
        d.ellipse([2,17,45,30],fill=W);d.ellipse([7,11,40,28],fill=C('d69642'))
        bare='sauce' in m
        d.ellipse([9,11,38,24],fill=C('ecb460') if bare else (110,70,40,255))
        if bare:
            for x,y in((13,17),(18,13),(24,21),(30,14),(33,19),(16,21),(27,18)):d.line([(x,y),(x+2,y)],fill=C('a0cc64'))
            for x,y in((12,15),(22,12),(29,22),(35,16),(20,19)):d.point([(x,y),(x+1,y)],fill=C('c48434'))
            d.arc([11,12,36,22],200,330,fill=C('fcd080'))
    s=pyfunc('spr.py','okono')
    DB=None
    ns={}
    ref=art('okono')
    DBc=ref.getpixel((11,16))
    def full(d):
        fn(d)
        if 'sauce' not in m:d.ellipse([9,11,38,24],fill=DBc)
        if 'mayo' not in m:
            for y in(13,17,21):d.line([(12,y),(18,y+3),(24,y),(30,y+3),(36,y)],fill=C('fffdf0') if 'sauce' in m else C('fff0c8'))
        if 'bonito' not in m:
            for x,y in((15,14),(27,12),(22,20),(32,18)):d.line([(x,y),(x+3,y-1)],fill=C('f0b996'),width=2)
        for x,y in((19,13),(25,17),(31,22),(14,20),(34,14)):d.point((x,y),fill=(150,200,100,255))
    im,d=new();full(d);return outline(im)

def hamburg(m):
    reps=[]
    if 'sauce' in m:
        reps+=[("d.ellipse([4,17,44,29],fill=sa);d.arc([7,18,41,28],20,100,fill=sh)","d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=(225,232,245,255))"),
               ("d.polygon([(11,15),(16,11),(32,11),(37,15),(35,21),(32,18),(28,22),(20,20),(16,23),(14,18)],fill=sa)","d.arc([12,12,36,22],30,150,fill=(206,134,66,255),width=2)")]
    if 'egg' in m:
        a="d.polygon([(13,12),(17,7),(23,8),(29,6),(34,10),(35,15),(30,17),(25,19),(18,17),(13,16)],fill=(255,252,240,255))"
        reps+=[(a,"d.ellipse([15,11,33,19],fill=(188,112,48,255))" if 'sauce' in m else "d.line([(17,13),(22,11),(27,12)],fill=(216,120,80,255),width=2);d.point([(30,13),(19,16)],fill=(240,160,120,255))"),
               ("d.line([(15,16),(20,17),(25,18),(30,16),(34,14)],fill=(222,210,190,255))","pass"),
               ("d.ellipse([19,7,28,15],fill=(255,170,24,255));d.ellipse([20,8,26,12],fill=(255,204,48,255));d.point([(21,9),(22,9),(21,10)],fill=(255,250,210,255))",
                "[d.line([(x,14),(x+3,19)],fill=(100,48,22,255),width=2) for x in(16,23,30)]" if 'sauce' in m else "pass")]
    return plated(redo('dishes3.py','hamburg',reps))

def pasta(m):
    if 'basil' not in m:return art('pasta')
    reps=[("d.polygon([(23,10),(19,8),(18,5),(22,5),(24,8)],fill=(56,128,54,255));d.polygon([(24,9),(26,5),(30,4),(30,7),(27,10)],fill=(92,168,74,255))","d.arc([17,6,31,16],190,340,fill=mid);d.arc([19,7,29,15],200,330,fill=lt)"),
          ("d.line([(20,6),(23,9)],fill=(150,200,100,255));d.line([(28,6),(25,9)],fill=(56,128,54,255))","pass")]
    return plated(redo('spr.py','pasta',reps))

def carbo(m):
    reps=[]
    if 'ham' in m:reps+=[("d.rectangle([x,y,x+3,y+1],fill=(196,74,62,255));d.line([(x,y+1),(x+3,y+1)],fill=(236,150,130,255))","d.arc([x-1,y-1,x+5,y+4],190,340,fill=mid)")]
    if 'pepper' in m:reps+=[("d.point((x,y),fill=(60,46,40,255))","pass")]
    return plated(redo('spr.py','carbo',reps))

def gimbap(m):
    cols={'danmuji':C('ffd43c'),'carrot':C('ff8c28'),'ham':(232,110,120,255),'spinach':C('5cb04c')}
    ref=art('gimbap')
    keys=list(cols)
    have=[k for k in keys if k not in m]
    cells=[]
    for i,k in enumerate(keys):
        cells.append(k if k in have else (have[i%len(have)] if have else None))
    if not({*keys}&set(m)):return ref
    def fn(d):
        for x,y in((8,16),(18,18),(28,16),(13,9),(23,9)):
            d.ellipse([x,y,x+11,y+9],fill=(34,62,48,255));d.ellipse([x+2,y+1,x+9,y+7],fill=W)
            for i,k in enumerate(cells):
                if k:d.rectangle([x+4+(i%2)*2,y+2+(i//2)*2,x+5+(i%2)*2,y+3+(i//2)*2],fill=cols[k])
            if not have:
                for p in((x+4,y+3),(x+7,y+4),(x+5,y+5)):d.point(p,fill=C('e0dcd0'))
    return plated(fn)

def pancake(m):
    src=pyfunc('pancakes.py','_stack')
    if 'syrup' in m:src=src.replace("layer(syrup,False)","pass")
    if 'butter' in m:src=src.replace("layer(lambda g:_butter(g,20,6))","pass")
    head=open('pancakes.py').read().split('def _souffle')[0]
    head=head.replace(pyfunc('pancakes.py','_stack'),src)
    def plate(d):d.ellipse([2,16,45,30],fill=W);d.ellipse([7,18,40,27],fill=(215,228,248,255))
    ns={'Image':Image,'ImageDraw':ImageDraw,'new':new,'outline':outline,'plate':plate,'D':{},'W':W,'K':K}
    exec(head,ns);ns['_cakes']('p',ns['_stack']);return ns['D']['p']

def gnocchi(m):
    if 'cream' not in m:return art('gnocchi')
    im,d=new();d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=PL)
    reps=[("d.ellipse([6,11,42,29],fill=(236,214,160,255));d.ellipse([8,12,40,27],fill=(255,246,214,255))","pass"),
          ("d.point([(x,y),(x+1,y)],fill=(255,255,250,255))","pass")]
    redo('dishes3.py','gnocchi',reps)(d);return outline(im)

def gingerbread(m):
    if 'sugar' not in m:return art('gingerbread')
    s=open('cookies.py').read().split('def cookiefail')[0]
    s=s.replace("'w':(255,255,255,255)}","'w':(206,134,62,255)}")
    ns={'Image':Image,'ImageDraw':ImageDraw,'outline':outline,'W':W,'K':K};exec(s,ns)
    im,d=new();d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=PL);im=outline(im)
    d=ImageDraw.Draw(im);d._image=im;ns['gingerbread'](d);return im

def tteok(m):
    reps=[]
    extra=[]
    if 'ricecake' in m:
        reps+=[("((11,18,17,15),(20,16,27,15),(30,15,35,18),(14,22,21,21),(25,19,31,22),(18,19,23,18),(32,22,36,20))","()"),
               ("([(23,20),(28,17),(29,23)],[(9,19),(14,20),(11,23)])",
                "()" if 'fishcake' in m else "([(10,17),(17,15),(14,22)],[(19,14),(27,15),(22,20)],[(30,15),(37,18),(31,21)],[(16,23),(22,21),(23,25)],[(26,21),(33,22),(28,25)])")]
    elif 'fishcake' in m:
        reps+=[("((11,18,17,15),","((23,21,28,19),(9,20,14,22),(11,18,17,15),")
               ,("([(23,20),(28,17),(29,23)],[(9,19),(14,20),(11,23)])","()")]
    if 'leek' in m:reps+=[("d.rectangle([x,y,x+1,y],fill=(140,204,90,255))","pass")]
    f=redo('spr.py','tteok',reps);im,d=new();f(d);return outline(im)

def roll(m):
    s=open('opts.py').read()+'\n'+open('opts2.py').read().split("exec(open('opts.py').read())",1)[-1]
    ns={'Image':Image,'ImageDraw':ImageDraw,'math':math,'W':W,'K':K}
    exec(open('opts2.py').read(),ns)
    pal=ns['PAL'][False]
    if 'cream' in m:
        # sponge only: the cream colours of the cut face become sponge
        keys={k:v for k,v in pal.items()}
        ref=ns['five'](False)
        sp=C('ffd470');ln=C('e8a840')
        sw={}
        for p in set(ref.getdata()):
            r,g,b,a=p
            if a and r>245 and g>232 and b>185 and p!=W and p!=PL:sw[p]=sp if b<235 else C('ffdc88')
        im=ref.copy();px=im.load()
        for y in range(32):
            for x in range(48):
                if px[x,y] in sw and (y<22 or x<26):px[x,y]=sw[px[x,y]]
        return im
    return ns['five'](False)

def ozoni(m):
    if not({'ricecake','fishcake','carrot','spinach'}&set(m)):return art('ozoni')
    im,d=new()
    R1,RD,gold=C('b82c28'),C('821a1c'),C('e8bc50')
    d.chord([6,1,41,30],0,180,fill=R1);d.chord([6,1,41,30],15,70,fill=RD);d.rectangle([16,29,31,31],fill=RD)
    for x in(12,19,26,33):d.point([(x,25),(x+1,24),(x+1,26),(x+2,25)],fill=gold)
    d.ellipse([5,8,42,23],fill=C('221818'));d.ellipse([7,9,40,21],fill=C('e4be64'));d.ellipse([9,10,38,20],fill=C('f6dc8e'))
    def mochi(g,x,y):
        g.rounded_rectangle([x,y,x+12,y+9],4,fill=C('fffaee'),outline=C('c8a064'))
        for a in((3,2,7,2),(8,5,11,5),(3,7,5,7)):g.line([(x+a[0],y+a[1]),(x+a[2],y+a[3])],fill=C('d08c3e'))
    def kama(g,x,y):
        g.chord([x,y,x+10,y+10],180,360,fill=C('f0748c'));g.rectangle([x+1,y+5,x+9,y+7],fill=W);g.line([(x+1,y+5),(x+9,y+5)],fill=C('ffbecc'))
    def car(g,x,y):
        for i,j in((0,2),(3,0),(3,4),(6,2),(3,2)):g.ellipse([x+i,y+j,x+i+3,y+j+2],fill=C('f07628'))
        g.point((x+4,y+3),fill=C('ffd678'))
    def spin(g,x,y):
        g.polygon([(x,y+2),(x+6,y),(x+9,y+3),(x+3,y+5)],fill=C('54a046'));g.line([(x+1,y+3),(x+8,y+2)],fill=C('307032'))
    draw={'ricecake':mochi,'fishcake':kama,'carrot':car,'spinach':spin}
    have=[k for k in draw if k not in m]
    seats=[(11,10),(25,9),(23,14),(12,15)]
    if have:
        chosen=[have[i%len(have)] for i in range(len(seats))] if len(have)<4 else have
        for (x,y),k in sorted(zip(seats,chosen),key=lambda t:t[0][1]):
            on(im,lambda g:draw[k](g,x,y),C('a87430'))
    else:
        d=ImageDraw.Draw(im);d.arc([12,11,35,19],30,150,fill=C('fff0b8'));d.arc([15,12,29,17],200,300,fill=C('fff0b8'))
    return outline(im)

def sandwich(m):
    ns={}
    exec(open('sandwich.py').read(),ns)
    idx={'lettuce':1,'tomato':2,'egg':3,'ham':5}
    lay=ns['L']['sand'];drop={idx[k] for k in m if k in idx}
    keep=[l for i,l in enumerate(lay) if i not in drop]
    fill=[i for i in range(1,len(lay)-1) if i not in drop]
    total=sum(w for w,*_ in lay);bread=lay[0][0]+lay[-1][0]
    inner=sum(lay[i][0] for i in fill)
    scale=(total-bread)/inner
    ns['L']['sand']=[lay[0]]+[(lay[i][0]*scale,)+tuple(lay[i][1:]) for i in fill]+[lay[-1]]
    return ns['draw']('sand')

def tendon(m):
    s=open('don.py').read()
    def rep(a,b):
        nonlocal s
        assert a in s,a;s=s.replace(a,b,1)
    if 'mush' in m:
        rep("l,d=layer();d.ellipse([7,12,18,17],fill=C('f0b030'))","l,d=crisp([(6,12),(9,6),(15,5),(21,9),(20,14),(10,16)],'e8a030',GOLD,41,20);d.line([(9,11),(13,9)],fill=C('f07820'));d.line([(15,12),(18,10)],fill=C('58a838'))")
    if 'mush' in m:   # the mushroom cap goes too: a second sweet-potato fry sits there
        i=s.index("    l,d=layer();d.chord([5,4,21,21]");j=s.index("    def ebi(",i)
        s=s[:i]+s[j:]
    if 'shrimp' in m:
        a=s.index("    ebi([(17,14)");b=s.index("    l,d=crisp([(8,18)",a)
        s=s[:a]+'''    for n,(pts,sd) in enumerate((([(17,13),(19,6),(24,4),(28,7),(27,12),(21,15)],51),([(27,13),(31,9),(38,10),(41,14),(36,18),(29,17)],52),([(19,16),(24,12),(30,15),(28,20),(21,20)],53))):
        l,d=crisp(pts,'f0b030',GOLD,sd,18)
        x,y=pts[0];d.line([(x+4,y-1),(x+8,y-3)],fill=C('f07820'));d.point([(x+5,y+2),(x+9,y)],fill=C('58a838'));put(im,l)
'''+s[b:]
    if 'egg' in m:rep("d.ellipse([11,15,16,19],fill=C('ffdc58'));d.point([(12,16),(13,16)],fill=C('fff4a8'));","")
    ns={};exec(s,ns);return ns['tendon']()

def jjajang(m):
    s=open('chinese.py').read()
    pal={'meat':('b87838','ecc078'),'potato':('d8b060','fff0b0')}
    have=[v for k,v in pal.items() if k not in m]+[('8a4824','c88050')]
    ns={};exec(s,ns)
    if 'meat' in m or 'potato' in m:
        def chunks(d,pts,seed):
            r=random.Random(seed)
            opts=[v for k,v in pal.items() if k not in m] or [('6a9c3c','a8d070')]
            for x,y in pts:
                c,l=r.choice(opts);d.rectangle([x,y,x+2,y+1],fill=C(c));d.line([(x,y),(x+1,y)],fill=C(l));d.point((x+2,y+2),fill=C('100600'))
        ns['chunks']=chunks
    if 'chunjang' in m:
        im,d=ns['_jbase']();ns['noodles'](d,[7,7,40,21],('d09428','f6cc58','ffec9c'),95,2)
        ns['chunks'](d,[(22,10),(29,11),(34,14),(25,15),(18,13),(30,17)],4);ns['cucumber'](d,10,8);return ns['_out'](im)
    return ns['jjajang']()

def jjamppong(m):
    s=pyfunc('chinese.py','jjamppong')
    ns={};exec(open('chinese.py').read(),ns)
    if 'chili' in m:   # white broth
        for a,b in(("'d02a18'","'ecdcb4'"),("'e4401c'","'f4e6be'"),("'ff7a28'","'fff4d8'"),("'f07a28'","'f6e4ae'"),("'7a1008'","'c8a868'")):s=s.replace(a,b)
    if 'shrimp' in m:s=s.replace("shrimp(18,4)","mussel(18,5,False)")
    if 'cabbage' in m:
        s=s.replace("for x,y in((22,13),(28,11),(17,11),(25,16),(34,11)):","for x,y in((22,13),(27,11),(18,12),(25,16),(34,12)):\n        d.line([(x,y+1),(x+2,y),(x+4,y+1),(x+5,y+1)],fill=_C('ffd870'));continue")
    exec(s,ns);return ns['jjamppong']()

def sushi(m):
    ns={};exec(open('sushi.py').read(),ns)
    s=pyfunc('sushi.py','sushi')
    ing={'toro':'tuna','salmon':'salmon','egg':'egg','shrimp':'shrimp'}
    kinds=['toro','salmon','egg','shrimp','white']
    have=[k for k in kinds if ing.get(k) not in m]
    new5=[k if k in have else have[(i*2+1)%len(have)] for i,k in enumerate(kinds)]
    s=s.replace("('toro','salmon','egg','shrimp','white')",repr(tuple(new5)))
    if new5[0]!='toro':s=s.replace("for x,y in((13,13),(15,12)):","for x,y in():")
    exec(s,ns);return ns['sushi']()

RULES={'friedrice':['egg','carrot','ham','leek'],'om':['ketchup'],'cake':['berry','cream'],'currydish':['rice','potato','carrot','meat'],
 'nabe':['mush','tofu','cabbage','meat','leek'],'ocha':['wasabi','salmon','nori','furikake','tea'],'steak':['rosemary','butter','garlic','meat'],
 'okono':['sauce','mayo','bonito'],'hamburg':['egg','sauce'],'pasta':['basil'],'carbo':['ham','pepper'],'gimbap':['danmuji','carrot','ham','spinach'],
 'pancake':['butter','syrup'],'gnocchi':['cream'],'ramen':['egg','meat','leek','nori'],'gingerbread':['sugar'],'tteok':['leek','fishcake','ricecake'],
 'roll':['cream'],'ozoni':['ricecake','fishcake','carrot','spinach'],'sandwich':['ham','egg','lettuce','tomato'],'tendon':['shrimp','mush','egg'],
 'jjajang':['chunjang','potato','meat'],'jjamppong':['shrimp','cabbage','chili'],'sushi':['tuna','salmon','egg','shrimp']}
def draw(d,miss):return globals()[d](set(miss))

# nothing collected at all: only the empty plate / bowl / tray is left
def empty(k):
    im,d=new()
    def plate():
        d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=PL);return outline(im)
    if k=='nabe':return nabe_empty()
    if k=='ramen':
        d.rectangle([17,28,30,30],fill=C('921c20'));d.chord([4,3,43,30],0,180,fill=C('ce2e2e'));d.arc([4,3,43,30],15,65,fill=C('921c20'),width=3)
        for x in(10,17,24,31):d.line([(x,23),(x+3,23),(x+3,25),(x+1,25)],fill=C('ffeed6'))
        d.ellipse([4,8,43,24],fill=C('ffeed6'));d.ellipse([6,9,41,22],fill=C('e2c8a4'));d.ellipse([9,12,38,22],fill=C('f4e0c0'));return outline(im)
    if k=='ocha':
        d.rectangle([17,28,30,30],fill=C('304c84'));d.chord([6,4,41,29],0,180,fill=C('486cac'));d.arc([6,4,41,29],20,70,fill=C('304c84'),width=3)
        for x in(11,17,23,29,35):d.line([(x,23),(x+2,26)],fill=C('f4f6fc'));d.line([(x+2,23),(x,26)],fill=C('f4f6fc'))
        d.ellipse([6,10,41,23],fill=C('f4f6fc'));d.ellipse([8,11,39,21],fill=C('d0d8ec'));d.ellipse([11,14,36,21],fill=C('e8ecf8'));return outline(im)
    if k=='ozoni':
        d.chord([6,1,41,30],0,180,fill=C('b82c28'));d.chord([6,1,41,30],15,70,fill=C('821a1c'));d.rectangle([16,29,31,31],fill=C('821a1c'))
        for x in(12,19,26,33):d.point([(x,25),(x+1,24),(x+1,26),(x+2,25)],fill=C('e8bc50'))
        d.ellipse([5,8,42,23],fill=C('221818'));d.ellipse([7,9,40,21],fill=C('4a2c2c'));d.ellipse([10,13,37,21],fill=C('6a3a34'));return outline(im)
    if k=='tteok':
        g1,g2,g3=C('64aa82'),C('488664'),C('b0e0c4')
        d.ellipse([2,14,45,30],fill=g2);d.ellipse([2,9,45,27],fill=g1);d.ellipse([6,11,41,25],fill=g2);d.ellipse([7,13,40,25],fill=C('8cc8a4'))
        for p in((4,17),(5,21),(12,11),(30,10),(42,16),(39,23),(10,25),(22,26),(35,26)):d.point(p,fill=g3)
        return outline(im)
    if k=='tendon':
        ns={};exec(open('don.py').read(),ns)
        im=ns['bowl']('46282a','2c181c','b8342c','5a2a20',('e8b84c','dot'))
        # drop the rice the base bowl carries
        d=ImageDraw.Draw(im);d.ellipse([9,14,39,21],fill=C('5a2a20'));d.ellipse([11,16,37,21],fill=C('743a2c'))
        d.ellipse([7,13,41,22],outline=K) if False else None
        d.ellipse([9,11,39,21],fill=C('b8342c'));d.ellipse([7,13,41,22],fill=C('5a2a20'));d.ellipse([11,16,37,21],fill=C('743a2c'));return im
    if k=='jjajang':
        ns={};exec(open('chinese.py').read(),ns);im,d=ns['_jbase']();return ns['_out'](im)
    if k=='jjamppong':
        ns={};exec(open('chinese.py').read(),ns);im,d=ns['_bowl']('4a3a3c','2e2428','c8a050','6a5658');d.ellipse([9,13,38,21],fill=C('7c686a'));return ns['_out'](im)
    if k=='sushi':
        ns={};exec(open('sushi.py').read(),ns);return ns['tray']()
    return plate()
def nabe_empty():
    im,d=new();iron=C('3e3842')
    d.rectangle([1,15,5,19],fill=iron);d.rectangle([42,15,46,19],fill=iron)
    d.chord([4,3,43,31],0,180,fill=iron);d.ellipse([4,6,43,27],fill=C('6c6472'));d.ellipse([6,8,41,25],fill=iron);d.ellipse([10,12,37,24],fill=C('50495a'))
    return outline(im)
