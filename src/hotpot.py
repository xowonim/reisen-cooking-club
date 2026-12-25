# Reisen's hot pot: same layout as the normal one, with red toadstools and an egg
def _toadpot(d):
    iron=(62,56,66,255);rim=(108,100,114,255)
    d.rectangle([1,15,5,19],fill=iron);d.rectangle([42,15,46,19],fill=iron)
    d.chord([4,3,43,31],0,180,fill=iron);d.ellipse([4,6,43,27],fill=rim);d.ellipse([6,8,41,25],fill=(214,120,56,255))
    for x,y in((8,13),(9,17),(12,20)):
        d.ellipse([x,y-2,x+8,y+3],fill=(178,214,108,255));d.line([(x+2,y+1),(x+7,y-1)],fill=(248,250,224,255),width=2)
    for x in(18,23,28):
        d.ellipse([x,19,x+6,24],fill=(184,72,70,255));d.line([(x+1,21),(x+5,20)],fill=(248,176,168,255))
    for x,y in((32,14),(34,19)):
        d.rectangle([x,y,x+5,y+4],fill=(255,252,236,255));d.line([(x,y+4),(x+5,y+4)],fill=(220,206,168,255))
    d.ellipse([20,13,28,19],fill=(255,255,255,255));d.ellipse([22,14,26,18],fill=(255,178,44,255));d.point((23,15),fill=(255,232,150,255))
    for x,y in((10,6),(19,4),(29,6)):
        d.rectangle([x+3,y+5,x+6,y+9],fill=(250,238,210,255))
        d.chord([x,y,x+9,y+11],180,360,fill=(214,44,56,255));d.line([(x+1,y+5),(x+8,y+5)],fill=(150,28,44,255))
        d.point([(x+2,y+3),(x+5,y+1),(x+7,y+3),(x+4,y+4)],fill=(255,255,255,255))
mk('fail4',None,_toadpot)
