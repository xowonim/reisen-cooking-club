# 떡국: wide bowl of clear beef broth, oval rice cake slices, egg strips, meat, gim and scallion
def _tteokguk():
    im,d=new(48,32)
    B,BD,BL=(74,106,170,255),(48,74,132,255),(122,152,208,255)
    d.chord([4,2,43,31],0,180,fill=B);d.chord([4,2,43,31],15,70,fill=BD)
    d.rectangle([18,30,29,31],fill=BD)
    d.ellipse([3,8,44,24],fill=(255,255,255,255));d.ellipse([5,9,42,23],fill=(225,232,245,255))
    d.ellipse([6,10,41,22],fill=(236,196,108,255));d.ellipse([8,11,39,21],fill=(248,222,150,255))
    for x in(9,15,21,27,33,38):d.point([(x,27-abs(x-23)//6),(x+1,27-abs(x-23)//6)],fill=BL)
    # chewy oval slices overlapping around the rim of the soup
    def cake(x,y):
        d.ellipse([x,y,x+9,y+6],fill=(196,156,96,255));d.ellipse([x+1,y,x+8,y+5],fill=(255,251,240,255));d.line([(x+3,y+1),(x+5,y+1)],fill=(255,255,255,255));d.line([(x+3,y+4),(x+6,y+4)],fill=(238,226,200,255))
    for x,y in((9,11),(17,9),(26,10),(31,13),(8,15),(28,17),(14,17),(21,18)):cake(x,y)
    # garnish piled in the middle: beef, egg strips, gim and scallion
    for x,y in((18,13),(21,12),(19,15)):d.rectangle([x,y,x+4,y+2],fill=(134,74,42,255));d.line([(x+1,y),(x+2,y)],fill=(184,118,70,255))
    for a in((22,16,29,12),(24,17,31,14)):d.line(a,fill=(255,196,36,255),width=2)
    d.line([(23,15),(29,11)],fill=(255,240,170,255),width=2)
    for a in((17,11,20,15),(27,15,30,18)):d.line(a,fill=(34,56,42,255),width=2)
    for x,y in((16,15),(25,11),(29,15),(22,17),(13,14),(35,17),(23,14)):d.rectangle([x,y,x+1,y+1],fill=(88,170,70,255));d.point((x,y),fill=(160,218,120,255))
    return outline(im)
A['tteokguk']=_tteokguk()
