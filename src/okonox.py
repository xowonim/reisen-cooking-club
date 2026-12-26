exec(open('steakx.py').read())           # same palettes, sauces, fruit
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['okono']).split(',')[1]))).convert('RGBA')
TOP=C('5a3828')
def make(k):
    im=BASE.copy();p=im.load()
    if k in P:          # the sauce dots themselves change colour, the mayo lines stay
        a,b,c=P[k]
        for y in range(32):
            for x in range(48):
                if p[x,y]==TOP:p[x,y]=C(b if (x+2*y)%11==0 else c if (x*3+y)%13==0 else a)
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((9,13,39,21),(12,9,36,17),(16,6,33,13)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(21,7),(23,5),(28,3),(26,5),(28,7)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,7),(27,7)],fill=C('fff2bc'))
        return im
    if k in FRUIT:
        rows,pl,spots=FRUIT[k]
        for x,y in spots:put(im,rows,pl,x+4,y+5)
        return im
    sh,a,b,c,o=F[k];pl={'a':a,'b':b,'c':c,'d':b}
    MINI={'cube':['bba.','baac','aacc','.cc.'],'slice':['.bb.','baab','aada','.cc.'],'ball':['.aa.','abaa','aaac','.cc.'],
          'ring':['.aa.','a..a','a..a','.aa.'],'leaf':['..aa','.aba','aac.','ac..'],'shrimp':['.aaa.','abbaa','aa..a','.c...'],
          'noodle':['a.ab.a.','.a.a.ab','ab.a.a.','.a.ab.a'],'mound':['.bbb.','baaaa','aaaac','.ccc.'],
          'sheet':['aab.','aaaa','abaa','aaaa'],'flakes':['a..b.','..a..a','.b..a.','a..a..']}
    spots=((11,14),(20,11),(30,12),(15,19),(25,17),(34,17))
    if sh in('noodle','flakes'):spots=((11,13),(22,11),(31,15),(17,18))
    for x,y in spots:
        for j,r in enumerate(MINI[sh]):
            for i,ch in enumerate(r):
                if ch!='.' and p[x+i,y+j][3]:p[x+i,y+j]=C(pl[ch])
    return im
F_ALL=[k for k in list(F)+list(P)+['mayo'] if k not in('cabbage','flour','egg','meat','ricecake','butter','sauce','rosemary')]
