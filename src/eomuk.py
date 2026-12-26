from PIL import Image,ImageDraw
def eomuk(src):
    """the tteokbokki bowl with folded fishcake triangles instead of rice cakes"""
    im=src.copy();d=ImageDraw.Draw(im)
    d.ellipse([7,13,40,25],fill=(204,46,34,255))        # fresh sauce over the rice cakes
    edge=(132,28,20,255)
    def cake(x,y,flip):
        pts=[(x,y+6),(x+6,y-1),(x+12,y+5)] if not flip else [(x,y),(x+12,y+1),(x+5,y+7)]
        d.polygon([(a,b+1) for a,b in pts],fill=(120,20,18,255))
        d.polygon(pts,fill=(240,152,68,255),outline=edge)     # golden fishcake with sauce clinging to it
        cx=sum(a for a,b in pts)//3;cy=sum(b for a,b in pts)//3
        d.line([(cx-3,cy+2),(cx+1,cy+1)],fill=(214,52,34,255),width=2)
        d.point([(cx+2,cy),(cx+3,cy),(cx+1,cy-2)],fill=(224,76,40,255))
        d.line([(cx-2,cy-1),(cx,cy-1)],fill=(255,206,128,255));d.point((cx-2,cy-1),fill=(255,240,214,255))
    cake(9,15,False);cake(19,11,True);cake(29,14,False);cake(15,18,True);cake(24,17,False)
    for x,y in((18,16),(31,21),(12,22),(34,13),(23,24),(27,13)):d.rectangle([x,y,x+1,y],fill=(140,204,90,255))
    return im
