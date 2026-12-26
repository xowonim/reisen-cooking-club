exec(open('steakx.py').read())           # same palettes and fruit
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['hamburg']).split(',')[1]))).convert('RGBA')
def make(k):
    im=BASE.copy();p=im.load()
    if k in P:          # the sauce dots themselves change colour
        a,b,c=P[k];M={C('702614'):a,C('b04c28'):b,C('643016'):c}
        for y in range(32):
            for x in range(48):
                if p[x,y] in M:p[x,y]=C(M[p[x,y]])
        if k=='butter':put(im,SH['cube'],{'a':'ffe458','b':'fff8b0','c':'e8b820'},32,9,'a87c10')
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((9,11,39,19),(12,7,36,15),(16,4,33,11)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(21,5),(23,3),(28,1),(26,3),(28,5)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,5),(27,5)],fill=C('fff2bc'))
        return im
    if k in FRUIT:      # the fruit takes the yolk's place
        for y in range(18):
            for x in range(48):
                if p[x,y] in(C('ffaa18'),C('ffcc30'),C('fffad2')):p[x,y]=C('fffcf0')
        rows,pl,spots=FRUIT[k]
        for x,y in spots:put(im,rows,pl,x+4,y+1)
        return im
    sh,a,b,c,o=F[k];pl={'a':a,'b':b,'c':c,'d':b}
    for x,y in((2,20),(7,23),(40,21)):put(im,SH[sh][:5],pl,x,y,o)
    return im
F_ALL=[k for k in list(F)+list(P)+['butter','mayo'] if k not in('meat','onion','egg','crumbs','sauce','rosemary','milk')]
F_ALL=list(dict.fromkeys(F_ALL))
P['butter']=('e8b040','ffe080','c08820')
