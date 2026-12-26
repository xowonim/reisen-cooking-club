from PIL import Image,ImageDraw
K=(74,46,38,255)
def barley():
    im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im)
    # glass of roasted barley tea
    d.polygon([(2,4),(11,4),(10,16),(3,16)],fill=(220,238,248,255))
    d.polygon([(3,7),(10,7),(9,15),(4,15)],fill=(176,94,30,255))
    d.line([(3,7),(10,7)],fill=(226,148,58,255));d.line([(4,9),(4,13)],fill=(232,170,90,255))
    d.line([(3,5),(3,6)],fill=(255,255,255,255))
    # ear of barley leaning beside it
    gold=(244,196,72,255);dk=(196,140,40,255)
    d.line([(13,16),(14,9)],fill=dk)
    for x,y in((13,9),(13,6),(14,3)):
        d.rectangle([x-1,y,x,y+1],fill=gold);d.point((x-1,y+2),fill=dk)
        d.rectangle([x+1,y-1,x+2,y],fill=gold);d.point((x+2,y+1),fill=dk)
    d.point([(14,1),(14,2),(16,0),(17,1),(11,3)],fill=dk)
    a=im.load();o=im.copy();p=o.load()
    for y in range(18):
        for x in range(18):
            if not a[x,y][3] and any(0<=x+i<18 and 0<=y+j<18 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):p[x,y]=K
    return o
