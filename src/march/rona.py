# Rona, built exactly the way the approved guests are: Siryu's back hair (as on Yuki), Rukiha's fringe, _bare for the outline
exec(open('newguests.py').read().split("for w in('tetsura','rukiha'):")[0])
from PIL import Image
pink=c4((250,181,180),(224,126,130),(255,222,220));hair,hd,hl=pink
SOFT=(196,92,94,255)
def head():
    head=Image.new('RGBA',(36,32));d=ImageDraw.Draw(head)
    d.chord([7,3,32,27],150,390,fill=hair);d.polygon([(8,18),(10,22),(13,25),(15,19),(15,13)],fill=hair)
    d.line([(9,11),(6,10),(5,9)],fill=hair);d.line([(31,11),(33,10),(34,9)],fill=hair)
    head=outline(head);d=ImageDraw.Draw(head);_face(d)
    bang=[(33,20),(31,16),(27,21),(27,15),(21,21),(22,14),(16,20),(17,14),(12,18)]
    d.polygon([(11,9),(32,9)]+bang,fill=hair);d.line(bang,fill=SOFT)
    d.line([(13,8),(18,6),(25,6)],fill=hl,width=2);d.line([(10,13),(10,17)],fill=hd)
    d.line([(21,10),(20,15)],fill=hd);d.line([(22,9),(27,14)],fill=hd)
    d.ellipse([10,17,15,23],fill=S,outline=K)
    for x in(17,26):     # Art and Mamoru's eyes
        d.line([(x+1,19),(x+3,19)],fill=K);d.point([(x,20),(x+4,20)],fill=K)
        d.rectangle([x+1,20,x+3,23],fill=(196,52,94,255));d.line([(x+1,23),(x+3,23)],fill=(240,118,150,255));d.line([(x+2,20),(x+3,20)],fill=(128,24,58,255));d.point((x+1,21),fill=WH)
    d.line([(22,25),(26,25)],fill=K);d.line([(23,26),(25,26)],fill=(232,110,124,255));d.point([(22,26),(26,26)],fill=K)
    for x in(16,28):d.line([(x,25),(x+1,25)],fill=(250,160,170,255))   # blush, a row below the eyes
    head=_bare(head,36,32)
    curl=Image.new('RGBA',(36,32));c=ImageDraw.Draw(curl)
    for poly in([(9,10),(6,9),(6,8),(9,7),(11,8)],[(30,9),(33,8),(34,9),(32,10),(32,12)]):c.polygon(poly,fill=hair)
    im=outline(curl);im.alpha_composite(head)
    return im
def rona(hy=0):
    body=Image.new('RGBA',(48,48));bd=ImageDraw.Draw(body);_sleg(bd,(15,37),(13,44));_sleg(bd,(21,37),(23,44))
    bd.polygon([(13,26),(23,26),(25,37),(11,37)],fill=WH)
    bd.polygon([(13,27),(17,27),(20,33),(23,27),(24,27),(25,37),(11,37)],fill=(78,66,126,255));bd.line([(12,36),(24,36)],fill=(58,48,100,255))
    bd.line([(20,28),(20,32)],fill=TIE,width=2);bd.point((20,30),fill=K)
    def hand(x,y):bd.ellipse([x-2,y-2,x+2,y+2],fill=S)
    bd.line([(15,29),(14,34)],fill=WHd,width=3);hand(14,35)
    far=Image.new('RGBA',(48,48));fd=ImageDraw.Draw(far);fd.line([(22,29),(26,34)],fill=WHd,width=3);fd.ellipse([24,33,28,37],fill=S)
    h=head();im=Image.new('RGBA',(48,48));im.alpha_composite(outline(far));im.alpha_composite(outline(body));im.alpha_composite(h,(0,hy+1))
    p=im.load();top=min(y for y in range(48) if p[21,y][3])
    for j,row in enumerate(["KK...KK","KhK.KhK",".KhKhK.","..KhK.."]):
        for i,c in enumerate(row):
            if c!='.' and 0<=top-3+j<48:p[18+i,top-3+j]=K if c=='K' else hair
    im=im.transpose(Image.FLIP_LEFT_RIGHT)
    src=Image.open('guest_rukiha_b.png' if hy else 'guest_rukiha.png').convert('RGBA')
    pinks={(190,230,248,255):hair,(146,196,230,255):hd,(234,249,255,255):hl,(98,128,166,255):SOFT}
    for y in range(7+hy,15+hy):          # both side tufts, pixel for pixel as on Rukiha
        for x in list(range(8,15))+list(range(34,44)):
            q=src.getpixel((x,y));im.putpixel((x,y),pinks.get(q,q))
    return im
rona(0).save('march/guest_rona.png');rona(1).save('march/guest_rona_b.png')
c=Image.new('RGBA',(1152,576),(255,240,200,255))
for n,f in enumerate(('guest_rukiha.png','march/guest_rona.png')):c.alpha_composite(Image.open(f).resize((576,576),0),(n*576,0))
c.save('march/z.png');c.crop((576,0,1152,576)).save('march/rona_cmp.png')
