exec(open('nabex.py').read())            # same shapes and palettes as the hot pot
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['ocha']).split(',')[1]))).convert('RGBA')
OPEN={C(h) for h in('b0c054','ced87a','fffffa','d6dace','1e342a','e2b258','8ec64c','ceee8e')}
BROTH['soy']=('b07830','d8a860','80501c');BROTH['miso']=('d0a060','f0d098','a87838')
F=dict(F);F['tofu']=('cube','fffcf0','ffffff','e0d4b8','a89878');F['mush']=('slice','b07c48','f4dcb0','80542c','503018')
F['onion']=F['onion'];F['cabbage']=('leaf','a8d870','e4f8b8','78b848','487828');F['leek']=('ring','3c9c40','b8e8a0','2c7030','184c1c')
F['meat']=('slice','8c4a24','c87c40','5c2c10','3c1808');F['garlic']=('cube','fff0c8','fffaf0','e0c080','98783c')
SKIP={'salmon','nori','furikake','wasabi','rice','egg','barley','oolong','chili'}
def make(k):
    im=BASE.copy();p=im.load()
    if k=='chunjang':        # black bean sauce ladled over the rice, green tea left as it is
        l=Image.new('RGBA',(48,32));d=ImageDraw.Draw(l)
        d.polygon([(12,16),(15,13),(20,14),(23,12),(29,14),(33,13),(36,16),(33,19),(27,18),(23,20),(18,18),(14,19)],fill=C('2e1a10'))
        d.line([(15,15),(19,15)],fill=C('8c5c3c'));d.line([(27,15),(31,15)],fill=C('8c5c3c'));d.point([(22,14),(16,16),(32,16)],fill=C('c89870'))
        for x,y in((18,17),(29,17),(24,15)):d.rectangle([x,y,x+1,y+1],fill=C('f0dca8'))
        for x,y in((21,17),(32,15),(15,17)):d.point((x,y),fill=C('78b848'))
        im.alpha_composite(_ol(l,C('5c3420')));return im
    if k in BROTH and k!='chili':
        base,light,dark=BROTH[k]
        for y in range(32):
            for x in range(48):
                if p[x,y] in(C('b0c054'),C('ced87a')):
                    p[x,y]=C(light if p[x,y]==C('ced87a') else dark if (x*3+y)%13==0 else base)
        if k=='butter':          # the dab of wasabi on top becomes the butter
            for y in range(32):
                for x in range(48):
                    if p[x,y]==C('8ec64c'):p[x,y]=C('ffd830')
                    elif p[x,y]==C('ceee8e'):p[x,y]=C('fff6a8')
        if k=='sesameoil':
            for x,y in((9,11),(12,15),(35,12),(30,17),(18,18),(37,14)):ImageDraw.Draw(im).point((x,y),fill=C('fff8d0'))
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((9,10,39,18),(12,6,36,14),(16,3,33,10)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(21,4),(23,2),(28,0),(26,2),(28,4)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,4),(27,4)],fill=C('fff2bc'))
        return im
    sh,a,b,c,o=F[k];pal={'a':a,'b':b,'c':c,'d':b}
    if k in('berry','blueberry','muscat'):   # the fruit takes the wasabi's place on top
        for y in range(32):
            for x in range(48):
                if p[x,y] in(C('8ec64c'),C('ceee8e')):p[x,y]=C('f67a54')
        def put(rows,pl,x,y):
            l=Image.new('RGBA',(48,32))
            for j,r in enumerate(rows):
                for i,ch in enumerate(r):
                    if ch!='.':l.putpixel((x+i,y+j),C(pl[ch]))
            im.alpha_composite(_ol(l))
        if k=='berry':put(['.gggg.','rrggrr','rsrrsr','rrrrrr','.rsrr.','..rr..'],{'r':'e42a3c','s':'ffd0c8','g':'4c9c38'},21,2)
        elif k=='blueberry':
            for x,y in((20,4),(25,4),(22,1)):put(['.bb.','bhbb','bbbd','.dd.'],{'b':'4c5cb0','h':'b8c8f8','d':'2c3070'},x,y)
        else:
            for x,y in((20,4),(25,4),(22,1)):put(['.gg.','ghgg','gggd','.dd.'],{'g':'a8d850','h':'ecfcc0','d':'6c9c28'},x,y)
        return im
    MINI={'cube':['bba.','baac','aacc','.cc.'],'slice':['.bb.','baab','aada','.cc.'],'ball':['.aa.','abaa','aaac','.cc.'],
          'ring':['.aa.','a..a','a..a','.aa.'],'leaf':['..aa','.aba','aac.','ac..'],'shrimp':['.aaa.','abbaa','aa..a','.c...'],
          'noodle':['a.ab.a.','.a.a.ab','ab.a.a.','.a.ab.a'],'mound':['.bbb.','baaaa','aaaac','.ccc.'],
          'sheet':['aab.','aaaa','abaa','aaaa'],'flakes':['a..b.','..a..a','.b..a.','a..a..']}
    spots=((8,11),(34,11),(15,15),(29,15),(22,17))
    if sh in('noodle','flakes'):spots=((8,11),(31,11),(19,15))
    for x,y in spots:
        rows=MINI[sh];l=Image.new('RGBA',(48,32))
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.' and p[x+i,y+j][3] and y+j<=20:l.putpixel((x+i,y+j),C(pal[ch]))
        im.alpha_composite(_ol(l,C(o)) if k in('tofu','ricecake','garlic','sugar','flour') else l)
        p=im.load()
    return im
F_ALL=[k for k in list(F)+list(BROTH)+['mayo'] if k not in SKIP]
