# お雑煮 (red lacquer bowl) and おせち (lacquer box with compartments)
def _ozoni():
    im,d=new(48,32)
    R1,RD,RL,gold=(184,44,40,255),(130,26,28,255),(222,88,70,255),(232,188,80,255)
    d.chord([6,1,41,30],0,180,fill=R1);d.chord([6,1,41,30],15,70,fill=RD);d.rectangle([16,29,31,31],fill=RD)
    for x in(12,19,26,33):d.point([(x,25),(x+1,24),(x+1,26),(x+2,25)],fill=gold)
    d.ellipse([5,8,42,23],fill=(34,24,24,255));d.ellipse([7,9,40,21],fill=(228,190,100,255));d.ellipse([9,10,38,20],fill=(246,220,142,255))
    # toasted mochi
    d.rounded_rectangle([12,9,25,19],4,fill=(255,250,238,255),outline=(200,160,100,255))
    for a in((15,11,19,11),(20,14,23,14),(15,16,17,16)):d.line(a,fill=(208,140,62,255))
    # kamaboko, flower carrot, greens
    d.chord([26,8,36,18],180,360,fill=(240,116,140,255));d.rectangle([27,13,35,15],fill=(255,255,255,255));d.line([(27,13),(35,13)],fill=(255,190,204,255))
    for x,y in((28,18),(31,16),(31,20),(34,18),(31,18)):d.ellipse([x-2,y-1,x+1,y+1],fill=(240,118,40,255))
    d.point((31,18),fill=(255,214,120,255))
    g,gd=(84,160,70,255),(48,112,50,255)
    d.polygon([(20,18),(26,16),(28,19),(23,21)],fill=g);d.line([(21,19),(27,18)],fill=gd);d.line([(34,11),(38,14)],fill=g,width=2)
    return outline(im)
A['ozoni']=_ozoni()
