from PIL import Image,ImageDraw
K=(74,46,38,255)
def outline(im):
    a=im.load();o=im.copy();p=o.load();w,h=im.size
    for y in range(h):
        for x in range(w):
            if not a[x,y][3] and any(0<=x+i<w and 0<=y+j<h and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
def icon():   # round head, with two loose outer leaves hugging it from below
    def layer(fn):
        l=Image.new('RGBA',(18,18));fn(ImageDraw.Draw(l));im.alpha_composite(outline(l))
    im=Image.new('RGBA',(18,18))
    head=(184,224,138,255);light=(230,247,196,255);leaf=(128,188,96,255);vein=(208,236,164,255)
    layer(lambda d:(d.ellipse([3,2,14,13],fill=head),d.line([(9,3),(8,7),(9,12)],fill=light),d.line([(8,7),(5,5)],fill=light),d.line([(9,9),(12,6)],fill=light)))
    layer(lambda d:(d.polygon([(1,6),(3,7),(5,10),(8,12),(10,15),(5,16),(2,13),(1,9)],fill=leaf),d.line([(3,9),(5,13),(9,15)],fill=vein),d.line([(5,13),(3,13)],fill=vein)))
    layer(lambda d:(d.polygon([(16,6),(14,8),(12,11),(9,13),(8,15),(12,16),(15,13),(16,10)],fill=leaf),d.line([(14,9),(12,13),(8,15)],fill=vein),d.line([(12,13),(14,13)],fill=vein)))
    return im
