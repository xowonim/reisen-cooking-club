# sesame: loose golden seeds lying apart, pointed at one end
def _sesame():
    big=['..a..','..a..','.aha.','.ahaa','aahaa','aaaab','.abb.']
    im=Image.new('RGBA',(22,20))
    for x,y,a in [(2,0,40),(12,1,-35),(7,6,5),(0,11,-60),(14,9,55),(8,13,-80)]:
        s=Image.new('RGBA',(5,7))
        for j,row in enumerate(big):
            for i,ch in enumerate(row):
                if ch!='.': s.putpixel((i,j),C({'a':'f0c878','h':'fff0c0','b':'c8904c'}[ch]))
        s=outline(s.rotate(a,Image.NEAREST,expand=True));s=s.crop(s.getbbox())
        im.alpha_composite(s,(min(x,22-s.width),min(y,20-s.height)))
    I['sesame']=im.crop(im.getbbox())
_sesame()
