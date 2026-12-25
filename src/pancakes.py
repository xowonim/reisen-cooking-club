# pancakes redrawn: each cake outlined once, golden tops, pale fluffy sides
def _cakes(name,draw):
    im,d=new(48,32);plate(d);im=outline(im)
    def layer(fn,line=True):
        l=Image.new('RGBA',(48,32));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l) if line else l)
    draw(layer);D[name]=im
RIM=(176,100,40,255);TOP=(214,134,52,255);LIT=(236,166,74,255);SIDE=(255,218,130,255);PALE=(255,238,176,255)
SY=(168,86,20,255);SYH=(255,196,96,255)
def _butter(g,x,y):
    g.polygon([(x,y+2),(x+3,y),(x+8,y+1),(x+5,y+3)],fill=(255,246,170,255))
    g.rectangle([x,y+3,x+5,y+4],fill=(255,218,72,255));g.polygon([(x+6,y+3),(x+8,y+2),(x+8,y+3),(x+6,y+4)],fill=(230,176,44,255))
def _stack(layer):
    for n,(x,y) in enumerate(((9,18),(9,13),(9,8))):
        def one(g,x=x,y=y):
            g.ellipse([x,y+3,x+30,y+10],fill=RIM);g.ellipse([x,y+2,x+30,y+9],fill=SIDE);g.rectangle([x,y+4,x+30,y+6],fill=SIDE)
            g.line([(x+2,y+6),(x+9,y+8)],fill=PALE)
            g.ellipse([x,y,x+30,y+7],fill=TOP);g.ellipse([x+3,y+1,x+27,y+5],fill=LIT)
        layer(one)
    def syrup(g):
        g.ellipse([15,9,33,13],fill=SY)
        for x,y1 in((16,18),(28,22),(33,15)):
            g.rectangle([x,11,x+1,y1],fill=SY);g.point((x,y1+1),fill=SY);g.point((x,y1-1),fill=SYH)
        g.line([(17,10),(20,9)],fill=SYH);g.point([(30,12),(31,12)],fill=SYH)
    layer(syrup,False)  # no dark line round the syrup
    layer(lambda g:_butter(g,20,6))
def _souffle(layer):
    def one(x,y):
        def f(g):
            g.ellipse([x,y+9,x+19,y+17],fill=RIM);g.ellipse([x,y+8,x+19,y+16],fill=SIDE)
            g.rectangle([x,y+4,x+19,y+12],fill=SIDE)
            g.line([(x+2,y+7),(x+2,y+12)],fill=PALE,width=2);g.line([(x+17,y+7),(x+17,y+13)],fill=(240,188,96,255),width=2)
            g.line([(x+5,y+11),(x+10,y+12)],fill=(240,188,96,255));g.line([(x+9,y+9),(x+15,y+9)],fill=PALE)
            g.ellipse([x,y,x+19,y+8],fill=TOP);g.ellipse([x+2,y+1,x+17,y+6],fill=LIT);g.line([(x+5,y+2),(x+9,y+1)],fill=(255,204,120,255))
        layer(f)
    one(6,7);one(23,11)
    layer(lambda g:_butter(g,28,10))
_cakes('pancake',_stack);_cakes('souffle',_souffle)
