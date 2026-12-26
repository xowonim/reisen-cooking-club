# whole round cakes in 3/4 view: layered side with fruit in the cream, piped swirls and fruit on top
def _cake3(kind):
    def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
    im,d=new(48,32)
    d.ellipse([2,18,45,31],fill=W);d.ellipse([6,20,41,29],fill=C('e1e8f5'))
    im=outline(im)
    fr,frs,edge,jam={'berry':('fffcf8','f2e2e4','d0a8ac','e8404e'),
                     'blue':('ece4ff','d2c6f6','9c86c8','6a58b4'),
                     'fruit':('fffcf8','f2e2e4','d0a8ac','9ccc3c'),
                     'matcha':('c4e08c','a8cc6c','6c9438','e8f4c0')}[kind]
    # the whole cake is covered in cream: top, sides and a piped border
    l,c=new(48,32)
    c.ellipse([8,19,39,29],fill=C(fr));c.rectangle([8,14,39,24],fill=C(fr));c.ellipse([8,9,39,20],fill=C(fr))
    c.rectangle([36,14,39,23],fill=C(frs))
    c.arc([8,9,39,20],0,180,fill=C(edge))
    for x in(10,19,28):c.arc([x,17,x+9,23],20,160,fill=C(frs))
    for x,y in((12,22),(19,24),(27,24),(34,22)):c.rectangle([x,y,x+1,y],fill=C(jam))
    im.alpha_composite(outline(l))
    d=ImageDraw.Draw(im)
    for x in range(10,39,4):   # bead border round the bottom
        t=(x+1-23.5)/16;y=23+round(4.5*max(0,1-t*t)**.5)
        d.ellipse([x-1,y-1,x+2,y+1],fill=C(fr),outline=C(edge))
    def part(fn,edge=K):
        l,c=new(48,32);fn(c);im.alpha_composite(outline(l,edge))
    def swirl(x,y):   # a small piped dollop for the fruit to sit on
        def f(c):
            c.ellipse([x-4,y-1,x+4,y+2],fill=C(fr));c.ellipse([x-2,y-3,x+2,y+1],fill=C(fr))
            c.line([(x-2,y+1),(x+2,y+1)],fill=C(frs))
        part(f,C(edge))
    def berry(x,y):
        def f(c):
            c.line([(x-1,y-3),(x+1,y-3)],fill=C('e8404e'));c.rectangle([x-2,y-2,x+2,y-1],fill=C('e8404e'));c.line([(x-1,y),(x+1,y)],fill=C('c42c40'));c.point((x,y+1),fill=C('c42c40'))
            c.point((x-1,y-2),fill=C('ffb4bc'));c.point([(x+1,y-1),(x,y)],fill=C('ffd878'))
            c.line([(x-1,y-4),(x+1,y-4)],fill=C('5ca848'))
        part(f)
    def blue(x,y):
        def f(c):
            c.ellipse([x-2,y-3,x+2,y+1],fill=C('46509c'));c.point([(x-1,y-2),(x,y-2)],fill=C('b0bcf0'));c.point((x+1,y),fill=C('2c3270'))
        part(f)
    def muscat(x,y):
        def f(c):
            c.ellipse([x-2,y-4,x+2,y+1],fill=C('a8d848'));c.line([(x-1,y-2),(x-1,y-1)],fill=C('effcc0'));c.point([(x+1,y),(x,y+1)],fill=C('78a830'))
        part(f)
    top={'matcha':[berry]*5,'berry':[berry]*5,'blue':[blue]*5,'fruit':[muscat,berry,blue,berry,muscat]}[kind]
    for i,(x,y) in enumerate([(24,11),(14,13),(34,13),(18,18),(30,18)]):
        swirl(x,y)
        top[i](x,y-3 if top[i] is berry else y-2)
    if kind=='blue':
        for x,y in((12,12),(32,12),(22,10),(20,17),(32,17)):blue(x,y)
    return im
A['cake']=_cake3('berry');A['cake_blue']=_cake3('blue');A['cake_fruit']=_cake3('fruit');A['cake_matcha']=_cake3('matcha')
