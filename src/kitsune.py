import io,contextlib,json
from PIL import Image,ImageDraw,ImageFont
G={'__name__':'x'}
src=open('spr.py').read().split("json.dump({k:uri(v)")[0]
with contextlib.redirect_stdout(io.StringIO()):exec(src,G)
rest=open('chars.py').read()
i=rest.index('def _bare(');exec(rest[i:rest.index('def _siryu_head')],G)
K,S=G['K'],G['S'];outline,_bare,_face,_sleg=G['outline'],G['_bare'],G['_face'],G['_sleg']
WH=(250,250,255,255);WHd=(204,208,224,255);TIE=(156,130,184,255)
c4=lambda *c:[x+(255,) for x in c]
c2=open('chars2.py').read();c2=c2[:c2.index('def _torso2(')]
c2=c2.replace("bang=[(34,20),(31,14),(32,21),(27,15),(28,23),(21,14),(23,21),(17,13),(18,20),(12,17)]",
              "bang=BANG[0] or [(34,20),(31,14),(32,21),(27,15),(28,23),(21,14),(23,21),(17,13),(18,20),(12,17)]")
BANG=[None];G['BANG']=BANG;exec(c2,G)
def izumi_head():
    hair=(48,44,56,255);hd=(30,28,38,255);hl=(104,100,120,255)
    skin=(232,190,156,255);grey=(132,136,152,255)
    BANG[0]=[(34,20),(31,15),(32,21),(29,17),(28,19),(27,13),(24,12),(20,13),(18,19),(17,16),(14,21),(12,17)]
    h=G['_head2']('y');BANG[0]=None;p=h.load()
    swap={(150,112,150,255):hair,(118,84,120,255):hd,(190,154,192,255):hl,(148,92,172,255):grey,S:skin,(250,150,150,255):(232,136,120,255)}
    for y in range(32):
        for x in range(36):p[x,y]=swap.get(p[x,y],p[x,y])
    d=ImageDraw.Draw(h)
    # the same little closed smile Chiri had
    for q in((22,25),(26,25),(23,26),(24,26),(25,26),(17,24)):p[q]=skin     # clear Yuta's mouth and mole
    d.line([(23,26),(24,26)],fill=K);d.point([(22,25),(25,25)],fill=K)
    d.point([(16,19),(31,19)],fill=K)     # lifted outer corners
    # a big patch on the forehead, tucked under the fringe: only the skin gets painted over
    for y in range(12,19):
        for x in range(17,30):
            if p[x,y]==skin:p[x,y]=(184,160,160,255) if y==18 or x in(17,29) else (255,255,255,255)
    # black into navy, shade by shade down to the ends
    for y in range(32):
        t=min(1,max(0,(y-12)/11))
        for x in range(36):
            if p[x,y] in(hair,hd):
                a,b=(hair,(60,82,150)) if p[x,y]==hair else (hd,(44,60,116))
                p[x,y]=tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3))+(255,)
    d.rectangle([15,24,19,26],fill=(255,255,255,255),outline=(150,130,136,255));d.point((17,25),fill=(212,212,224,255))
    return h
FRONT=[(32,15),(33,20),(32,24),(31,27),(30,24),(29,26),(28,22),(28,13)]
VAR={
 'A':[[(7,15),(7,20),(8,23),(10,25),(13,27),(16,27),(15,13)],FRONT],
 'B':[[(7,15),(7,21),(8,27),(10,24),(10,28),(13,25),(14,29),(16,24),(15,13)],FRONT],
 'C':[[(7,15),(7,18),(8,20),(10,22),(13,22),(15,20),(15,13)],[(32,15),(32,20),(31,23),(29,25),(28,22),(28,13)]],
 'C1':[[(7,15),(7,19),(8,22),(10,24),(13,24),(15,22),(15,13)],[(32,15),(32,21),(31,24),(29,26),(28,22),(28,13)]],
 'C2':[[(7,15),(7,20),(8,23),(10,26),(13,25),(15,23),(15,13)],[(32,15),(33,21),(31,25),(29,27),(28,22),(28,13)]],
}
BACK=[VAR['C2']]
def guest(who,hy=0):
    skin=(232,190,156,255) if who=='izumi' else S
    hair,hd,hl={'hirashi':c4((52,48,58),(36,33,42),(98,92,108)),'chiri':c4((246,246,250),(200,200,216),(255,255,255)),'izumi':c4((48,44,56),(30,28,38),(104,100,120)),'kitsune':c4((214,218,228),(170,176,192),(250,250,255))}[who]
    navy,navyd=c4((56,70,128),(42,52,100))
    body,bd=Image.new('RGBA',(48,48)),None;bd=ImageDraw.Draw(body);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=WH)
    if who=='chiri':   # vest uniform, mouse grey
        bd.polygon([(13,27),(17,27),(20,33),(23,27),(24,27),(25,37),(11,37)],fill=(134,130,140,255));bd.line([(12,36),(24,36)],fill=(104,100,112,255))
    else:bd.line([(12,36),(24,36)],fill=(34,32,40,255),width=2)
    if who=='hirashi':  # black high neck under an open collar, long black tie
        bd.polygon([(16,25),(24,25),(23,29),(20,30),(17,29)],fill=(34,32,40,255));bd.line([(20,29),(20,35)],fill=(34,32,40,255),width=3)
        bd.line([(16,26),(17,30),(19,31)],fill=K);bd.line([(24,26),(23,30),(21,31)],fill=K)
    else:
        bd.line([(20,28),(20,32)],fill=TIE,width=2);bd.point((20,30),fill=K)
    if who=='kitsune':
        bd.line([(16,26),(18,28),(20,27)],fill=(170,174,196,255));bd.line([(24,26),(22,28),(20,27)],fill=(170,174,196,255))
        bd.line([(20,27),(20,34)],fill=TIE,width=3);bd.point((20,35),fill=TIE)
        for q in((19,30),(20,29),(19,34),(20,33),(21,32)):bd.point(q,fill=(52,44,66,255))
    def hand(x,y):bd.ellipse([x-2,y-2,x+2,y+2],fill=skin)
    bd.line([(15,29),(14,34)],fill=WHd,width=3);hand(14,35)
    far=Image.new('RGBA',(48,48));fd=ImageDraw.Draw(far);fd.line([(22,29),(26,34)],fill=WHd,width=3);fd.ellipse([24,33,28,37],fill=skin)
    head=Image.new('RGBA',(36,32));d=ImageDraw.Draw(head)
    if who=='hirashi':   # soft mushroom cut with thin strands down to the neck
        d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,18),(10,22),(13,25),(15,19),(15,13)],fill=hair)
    if who=='chiri':     # blunt bob, cut straight
        d.chord([7,3,32,28],180,360,fill=hair);d.polygon([(7,15),(6,23),(8,27),(15,27),(15,13)],fill=hair);d.polygon([(32,15),(33,23),(31,27),(29,27),(29,13)],fill=hair)
    if who=='izumi':     # soft wavy short cut, two thin ends sticking out
        d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,17),(7,23),(11,22),(13,25),(15,19),(15,13)],fill=hair)
        d.line([(9,11),(6,10),(5,9)],fill=hair);d.line([(31,11),(33,10),(34,9)],fill=hair)
    if who=='kitsune':
        d.chord([7,2,32,29],180,360,fill=hair)
        for poly in BACK[0]:d.polygon(poly,fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    if skin!=S:
        p=head.load()
        for y in range(32):
            for x in range(36):
                if p[x,y]==S:p[x,y]=skin
    d=ImageDraw.Draw(head)
    if who=='hirashi':
        bang=[(34,20),(31,17),(29,21),(27,16),(24,19),(22,15),(21,21),(18,16),(15,19),(12,20)]
        d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=K)
    if who=='chiri':
        d.polygon([(11,9),(31,9),(32,17),(13,17)],fill=hair);d.line([(13,18),(31,18)],fill=K)
        for x in(17,22,27):d.line([(x,14),(x,17)],fill=hd)
        d.line([(9,14),(9,24),(11,26),(14,26)],fill=hd);d.line([(29,9),(31,13)],fill=hd)
    if who=='izumi':     # parted in the middle, wavy locks over the forehead
        bang=[(34,20),(31,15),(31,20),(28,15),(26,18),(23,12),(20,18),(17,15),(16,20),(12,17)]
        d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=K)
        d.line([(23,9),(23,12)],fill=hd)
        p=head.load()   # navy two-tone at the ends
        for y in range(16,30):
            for x in range(36):
                if p[x,y]==hair and (y>=14+((x//2)%3) or (x<9 or x>31)):p[x,y]=navy
        d=ImageDraw.Draw(head)
    if who=='kitsune':   # a full fringe down to the lids, with one leaf-shaped opening off centre
        bang=[(33,21),(31,17),(29,20),(27,17),(25,19),(23,17),(22,22),(21,17),(19,19),(17,17),(15,20),(14,18),(12,19)]
        d.polygon([(10,9),(33,9)]+bang,fill=hair);d.line(bang,fill=(150,140,156,255))
        gap=[(28,10),(30,13),(30,16),(29,19),(26,19),(26,15)]
        d.polygon(gap,fill=S);d.line([(28,10),(26,15),(26,18)],fill=(150,140,156,255));d.line([(28,10),(30,13),(30,17),(29,19)],fill=(150,140,156,255))
        d.point([(27,13),(27,14)],fill=hd)
        d.line([(21,11),(21,15),(22,19)],fill=hd);d.line([(16,11),(14,16)],fill=hd);d.line([(25,11),(24,17)],fill=hd)
    if who=='kitsune' and BACK[0] is not VAR['C']:d.line([(9,15),(9,20),(11,23),(13,25)],fill=hd);d.line([(12,24),(14,25)],fill=hd)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2)
    d.line([(10,13),(10,17)],fill=hd)
    if who=='hirashi':d.line([(21,10),(20,14)],fill=hd);d.line([(27,9),(29,13)],fill=hd)
    d.ellipse([10,17,15,23],fill=skin,outline=K)
    for x in(17,26):
        if who=='hirashi':    # dark, flat eyes under a straight lid
            d.line([(x,20),(x+4,20)],fill=K);d.rectangle([x+1,21,x+3,23],fill=(40,34,42,255))
        elif who=='chiri':    # black eyes drooping at the outer corner
            out=x if x==17 else x+4;inn=x+4 if x==17 else x
            d.line([(x+1,19),(x+3,19)],fill=K);d.point([(inn,19),(out,21)],fill=K);d.point((out,20),fill=K)
            d.rectangle([x+1,20,x+3,23],fill=(34,30,40,255));d.point((x+1,21),fill=WH)
        elif who=='kitsune':  # calm grey-blue eyes
            out=x if x==17 else x+4
            d.line([(x,20),(x+4,20)],fill=K);d.point((out,19),fill=K)
            d.rectangle([x+1,21,x+3,23],fill=(78,90,112,255));d.rectangle([x+2,22,x+3,23],fill=(40,44,58,255));d.point((x+1,21),fill=WH)
        else:                 # grey eyes lifted at the outer corner
            out=x if x==17 else x+4
            d.line([(x,20),(x+4,20)],fill=K);d.point([(out,19),(out+(-1 if x==17 else 1),18)],fill=K)
            d.rectangle([x+1,21,x+3,23],fill=(140,142,156,255));d.point((x+1,21),fill=WH)
    if who=='hirashi':d.line([(23,26),(24,26)],fill=K)
    if who=='kitsune':
        d.line([(23,26),(26,26)],fill=K);d.point((22,25),fill=K)
        for x in(17,26):d.line([(x+1,18),(x+3,18)],fill=(150,140,156,255))
        ink=(30,28,34,255)
        d.rectangle([11,22,11,22],fill=ink);d.point([(12,23),(14,23)],fill=ink)
        d.polygon([(32,19),(33,19),(34,20),(33,22),(32,23)],fill=S);d.line([(32,19),(33,19),(34,20),(33,22),(32,23)],fill=K);d.point([(33,21),(32,22)],fill=ink)
    if who=='chiri':
        d.line([(22,26),(25,26)],fill=K)
        for x in(15,29):d.line([(x,25),(x+1,24)],fill=(250,168,160,255))
    if who=='izumi':
        d.line([(21,25),(27,25)],fill=K);d.rectangle([22,26,26,27],fill=(212,96,104,255));d.line([(23,28),(25,28)],fill=K)
        d.point([(21,26),(27,26)],fill=K)
        edge=(170,156,164,255);white=(255,255,255,255)
        d.rectangle([18,11,28,16],fill=white,outline=edge);d.rectangle([21,13,25,14],fill=(232,232,240,255))
        d.rectangle([15,24,19,25],fill=white);d.point([(14,24),(14,25),(20,24),(20,25)],fill=edge);d.point([(17,24),(17,25)],fill=(212,212,224,255))
    head=izumi_head() if who=='izumi' else _bare(head,36,32)
    im=Image.new('RGBA',(48,48));im.alpha_composite(outline(far));im.alpha_composite(outline(body));im.alpha_composite(head,(0,hy))
    return im.transpose(Image.FLIP_LEFT_RIGHT)
if __name__=='__main__':
    BACK[0]=VAR['C2'];guest('kitsune').save('guest_kitsune.png');guest('kitsune',1).save('guest_kitsune_b.png')
