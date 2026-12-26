exec(open('nabex.py').read())            # same ingredient palettes as the hot pot
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['steak']).split(',')[1]))).convert('RGBA')
F=dict(F)
F['mush']=('slice','b07c48','f4dcb0','80542c','503018');F['cabbage']=('leaf','a8d870','e4f8b8','78b848','487828');F['leek']=('ring','3c9c40','b8e8a0','2c7030','184c1c')
F['garlic']=('cube','fff0c8','fffaf0','e0c080','98783c');F['tofu']=('cube','fffcf0','ffffff','e0d4b8','a89878');F['meat']=('slice','8c4a24','c87c40','5c2c10','3c1808')
F['egg']=('slice','ffd838','fff6b0','d8a010','8c6400')
# sauces and pastes: the pat of butter on top is recoloured and spills down as sauce
P={'curry':('e8a812','ffd44c','b87800'),'chunjang':('2c180c','6c4430','180c04'),'miso':('d0a058','f0d098','a06c30'),'sauce':('5c200c','9c4420','3c1004'),
   'gochujang':('cc1c10','f4543c','8c0c04'),'chili':('e84018','ff8454','a82000'),'ketchup':('ec3c2c','ff7c68','b01c14'),'soy':('4c2008','8c5028','301000'),
   'sesameoil':('e8a420','ffe070','b87808'),'syrup':('c87408','ffbc40','904c00'),'wasabi':('98c440','d8f494','689420')}
BUTTER={C('ffd048'):0,C('fff096'):1,C('e8b030'):2}
FRUIT={'berry':(['.gggg.','rrggrr','rsrrsr','rrrrrr','.rsrr.','..rr..'],{'r':'e42a3c','s':'ffd0c8','g':'4c9c38'},[(15,6)]),
       'blueberry':(['.bb.','bhbb','bbbd','.dd.'],{'b':'4c5cb0','h':'b8c8f8','d':'2c3070'},[(14,9),(19,9),(16,6)]),
       'muscat':(['.gg.','ghgg','gggd','.dd.'],{'g':'a8d850','h':'ecfcc0','d':'6c9c28'},[(14,9),(19,9),(16,6)])}
def put(im,rows,pl,x,y,line='4a2e26'):
    l=Image.new('RGBA',(48,32))
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch!='.':l.putpixel((x+i,y+j),C(pl[ch]))
    im.alpha_composite(_ol(l,C(line)))
def nobutter(p):   # steak surface where the butter was
    for y in range(32):
        for x in range(48):
            if p[x,y] in BUTTER and y<18:p[x,y]=C('8e4e28')
def make(k):
    im=BASE.copy();p=im.load()
    if k in P:
        a,b,c=P[k]
        for y in range(32):
            for x in range(48):
                if p[x,y] in BUTTER and y<18:p[x,y]=C((a,b,c)[BUTTER[p[x,y]]])
        d=ImageDraw.Draw(im)
        for x,y0,y1 in((13,14,18),(14,14,16),(18,16,21),(19,16,19),(23,14,17),(11,13,14),(25,13,15)):
            d.line([(x,y0),(x,y1)],fill=C(a))
        d.line([(11,13),(25,13)],fill=C(a))
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((7,11,31,19),(10,7,28,15),(13,3,25,10)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(17,4),(19,2),(23,0),(21,2),(23,4)],fill=C('fff2bc'),outline=C('b88428'));d.line([(18,4),(22,4)],fill=C('fff2bc'))
        return im
    if k in FRUIT:
        nobutter(p);rows,pl,spots=FRUIT[k]
        for x,y in spots:put(im,rows,pl,x,y)
        return im
    # everything else is the side dish, in place of the potatoes
    sh,a,b,c,o=F[k];pl={'a':a,'b':b,'c':c,'d':b}
    for y in range(17,31):
        for x in range(2,23):
            if p[x,y] in(C('f6e0aa'),C('fff8dc'),C('c48c46')):p[x,y]=C('ffffff')
    for x,y in((4,20),(9,23),(15,24)):put(im,SH[sh] if sh not in('noodle','flakes','mound') else SH[sh][:5],pl,x,y,o)
    return im
F_ALL=[k for k in list(F)+list(P)+['mayo'] if k not in('salmon','meat','garlic','rosemary','butter')]
