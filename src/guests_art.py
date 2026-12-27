# tasting corner: the three occasional visitors
from PIL import Image,ImageDraw
import math
V=[1]
def wave(y0,y1,x0,x1,amp,freq,ph=0):
    return [(x0+(x1-x0)*(y-y0)/(y1-y0)+amp*math.sin(y*freq+ph),y) for y in range(y0,y1+1)]
def guest(who,hy=0):
    WH=(250,250,255,255)
    hair,hd,hl={'sanae':((244,238,232),(206,194,192),(255,255,255)),'subaru':((104,80,70),(76,56,48),(146,116,100)),'hiro':((104,100,108),(76,72,80),(144,140,150))}[who]
    hair,hd,hl=[c+(255,) for c in(hair,hd,hl)]
    back=Image.new('RGBA',(48,48));d=ImageDraw.Draw(back)
    if who=='sanae':   # long side ponytail
        d.polygon([(12,9),(6,9),(3,14),(4,21),(2,27),(3,33),(7,38),(8,31),(10,34),(10,26),(9,20),(14,15)],fill=hair)
        d.line([(6,15),(6,25)],fill=hd);d.line([(6,28),(7,34)],fill=hd)
    body,bd=new(48,48);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    coat={'sanae':(214,228,182,255),'subaru':(128,152,192,255),'hiro':(62,58,68,255)}[who]
    shade={'sanae':(176,196,142,255),'subaru':(96,118,160,255),'hiro':(44,40,50,255)}[who]
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=coat);bd.line([(12,36),(24,36)],fill=shade)
    if who=='sanae':
        bd.polygon([(16,26),(23,26),(20,33)],fill=(104,100,112,255));bd.line([(16,27),(19,33),(19,36)],fill=shade);bd.line([(23,27),(21,33)],fill=shade)
    if who=='subaru':  # high collar and a zip with a dangling pull
        bd.rectangle([16,25,24,28],fill=(132,134,158,255));bd.line([(20,26),(20,36)],fill=shade);bd.line([(21,27),(21,33)],fill=(232,234,240,255),width=2)
    if who=='hiro':
        bd.polygon([(16,26),(20,30),(23,26)],fill=(86,82,94,255));bd.line([(20,30),(20,36)],fill=(100,96,108,255))
        for y in(31,34):bd.point((21,y),fill=(170,166,178,255))
    bd.line([(15,29),(14,34)],fill=shade,width=3);hand(bd,14,35)
    far,fd=new(48,48);fd.line([(22,29),(26,34)],fill=shade,width=3);hand(fd,26,35)
    head,d=new(36,32)
    if who=='sanae':d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,15),(8,23),(12,22),(15,19),(15,12)],fill=hair)
    if who=='subaru':   # chin-length hippie perm: an A-line that flares out in waves
        v=V[0];amp,fq,flare=[(1.3,1.25,5),(2.0,.8,6),(0.9,2.1,4)][v-1]
        d.chord([7,3,32,27],150,390,fill=hair)
        d.polygon([(9,9)]+wave(11,26,8,flare,amp,fq)+[(9,27),(12,25),(14,27),(16,23),(15,10)],fill=hair)
        d.polygon([(30,9)]+wave(11,24,31,33,amp*.7,fq,2)+[(30,25),(27,20),(27,10)],fill=hair)
        for x0,ph in((9,0),(12,2),(20,4),(28,1)):
            for x,y in wave(6 if x0 in(20,28) else 10,25 if x0<16 else 13,x0,x0-1,amp,fq,ph):
                x,y=round(x),round(y)
                if 0<=x<36 and head.getpixel((x,y))[3]:d.point((x,y),fill=hd)
    if who=='hiro':d.chord([6,3,33,27],148,392,fill=hair);d.polygon([(7,14),(5,23),(9,22),(9,26),(13,23),(16,20),(15,12)],fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    bang={'sanae':[(33,20),(30,14),(27,19),(24,13),(21,20),(19,13),(16,17),(13,14),(12,21)],
          'subaru':[(33,21),(30,18),(28,20),(25,17),(22,20),(20,16),(17,19),(15,17),(12,21)],
          'hiro':[(34,19),(30,13),(29,20),(26,14),(23,21),(21,14),(18,19),(16,14),(12,21)]}[who]
    d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=K)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2);d.line([(21,10),(20,15)],fill=hd);d.line([(9,14),(9,21)],fill=hd);d.line([(27,9),(29,14)],fill=hd)
    if who=='subaru':
        v=V[0];amp,fq,_=[(1.3,1.25,5),(2.0,.8,6),(0.9,2.1,4)][v-1]
        pass
    d.ellipse([10,17,15,23],fill=S,outline=K)
    for x in(17,26):
        if who=='sanae':
            d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(196,88,100,255));d.point((x+1,21),fill=WH)
        elif who=='subaru':   # heavy lids, shaded round the eyes
            d.line([(x,19),(x+4,19)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(96,152,150,255));d.point((x+1,21),fill=WH)
        else:                 # flat black eyes without a glint
            d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,20,x+3,23],fill=(52,44,54,255))
    if who=='sanae':
        for x in(15,28):d.line([(x,25),(x+2,24)],fill=(250,140,140,255));d.point((x+1,26),fill=(250,180,170,255))
        d.rectangle([22,25,24,26],fill=(204,110,114,255));pass
    elif who=='subaru':d.line([(22,26),(25,26)],fill=(170,86,90,255))
    else:
        d.line([(23,26),(24,26)],fill=K);d.point([(22,25),(25,25)],fill=(170,110,104,255));d.point((17,25),fill=K)
    head=_bare(head,36,32)
    im=Image.new('RGBA',(48,48))
    if who=='sanae':im.alpha_composite(outline(back),(0,hy))
    im.alpha_composite(outline(far));im.alpha_composite(outline(body));im.alpha_composite(head,(0,hy))
    return im.transpose(Image.FLIP_LEFT_RIGHT)
A.update({'g_'+k:guest(k) for k in('sanae','subaru','hiro')})
A.update({'g_'+k+'_b':guest(k,1) for k in('sanae','subaru','hiro')})
