# every dish as a jeon: the dish itself pressed flat and pan fried, one design per menu
import random,math
from PIL import ImageChops
def _C(h,a=255):return tuple(int(h[i:i+2],16) for i in (0,2,4))+(a,)
def _jeon(dish):
    R=random.Random(sum(map(ord,dish)));im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.ellipse([0,8,47,31],fill=K);d.ellipse([1,9,46,30],fill=_C('fffaf4'));d.ellipse([5,13,42,28],fill=_C('e4d8d0'))
    base={'friedrice':'f2c65c','om':'ffd23c','cake':'f6d9a0','currydish':'d98a1c','nabe':'e2a23e','ocha':'b9bc6a','steak':'9a4e2a','okono':'d9892f','hamburg':'86441f','pasta':'e2602c','carbo':'f7df8e','gimbap':'f7c948','pancake':'e9a447','gnocchi':'f1cf74','ramen':'efb84a','gingerbread':'b06a2c','siryu':'c9842e','tteok':'e04a28','roll':'f2c878','tteokguk':'f0d488','ozoni':'ecc878','sandwich':'f0c474','tendon':'eab45a'}[dish]
    cake=Image.new('RGBA',(48,32));c=ImageDraw.Draw(cake)
    pts=[]
    for n in range(40):   # a slightly ragged edge, like batter in a pan
        a=n/40*2*math.pi;j=R.choice((0,0,1,1,2))*.5
        pts.append((23.5+(20+j)*math.cos(a),16+(10+j*.6)*math.sin(a)))
    c.polygon(pts,fill=_C(base))
    mask=cake.getchannel('A')
    top=Image.new('RGBA',(48,32));t=ImageDraw.Draw(top)
    def dots(col,n,w=2,h=1):
        for _ in range(n):
            x=R.randint(7,39);y=R.randint(9,23);t.rectangle([x,y,x+w-1,y+h-1],fill=_C(col))
    def chunk(x,y,w,h,col,hi=None,edge='6a3a1e'):
        t.rectangle([x,y,x+w,y+h],fill=_C(col),outline=_C(edge))
        if hi:t.line([(x+1,y+1),(x+w-1,y+1)],fill=_C(hi))
    def noodles(col,sh):
        for n in range(11):
            x=R.randint(5,34);y=R.randint(7,21);s=R.choice((0,180))
            t.arc([x,y+1,x+11,y+7],s,s+200,fill=_C(sh));t.arc([x,y,x+11,y+6],s,s+200,fill=_C(col))
    def egg(x,y):
        t.ellipse([x,y,x+9,y+7],fill=_C('fffdf6'),outline=_C('c99a50'));t.ellipse([x+3,y+2,x+6,y+5],fill=_C('ffac1c'));t.point((x+4,y+3),fill=_C('ffe08a'))
    def nori(x,y,w=6,h=8):
        t.polygon([(x+1,y),(x+w,y+1),(x+w-1,y+h),(x,y+h-1)],fill=_C('26392c'));t.line([(x+2,y+2),(x+w-2,y+3)],fill=_C('41604a'))
    def berry(x,y):
        t.ellipse([x,y,x+5,y+4],fill=_C('e2343f'),outline=_C('8e1c2a'));t.line([(x+1,y+2),(x+4,y+2)],fill=_C('ff9a9a'))
    def leaf(x,y,col='4f9a3e'):
        t.ellipse([x,y,x+5,y+3],fill=_C(col));t.line([(x+1,y+2),(x+4,y+1)],fill=_C('a9d478'))
    def zig(col,y,amp=3,x0=9,x1=38,w=1):
        p=[(x,y+(amp if (x//5)%2 else -amp)) for x in range(x0,x1+1,5)];t.line(p,fill=_C(col),width=w)
    if dish=='friedrice':
        dots('fff0b8',60);dots('e8862a',14,2,2);dots('5da246',14,2,1);dots('e8736a',9,3,2);dots('b9801e',10,1,1)
    elif dish=='om':
        t.ellipse([8,8,32,18],fill=_C('ffe266'));zig('d5281e',15,3,10,38,2)
    elif dish=='cake':
        t.ellipse([8,8,39,22],fill=_C('fffaf2'));t.arc([8,9,39,23],20,160,fill=_C('e8c890'))
        for x,y in((10,13),(20,8),(31,12),(19,17),(28,19)):berry(x,y)
    elif dish=='currydish':
        t.ellipse([6,11,30,24],fill=_C('a85c0e'));t.ellipse([9,13,24,20],fill=_C('c4770f'))
        for x,y in((12,11),(27,17),(19,19)):chunk(x,y,5,4,'f2cc6e','ffe6a6')
        for x,y in((21,11),(9,17),(33,12)):chunk(x,y,4,3,'ee7a22','ffa650')
        for x,y in((31,20),(15,16)):chunk(x,y,4,3,'8a4a2c','ac6a46','4a2414')
        dots('fff3c4',14,1,1)
    elif dish=='nabe':
        for x,y in((9,12),(27,19)):t.ellipse([x,y,x+9,y+5],fill=_C('d8eca0'));t.line([(x+2,y+3),(x+8,y+2)],fill=_C('f8ffe0'))
        for x,y in((19,9),(31,12),(13,19)):
            t.ellipse([x,y,x+8,y+6],fill=_C('8a5430'),outline=_C('4a2a18'));t.line([(x+2,y+3),(x+6,y+3)],fill=_C('f3ddb8'));t.line([(x+4,y+1),(x+4,y+5)],fill=_C('f3ddb8'))
        chunk(21,17,5,4,'fff6de','ffffff','c9a060');dots('4f9a3e',10,3,1);dots('b9503c',5,3,2)
    elif dish=='ocha':
        dots('f4f0d2',55);
        for x,y in((12,12),(26,17),(31,11)):chunk(x,y,6,3,'f58a62','ffc2a8','b8502e')
        for x,y in((19,9),(17,19),(35,17)):nori(x,y,3,5)
        dots('fff8e0',8,1,1);dots('2c3a26',10,1,1);t.ellipse([22,13,26,15],fill=_C('9cc85a'))
    elif dish=='steak':
        t.ellipse([8,9,39,23],fill=_C('7c3a1e'))
        for x in(10,17,24,31):t.line([(x,21),(x+8,10)],fill=_C('44200f'),width=2)
        chunk(21,13,5,3,'ffe478','fff6c0','c89a20');leaf(11,17,'3c6e34');t.line([(29,20),(37,15)],fill=_C('3c6e34'))
        for x in(30,33,36):t.line([(x,18),(x+1,16)],fill=_C('5a9a48'))
        dots('f4e2c8',10,1,1)
    elif dish=='okono':
        zig('4a2010',12,2,7,40,2);zig('4a2010',20,2,7,40,2);zig('fff6da',16,4,8,39,1);dots('f0b088',22,2,1);dots('4f9a3e',14,1,1)
    elif dish=='hamburg':
        t.ellipse([9,9,38,21],fill=_C('5a2410'));t.ellipse([13,10,32,16],fill=_C('8a3416'));t.line([(15,11),(23,10)],fill=_C('d8804a'))
        dots('b06a3a',16,2,1);leaf(27,13)
    elif dish=='pasta':
        noodles('ffc45a','b8361c')
        for x,y in((12,12),(29,18),(31,10)):t.ellipse([x,y,x+5,y+4],fill=_C('d62c20'));t.point((x+2,y+1),fill=_C('ff9a80'))
        leaf(20,13);leaf(24,11)
    elif dish=='carbo':
        noodles('fff2bc','d8a83a')
        for x,y in((12,11),(28,17),(30,11),(16,19)):chunk(x,y,4,2,'e8767a','ffb8b0','a84048')
        egg(19,11);dots('4a3a2a',16,1,1)
    elif dish=='gimbap':   # gimbap dipped in egg and fried, slice by slice
        for x,y in((9,9),(21,8),(31,11),(12,18),(25,18)):
            t.ellipse([x,y,x+10,y+8],fill=_C('26392c'));t.ellipse([x+1,y+1,x+9,y+7],fill=_C('fffaf0'))
            for dx,dy,col in((3,2,'ffd23c'),(6,3,'ee7a22'),(3,4,'3f8a3a'),(5,5,'e8767a')):t.rectangle([x+dx,y+dy,x+dx+1,y+dy+1],fill=_C(col))
    elif dish=='pancake':
        t.ellipse([9,9,38,21],fill=_C('f6bc5a'));t.ellipse([13,10,33,19],fill=_C('a2541a'));t.line([(31,17),(34,23)],fill=_C('a2541a'),width=2)
        chunk(20,11,6,4,'ffe478','fff8c8','c89a20')
    elif dish=='gnocchi':
        t.ellipse([8,10,39,23],fill=_C('fff0c4'))
        for x,y in((10,13),(18,9),(27,10),(33,15),(17,18),(26,18)):
            t.ellipse([x,y,x+7,y+5],fill=_C('f3c968'),outline=_C('b98428'));t.line([(x+2,y+2),(x+5,y+1)],fill=_C('fff0b0'))
        dots('5da246',9,1,1)
    elif dish=='ramen':
        noodles('ffe690','c4862a');egg(29,11);nori(8,9)
        t.ellipse([13,15,24,23],fill=_C('c07a50'),outline=_C('6a3a1e'));t.arc([15,16,22,21],0,300,fill=_C('f3d0b0'))
        dots('5da246',12,2,1)
    elif dish=='gingerbread':   # one big cookie pressed flat in the pan
        g=_C('e0a058');e=_C('6a3614')
        t.ellipse([18,8,29,16],fill=g,outline=e);t.polygon([(13,14),(34,14),(34,18),(29,18),(33,24),(27,24),(23,20),(20,24),(14,24),(18,18),(13,18)],fill=g,outline=e)
        for x,y in((21,11),(26,11)):t.rectangle([x,y,x,y+1],fill=_C('3c1c0a'))
        t.line([(22,13),(25,13)],fill=_C('fffaf0'));t.point([(23,17),(23,19)],fill=_C('e2343f'))
    elif dish=='siryu':   # the animal cookies, pressed into the batter
        e=_C('6a3614');ink=_C('3c1c0a');pink=_C('f59a9a')
        def face(x,y,kind,col):
            col=_C(col)
            if kind=='bunny':
                for ex in(x+1,x+6):t.ellipse([ex,y-4,ex+3,y+3],fill=col,outline=e);t.line([(ex+1,y-2),(ex+1,y)],fill=pink)
            elif kind=='bear':
                for ex in(x-1,x+7):t.ellipse([ex,y-2,ex+4,y+2],fill=col,outline=e)
            else:
                for tri in([(x,y+3),(x+1,y-2),(x+4,y+1)],[(x+10,y+3),(x+9,y-2),(x+6,y+1)]):t.polygon(tri,fill=col,outline=e)
            t.ellipse([x,y,x+10,y+8],fill=col,outline=e)
            t.point([(x+3,y+3),(x+7,y+3),(x+3,y+4),(x+7,y+4)],fill=ink);t.point((x+5,y+5),fill=ink);t.point([(x+4,y+6),(x+6,y+6)],fill=ink)
            t.point([(x+2,y+5),(x+8,y+5)],fill=pink)
        face(19,9,'bunny','ffe9c4');face(8,11,'bear','e2a866');face(30,11,'cat','ffd996');face(13,17,'cat','f3c48a');face(25,17,'bear','ffe2ae')
    elif dish=='roll':   # round slices pressed into the batter
        for x,y in((10,11),(27,10),(18,18)):
            t.ellipse([x,y,x+11,y+9],fill=_C('f6d080'),outline=_C('a8621e'));t.ellipse([x+2,y+2,x+9,y+7],fill=_C('fffaee'));t.arc([x+3,y+3,x+8,y+7],200,110,fill=_C('d08a3e'))
    elif dish=='tteokguk':
        for x,y in((9,13),(17,9),(27,10),(34,16),(13,20),(24,18)):t.ellipse([x,y,x+7,y+4],fill=_C('fffaf0'),outline=_C('c8a060'))
        for x,y in((20,15),(30,21)):t.line([(x,y),(x+7,y-3)],fill=_C('ffcc30'),width=2)
        for x,y in((14,15),(29,14),(22,23)):t.rectangle([x,y,x+2,y+3],fill=_C('26392c'))
        dots('60aa48',10,2,1)
    elif dish=='ozoni':
        for x,y in((10,11),(25,17)):t.rounded_rectangle([x,y,x+12,y+8],3,fill=_C('fffaee'),outline=_C('c09050'));t.line([(x+3,y+3),(x+8,y+3)],fill=_C('d08c3e'))
        for x,y in((28,9),(14,21)):t.chord([x,y,x+9,y+8],180,360,fill=_C('f0748c'));t.rectangle([x+1,y+4,x+8,y+5],fill=_C('ffffff'))
        for x,y in((23,11),(34,16)):t.ellipse([x,y,x+4,y+4],fill=_C('f07628'));t.point((x+2,y+2),fill=_C('ffd678'))
        dots('4e9844',10,3,2)
    elif dish=='sandwich':   # two triangle halves dipped and fried flat
        for pts in([(8,10),(8,23),(25,23)],[(20,9),(39,9),(39,22)]):
            t.polygon(pts,fill=_C('fff0c8'),outline=_C('a8621e'))
        for k,col in enumerate(('68b038','e8403a','ffc428','f49aa4')):
            t.line([(10+k,11),(25,21-k)],fill=_C(col));t.line([(23+k*1,10),(38,21-k*1)],fill=_C(col))
    elif dish=='tendon':   # shrimp tempura and rice pressed together
        dots('fff4d0',45);dots('8a4a14',12,2,1)
        for x,y in((9,12),(24,10),(18,19)):
            t.line([(x,y+4),(x+11,y)],fill=_C('b8701c'),width=6);t.line([(x+1,y+4),(x+10,y+1)],fill=_C('ffc84c'),width=3)
            t.polygon([(x+11,y),(x+15,y-3),(x+14,y+2)],fill=_C('e8402c'))
        t.ellipse([31,17,38,22],fill=_C('8a5430'),outline=_C('4a2a18'));t.line([(33,20),(36,20)],fill=_C('f3ddb8'));leaf(10,19)
    elif dish=='tteok':
        for x,y,s in((9,14,1),(16,9,-1),(24,13,1),(30,9,-1),(17,19,-1),(29,19,1)):
            t.line([(x,y+(2 if s<0 else 0)),(x+8,y+(0 if s<0 else 2))],fill=_C('8e2010'),width=5);t.line([(x+1,y+(2 if s<0 else 0)),(x+7,y+(0 if s<0 else 2))],fill=_C('ff8a5a'),width=3)
        chunk(12,18,4,3,'f2c67e','ffe2aa','a85a20');chunk(33,15,4,3,'f2c67e','ffe2aa','a85a20');dots('5da246',10,2,1);dots('fff2cc',8,1,1)
    top.putalpha(ImageChops.multiply(top.getchannel('A'),mask));cake.alpha_composite(top)
    # crisp browned rim and a few toasted spots, then the outline
    c=ImageDraw.Draw(cake);px=mask.load()
    for x in range(48):
        for y in range(32):
            if px[x,y] and any(not px[min(47,max(0,x+a)),min(31,max(0,y+b))] for a,b in((1,0),(-1,0),(0,1),(0,-1))):
                c.point((x,y),fill=_C('a2561a') if R.random()<.8 else _C('7a3a10'))
    for _ in range(9):
        a=R.random()*6.28;x=int(23.5+17*math.cos(a));y=int(16+8*math.sin(a));c.line([(x,y),(x+1,y)],fill=_C('b8701f'))
    im.alpha_composite(outline(cake));return im
_J=['friedrice','om','cake','currydish','nabe','ocha','steak','okono','hamburg','pasta','carbo','gimbap','pancake','gnocchi','ramen','gingerbread','tteok','siryu','roll','tteokguk','ozoni','sandwich','tendon']
for _d in _J:A['bc_'+_d]=_jeon(_d)
