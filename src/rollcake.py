# 롤케이크 (sponge log + a cut slice with the cream swirl) and the Christmas one (bûche de Noël)
def _rollbase(sponge,crust,cream,line,hi,xmas=False):
    im,d=new(48,32)
    d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=(225,232,245,255))
    plate=outline(im)
    l,c=new(48,32)
    # log lying back to the left
    c.ellipse([5,8,15,23],fill=crust);c.rectangle([10,8,29,23],fill=crust);c.line([(11,9),(29,9)],fill=hi);c.line([(10,10),(28,10)],fill=hi)
    if xmas:
        for a,b,n in((8,13,7),(17,12,6),(12,16,9),(23,15,5),(9,19,6),(18,20,8)):c.line([(a,b),(a+n,b)],fill=line)
    else:
        for a,b in((10,13),(16,17),(22,12),(13,20),(24,19),(19,14)):c.point([(a,b),(a+1,b)],fill=line)
    def face(x,y):
        c.ellipse([x,y,x+15,y+16],fill=crust);c.ellipse([x+1,y+1,x+14,y+15],fill=sponge);
        rows=["...#####...","..#ooooo#..",".#oo###oo#.","#oo#ooo#oo#","#o#oo#oo#o#","#o#o#o#o#o#","#o#o###o#o#","#o#ooooo#o#",".#o#####oo#","..#ooooooo.","...######.."]
        for j,r in enumerate(rows):
            for i,ch in enumerate(r):
                if ch!='.':c.point((x+2+i,y+3+j),fill=cream if ch=='o' else crust)
    face(23,7)
    im=plate;im.alpha_composite(outline(l))
    return im
def _roll():
    im=_rollbase((246,208,128,255),(208,138,62,255),(255,250,238,255),(170,100,40,255),(236,178,96,255))
    return im
def _xmas():
    im=_rollbase((138,82,52,255),(104,58,38,255),(255,246,232,255),(72,38,26,255),(150,94,62,255),True)
    l,d=new(48,32);s=(255,255,255,255)
    # snow along the top, dripping
    d.rectangle([11,8,30,9],fill=s)
    for x,h in((12,2),(17,3),(22,1),(27,2)):d.rectangle([x,10,x+1,9+h],fill=s)
    for x in(12,19):   # strawberries
        d.polygon([(x,4),(x+5,4),(x+5,6),(x+3,8),(x+2,8),(x,6)],fill=(232,52,72,255));d.point([(x+1,5),(x+4,6)],fill=(255,216,112,255));d.line([(x+1,3),(x+4,3)],fill=(92,168,72,255))
    g=(56,140,80,255)
    d.polygon([(25,7),(27,3),(29,5),(31,4),(31,8)],fill=g);d.polygon([(34,8),(34,4),(36,5),(38,3),(40,8)],fill=g)
    for x,y in((31,6),(33,6),(32,8)):d.rectangle([x,y,x+1,y+1],fill=(232,52,72,255))
    for x,y in((8,13),(14,17),(20,13),(6,24),(40,23),(42,10),(5,6),(43,17)):d.point((x,y),fill=(255,255,255,255))
    im.alpha_composite(outline(l));return im
A['roll']=_roll();A['xmasroll']=_xmas()
