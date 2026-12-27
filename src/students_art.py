# tasting corner: classmates, table, coin
from PIL import Image,ImageDraw
WH=(250,250,255,255);WHd=(204,208,224,255);VEST=(78,66,126,255);VD=(58,48,100,255)
def _sleg(d,hip,foot):
    d.line([hip,foot],fill=(44,42,54,255),width=4);x,y=foot;d.rectangle([x-2,y,x+3,y+2],fill=(112,72,58,255))
def student(n,yuck=False,hy=0):   # classmates with faces of their own: the cast's eyes and hair detail, in quiet natural colours
    hair,hd,hl,eye,style,vest,mouth=[
     ((92,72,74),(68,52,56),(142,116,116),(112,84,92),'messy',True,'smile'),
     ((166,118,86),(128,88,64),(208,166,128),(140,98,60),'bob',False,'open'),
     ((70,72,94),(52,54,74),(112,118,148),(74,92,132),'part',True,'flat'),
     ((190,150,108),(152,116,80),(230,200,156),(104,124,86),'fluffy',False,'smile'),
     ((128,88,90),(98,66,70),(172,128,126),(150,84,96),'ponytail',True,'smile'),
     ((84,86,88),(62,64,68),(128,132,134),(88,110,112),'long',False,'flat')][n]
    hair,hd,hl,eye=[c+(255,) for c in(hair,hd,hl,eye)]
    body,bd=new(48,48);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=WH)
    if vest:
        bd.polygon([(13,27),(17,27),(20,33),(23,27),(24,27),(25,37),(11,37)],fill=VEST);bd.line([(12,36),(24,36)],fill=VD)
    else:bd.line([(12,36),(24,36)],fill=(44,42,54,255),width=2)
    bd.line([(20,28),(20,32)],fill=(156,130,184,255),width=2);bd.point((20,30),fill=K)
    bd.line([(15,29),(14,34)],fill=WHd,width=3);hand(bd,14,35)
    far,fd=new(48,48);fd.line([(22,29),(26,34)],fill=WHd,width=3);hand(fd,26,35)
    back=Image.new('RGBA',(48,48));d=ImageDraw.Draw(back)
    if style=='ponytail':d.polygon([(12,18),(7,19),(4,24),(5,31),(8,29),(10,33),(12,26),(15,22)],fill=hair);d.line([(8,22),(7,28)],fill=hd)
    if style=='long':d.polygon([(10,16),(28,18),(26,32),(22,30),(19,36),(15,32),(10,35),(8,26)],fill=hair);d.line([(13,26),(12,32)],fill=hd)
    head,d=new(36,32)
    if style in('bob','long'):d.chord([6,4,33,29],140,400,fill=hair);d.polygon([(7,14),(6,27),(10,26),(12,29),(15,23),(15,12)],fill=hair)
    else:d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,16),(8,23),(11,22),(13,25),(15,19),(15,13)],fill=hair)
    if style=='messy':d.polygon([(13,7),(11,2),(19,5)],fill=hair);d.polygon([(26,6),(32,2),(31,9)],fill=hair);d.line([(9,12),(5,11),(4,9)],fill=hair)
    if style=='fluffy':
        for c in((8,7,15,14),(13,3,21,10),(21,2,29,10),(27,6,34,14),(6,14,11,20)):d.ellipse(c,fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    bang={'messy':[(34,19),(30,13),(31,20),(26,14),(26,20),(21,13),(20,19),(16,13),(12,19)],
          'bob':[(33,20),(31,17),(27,18),(24,15),(21,18),(17,17),(14,19),(12,21)],
          'part':[(33,20),(31,15),(26,13),(23,9),(21,15),(17,19),(12,20)],
          'fluffy':[(33,17),(30,19),(28,14),(24,19),(22,13),(18,18),(15,14),(12,18)],
          'ponytail':[(33,21),(30,15),(28,18),(25,13),(22,19),(19,13),(16,18),(12,20)],
          'long':[(33,23),(31,14),(25,16),(19,15),(17,19),(14,15),(12,22)]}[style]
    d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=K)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2);d.line([(21,10),(20,15)],fill=hd);d.line([(9,14),(9,21)],fill=hd);d.line([(27,9),(29,14)],fill=hd)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    for x in(17,26):
        d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,20,x+3,23],fill=eye);d.point((x+1,21),fill=WH)
    for x in(15,29):d.line([(x,25),(x+1,24)],fill=(250,168,160,255))
    if mouth=='smile':d.line([(23,26),(24,26)],fill=K);d.point([(22,25),(25,25)],fill=K)
    elif mouth=='open':d.rectangle([22,25,24,26],fill=(204,110,114,255))
    else:d.line([(23,26),(24,26)],fill=(204,110,114,255))
    if n==2:   # thin glasses on one of them
        for x in(16,25):d.rectangle([x,18,x+6,24],outline=(120,108,120,255))
        d.line([(22,20),(25,20)],fill=(120,108,120,255))
    if yuck:   # horrified: pale forehead, gloom lines, shrunken pupils, a wobbling open mouth
        px=head.load()
        for y in range(15,23):
            for x in range(15,33):
                if px[x,y]==S:px[x,y]=(176,184,224,255) if y<19 else (206,200,228,255)
        d=ImageDraw.Draw(head)
        for x in(20,23,24):d.line([(x,14),(x,18 if x!=23 else 17)],fill=(92,96,168,255))
        for x in(16,26):d.rectangle([x,18,x+5,24],fill=S)
        d.line([(16,18),(20,21),(16,23)],fill=K);d.line([(31,18),(27,21),(31,23)],fill=K)     # eyes squeezed shut > <
        d.rectangle([21,25,27,28],fill=(110,44,66,255));d.line([(21,25),(22,26),(23,25),(24,26),(25,25),(26,26),(27,25)],fill=K);d.line([(22,29),(26,29)],fill=K)
        d.polygon([(31,15),(33,19),(31,20),(30,19)],fill=(150,208,250,255),outline=K)
        for x in(15,29):d.line([(x,25),(x+1,24)],fill=(176,184,224,255))
    head=_bare(head,36,32)
    im=Image.new('RGBA',(48,48))
    if style in('ponytail','long'):im.alpha_composite(outline(back),(0,hy))
    im.alpha_composite(outline(far));im.alpha_composite(outline(body));im.alpha_composite(head,(0,hy))
    return im.transpose(Image.FLIP_LEFT_RIGHT)   # they walk in from the right, facing left

def table():
    t=Image.new('RGBA',(72,40));d=ImageDraw.Draw(t)          # table with a gingham cloth
    d.rectangle([8,16,12,38],fill=(160,108,66,255));d.rectangle([59,16,63,38],fill=(160,108,66,255))
    d.rectangle([1,8,70,13],fill=(255,240,244,255));d.rectangle([3,14,68,27],fill=(255,190,204,255))
    for x in range(3,68,8):d.rectangle([x,14,x+3,27],fill=(255,150,176,255))
    d.line([(3,20),(68,20)],fill=(255,240,244,255));d.line([(1,8),(70,8)],fill=(255,255,255,255))
    return outline(t)
def coin():
    c=Image.new('RGBA',(14,14));d=ImageDraw.Draw(c);d.ellipse([1,1,12,12],fill=(255,206,60,255));d.ellipse([4,4,9,9],outline=(214,150,20,255));d.point((5,3),fill=(255,246,190,255))
    return outline(c)
A.update({'stu%d'%i:student(i) for i in range(6)});A.update({'stu%d_x'%i:student(i,True) for i in range(6)});A.update({'stu%d_b'%i:student(i,hy=1) for i in range(6)});A.update({'stu%d_x_b'%i:student(i,True,1) for i in range(6)});A['table']=table();A['coin']=coin()
