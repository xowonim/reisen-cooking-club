exec(open('opts.py').read())
def slice_(im,x_,cx,cy,rx,ry,depth,fruit=False):
    p=PAL[x_];l,d=new()
    for k in range(depth,0,-1):
        d.ellipse([cx-rx+k,cy-ry-k*.4,cx+rx+k,cy+ry-k*.4],fill=p['skin'] if k<depth-1 else p['dk'])
    d.arc([cx-rx+depth-2,cy-ry-depth*.4+1,cx+rx+depth-2,cy+ry-depth*.4+1],230,330,fill=p['lit'],width=2)
    put(im,l);face(im,p,cx,cy,rx,ry)
    if fruit:
        for x,y in((cx-2,cy-1),(cx+2,cy+2),(cx,cy+5),(cx+4,cy-3)):
            ImageDraw.Draw(im).rectangle([x,y,x+1,y+1],fill=C('e8404e'))
def four(x_):   # one big slice with a strawberry on top
    p=PAL[x_];im=plate();slice_(im,x_,21,18,11,10,7,True)
    dollop(im,18,4,p);berry(im,20,1)
    if x_:holly(im,28,5)
    return im
def bigholly(base,cx,cy):
    # two spiky leaves spread left and right, three berries in the middle
    l,d=new();g,v=C('4cb85c'),C('2a7a3c')
    left=[(cx-1,cy),(cx-3,cy-3),(cx-5,cy-2),(cx-7,cy-5),(cx-8,cy-2),(cx-11,cy-2),(cx-9,cy),(cx-10,cy+3),(cx-7,cy+2),(cx-5,cy+4),(cx-3,cy+2)]
    d.polygon(left,fill=g);d.polygon([(2*cx+1-x,y) for x,y in left],fill=g)
    d.line([(cx-2,cy),(cx-8,cy)],fill=v);d.line([(cx+3,cy),(cx+9,cy)],fill=v)
    put(base,l)
    for x,y in((cx-2,cy-1),(cx+1,cy-1),(cx,cy+2)):
        l,d=new();d.rectangle([x,y,x+2,y+2],fill=C('e8404e'));d.point((x,y),fill=C('ffc0c0'));put(base,l)
def five(x_):   # two slices, one behind the other
    im=plate();slice_(im,x_,30,15,9,9,5);slice_(im,x_,15,20,9,9,4);berry(im,28,2)
    if x_:bigholly(im,15,10)
    return im
def six(x_):    # a log with one slice already cut off in front
    p=PAL[x_];im=plate()
    log(im,[p['lit'],p['skin'],p['dk']],6,34,16,7.5)
    face(im,p,34,16,5,7.5)
    slice_(im,x_,13,21,7,7,3)
    berry(im,13,5);berry(im,22,5)
    if x_:holly(im,17,7)
    return im
def seven(x_):  # whole roll, no swirl shown: piped cream and strawberries along the top
    p=PAL[x_];im=plate()
    log(im,[p['lit'],p['skin'],p['dk']],6,42,19,7.5)
    d=ImageDraw.Draw(im)
    for x in(12,36):d.arc([x-3,12,x+3,26],270,90,fill=p['dk'])
    for x in(9,19,29):
        dollop(im,x,8,p);berry(im,x+2,4)
    if x_:holly(im,16,10);holly(im,26,10)
    return im
