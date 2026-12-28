exec(open('ch6.py').read().rsplit('exec("LIST=',1)[0])
# style A: one big simple piece, soft coloured line, bean eyes like the characters
LINE=C('8a5240')
def soft(im):
    p=im.load()
    for y in range(32):
        for x in range(48):
            if p[x,y]==K:p[x,y]=LINE
    return im
FLAT=C('b97a55');HI=C('d8a078');SHD=C('9c6046');CR=C('fbe8c0')
def flat(shape,extra,body=FLAT,shade=SHD,hi=HI):
    m=Image.new('L',(48,32));shape(ImageDraw.Draw(m));mp=m.load();im=blank();p=im.load()
    for y in range(32):
        for x in range(48):
            if mp[x,y]:p[x,y]=shade if (y+3>31 or not mp[x,y+3]) else body
    extra(ImageDraw.Draw(im));return soft(outline(im))
def a_milk():
    def ex(d):
        for x in(20,28):d.line([(x,6),(x,23)],fill=SHD)
        d.line([(13,15),(35,15)],fill=SHD);d.line([(13,7),(17,7)],fill=HI);d.line([(13,8),(13,10)],fill=HI)
    return flat(rr([11,4,37,29],3),ex)
def a_heart():
    def ex(d):
        d.line([(15,10),(17,8),(19,8)],fill=HI,width=2)
        d.line([(17,17),(20,14),(23,17),(26,14),(29,17),(32,14)],fill=CR)
    return flat(hm(24,14,.95),ex)
# style B: many small pieces heaped on the plate
def b_milk():
    im=plate()
    for x,y in((19,6),(27,6),(12,13),(21,12),(30,13),(8,20),(17,19),(26,20),(34,19)):
        solid(im,rr([x,y,x+9,y+8],2),MILK,lambda d,m,x=x,y=y:(d.rectangle([x+3,y+3,x+6,y+5],outline=MILK[2]),d.point((x+2,y+2),fill=SH)),2)
    return im
def b_heart():
    im=plate()
    for i,(x,y) in enumerate(((17,8),(31,8),(10,17),(24,15),(38,17),(17,23),(31,23))):
        t=[MILK,PINK,WHITE,MILK,PINK,WHITE,MILK][i]
        solid(im,hm(x,y,.36),t,lambda d,m,x=x,y=y:d.point((x-3,y-2),fill=WH),2)
    return im
# style C: wrapped as a present
BAG=[C(x) for x in('fff4f6','ffe0e8','f8c4d0','e89cb0')]
def bow(im,x,y,col):
    for s in(-1,1):solid(im,poly([(x,y),(x+s*7,y-4),(x+s*7,y+3)]),col,None,1)
    solid(im,ell([x-2,y-2,x+2,y+2]),col,None,1)
def c_box(tone,heart):
    im=blank()
    solid(im,rr([8,5,40,30],3),BAG,None,2)
    solid(im,rr([12,9,36,26],2),[NAVY[0],NAVY[1],NAVY[2],NAVY[3]] if False else KRAFT,None,1)
    if heart:solid(im,hm(24,17,.55),tone,lambda d,m:d.point([(19,13),(20,12)],fill=SH),2)
    else:
        for x in(14,25):
            for y in(10,18):solid(im,rr([x,y,x+9,y+7],1),tone,lambda d,m,x=x,y=y:d.point((x+2,y+2),fill=SH),2)
    bow(im,38,6,RED)
    return im
rows=[('A  크고 단순하게',[a_milk(),a_heart()]),('B  작은 조각 여러 개',[b_milk(),b_heart()]),('C  선물 상자',[c_box(MILK,False),c_box(MILK,True)])]
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',30,index=1)
S=Image.new('RGB',(780,3*300),(255,240,244));d=ImageDraw.Draw(S)
for r,(n,ims) in enumerate(rows):
    d.text((24,r*300+8),n,font=f,fill=K[:3])
    for i,im in enumerate(ims):
        b=im.resize((336,224),0);S.paste(b,(30+i*384,r*300+60),b)
S.save('styles.png')
