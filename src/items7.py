import random
# turner: drawn upright at 10x, turned 45 degrees, then sampled back to pixels
def _turner():
    S=10
    big=Image.new('RGBA',(30*S,30*S));d=ImageDraw.Draw(big)
    def R_(box,c,r=0): d.rounded_rectangle([v*S for v in box],radius=r*S,fill=C(c))
    d.polygon([(v[0]*S,v[1]*S) for v in ((9,2),(21,2),(20,12),(17,14),(13,14),(10,12))],fill=C('c6ccdc'))
    for x in(11.6,14.3,17.0): R_((x,4,x+1.4,11),'4a2e26',.6)
    R_((14,13,16,18),'98a0b8')
    R_((13,17,17,28),'3a343e',2);R_((13.8,18,15,26),'6a626e',.5);R_((14.3,25,15.7,26.6),'e8ecf4',.7)
    rot=big.rotate(45,resample=Image.NEAREST,center=(15*S,15*S))
    box=rot.getbbox();rot=rot.crop(box)
    k=17/max(rot.size);im=rot.resize((round(rot.width*k),round(rot.height*k)),Image.NEAREST)
    z=Image.new('RGBA',(19,18));z.alpha_composite(im,(1,(18-im.height)//2));I['spatula']=outline(z)
_turner()
# katsuobushi: a fluffy heap of shavings, ragged edge, no hard lines inside
def _bonito():
    rx=random.Random(11)
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.ellipse([0,12,21,17],fill=C('f4f6fc'));d.arc([0,12,21,17],0,180,fill=C('b8bed4'))
    d.polygon([(2,13),(3,10),(5,10),(5,7),(8,7),(8,3),(11,5),(13,2),(14,6),(17,5),(16,9),(19,10),(17,12),(19,14),(11,15),(4,15)],fill=C('e6a884'))
    for _i in range(46):
        x,y=rx.randint(4,16),rx.randint(5,13)
        if im.getpixel((x,y))[3]==0 or im.getpixel((x,y))==C('f4f6fc'):continue
        c=rx.choice(['fbd9c0','fbd9c0','f4bfa0','c67c60','fff0e2'])
        d.line([(x-1,y+1),(x,y),(x+2,y)],fill=C(c))
    for x,y in((6,5),(16,3),(2,9),(19,8)):
        d.line([(x,y),(x+1,y-1),(x+2,y-1)],fill=C('f4bfa0'))
    I['bonito']=outline(im,C('8c5446'))
_bonito()
# meat: thin marbled slices laid on a butcher's tray
def _meat():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.polygon([(2,5),(19,5),(21,15),(19,17),(2,17),(0,15)],fill=C('f2f4fa'));d.line([(2,16),(19,16)],fill=C('b8bed4'));d.line([(1,14),(20,14)],fill=C('d8dce8'))
    for x in(2,7,12):
        d.polygon([(x+1,3),(x+5,2),(x+8,4),(x+7,13),(x+4,14),(x,12)],fill=INK)
        d.polygon([(x+2,4),(x+5,3),(x+7,5),(x+6,12),(x+4,13),(x+1,11)],fill=C('d63c4c'))
        d.line([(x+2,5),(x+4,6),(x+6,5)],fill=C('fbe4dc'));d.line([(x+2,9),(x+3,8),(x+5,10),(x+6,9)],fill=C('fbe4dc'));d.point([(x+4,11),(x+2,7),(x+5,7)],fill=C('f4b4b0'))
    I['meat']=outline(im)
_meat()
