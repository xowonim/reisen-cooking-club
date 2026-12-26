from PIL import Image,ImageDraw
def holly():
    K=(74,46,38,255);im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im)
    G=(56,140,66,255);D=(34,100,52,255);L=(140,204,110,255)
    # two spiky leaves spread above the berries
    d.polygon([(0,1),(3,3),(5,0),(6,4),(9,3),(8,6),(9,9),(6,8),(4,11),(3,7),(0,8),(2,5)],fill=G)
    d.polygon([(17,1),(14,3),(12,0),(11,4),(8,3),(9,6),(8,9),(11,8),(13,11),(14,7),(17,8),(15,5)],fill=D)
    d.line([(2,3),(7,7)],fill=L);d.line([(15,3),(10,7)],fill=G)
    def ball(x,y):
        d.ellipse([x-1,y-1,x+5,y+5],fill=K);d.ellipse([x,y,x+4,y+4],fill=(226,40,54,255))
        d.point([(x+1,y+1)],fill=(255,190,190,255));d.point([(x+3,y+3),(x+2,y+4)],fill=(166,22,40,255))
    ball(3,11);ball(10,11);ball(6,7)
    a=im.load();o=im.copy();p=o.load()
    for y in range(18):
        for x in range(18):
            if not a[x,y][3] and any(0<=x+i<18 and 0<=y+j<18 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
