import colorsys
from PIL import Image,ImageDraw
K=(74,46,38,255)
def pesto(src):
    """the tomato pasta mound tossed in basil pesto, with pine nuts and parmesan"""
    im=src.copy();a=im.load()
    noodle=lambda p:p[3] and p!=K and colorsys.rgb_to_hsv(*[c/255 for c in p[:3]])[1]>.35 and (colorsys.rgb_to_hsv(*[c/255 for c in p[:3]])[0]<.13 or colorsys.rgb_to_hsv(*[c/255 for c in p[:3]])[0]>.9)
    area=[(x,y) for y in range(32) for x in range(48) if noodle(a[x,y])]
    for x,y in area:
        r,g,b=a[x,y][:3];v=(r*.3+g*.59+b*.11)/255
        a[x,y]=((214,228,120,255) if v>.62 else (170,198,70,255) if v>.5 else (132,170,52,255) if v>.38 else (96,134,44,255))
    d=ImageDraw.Draw(im)
    for x,y in((18,17),(29,15),(23,22),(33,21),(14,22)):      # pine nuts
        if (x,y) in area:d.rectangle([x,y,x+1,y],fill=(250,226,170,255));d.point((x+1,y+1),fill=(176,128,62,255))
    for x,y in((21,12),(26,19),(17,21),(31,18),(25,14),(37,23)):  # parmesan
        if (x,y) in area:d.point((x,y),fill=(255,252,232,255))
    return im
