# ramen noodles: separate wavy strands, gathered, so the curl is obvious
def _men():
    im=Image.new('RGBA',(22,20))
    wave=[0,1,2,2,1,0]
    for n,x in enumerate((1,6,11,16)):
        s=Image.new('RGBA',(22,20));d=ImageDraw.Draw(s)
        for y in range(2 if n in(0,3) else 0,18 if n in(0,3) else 20):
            off=wave[y%6]
            d.point((x+off,y),fill=C('fff0a8'));d.point((x+off+1,y),fill=C('f0c448'))
        im.alpha_composite(outline(s))
    I['ramenmen']=im
_men()
