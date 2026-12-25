# cookies seen from above, lying flat on a round plate: hand-placed pixels, none touching
def _plate(d):
    d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=(225,232,245,255))
def _stamp(base,rows,pal,x,y,edge,shear=0):
    layer=Image.new('RGBA',(48,32));n=len(rows)
    for dy,col in((1,edge),(0,None)):
        for j,row in enumerate(rows):
            off=round((j-n/2)*shear)
            for i,c in enumerate(row):
                if c!='.':layer.putpixel((x+i+off,y+j+dy),col or pal[c])
    base.alpha_composite(outline(layer))
_MAN=["....bbbb....",
      "...bbbbbb...",
      "...bebbeb...",
      "...pbmmbp...",
      "w...bbbb...w",
      "bbbbbwwbbbbb",
      "wbbbbbbbbbbw",
      "...bbwwbb...",
      "...bbbbbb...",
      "..bbbbbbbb..",
      "..bbb..bbb..",
      "..wb....bw.."]
_FLAT=["....bbbbbb....",
       "....bebbeb....",
       "....pbmmbp....",
       "wbbbbbwwbbbbbw",
       "bbbbbbbbbbbbbb",
       "....bbwwbb....",
       "...bbbbbbbb...",
       "..wbbb..bbbw.."]
def gingerbread(d):
    pal={'b':(206,134,62,255),'e':(74,46,38,255),'m':(74,46,38,255),'p':(244,132,120,255),'w':(255,255,255,255)}
    edge=(150,88,40,255);im=d._image
    # lying flat and stacked: two on top of three, each row resting on the one below
    for x,y in((9,12),(25,12),(2,19),(32,19),(17,20)):_stamp(im,_FLAT,pal,x,y,edge)
def cookiefail(d):
    pal={'b':(68,46,42,255),'e':(232,82,72,255),'m':(232,82,72,255),'p':(100,70,64,255),'w':(160,100,180,255)}
    edge=(32,20,20,255);im=d._image
    broken=[r if k not in(4,5,6) else r[:9]+'...' for k,r in enumerate(_MAN)]
    _stamp(im,["....bbbbb....","..bbbbbbbbb..",".bbebbbbbebb.",".bbbbbbbbbbb.","bbbwwbbbbbbbb","bbbbwwbbbbbbb",".bbmbmbmbmbb.",".bbbbbbbbbbb.","...bbbbbbb..."],pal,10,17,edge)
    _stamp(im,["....bbbbb....","..bbbbbbbbb..",".bbebbbbbebb.",".bbbbbbbbbbb.","bbbwwbbbbbbbb","bbbbwwbbbbbbb",".bbmbmbmbmbb.",".bbbbbbbbbbb.","...bbbbbbb..."],pal,24,17,edge)
    _stamp(im,broken,pal,18,9,edge,-.3)
    _stamp(im,["bbb","bbw"],pal,5,23,edge);_stamp(im,["bb.","bbb"],pal,23,26,edge);_stamp(im,["bb"],pal,40,23,edge)
    for x in(14,34):d.line([(x,12),(x+2,10),(x,8),(x+2,6)],fill=(150,142,142,255))
def siryu(d):
    k=(84,52,36,255);p=(255,142,160,255);im=d._image
    bunny=["..bb....bb..",".bppb..bppb.",".bppb..bppb.",".bppb..bppb.",".bbbb..bbbb.","..bbbbbbbb..",".bbbbbbbbbb.","bbebbbbbbebb","bbebbbbbbebb","bppbbppbbppb",".bbbbkkbbbb.","..bbbbbbbb.."]
    bear=[".bbb......bbb.","bbpbb....bbpbb","bbbbbbbbbbbbbb",".bbbbbbbbbbbb.","bbbbbbbbbbbbbb","bbbebbbbbbebbb","bbbbbllllbbbbb","bppblkkkklbppb",".bbblllkllbbb.",".bbbbllllbbbb.","...bbbbbbbb..."]
    cat=["bb..........bb","bpb........bpb","bbbb......bbbb","bbbbbbbbbbbbbb",".bbbbbyybbbbb.","bbbbbbbbbbbbbb","bbbebbbbbbebbb","bbbebbkkbbebbb","bppbkbkkbkbppb",".bbbbbbbbbbbb.","...bbbbbbbb..."]
    _stamp(im,bunny,{'b':(252,214,146,255),'p':p,'e':k,'k':k},18,5,(200,166,104,255))
    _stamp(im,bear,{'b':(206,136,70,255),'p':p,'e':k,'k':k,'l':(252,228,186,255)},3,9,(150,90,40,255))
    _stamp(im,cat,{'b':(255,236,184,255),'p':p,'e':k,'k':k,'y':(240,164,72,255)},31,10,(196,148,90,255))
    _stamp(im,cat,{'b':(255,236,184,255),'p':p,'e':k,'k':k,'y':(240,164,72,255)},9,17,(196,148,90,255))
    _stamp(im,bear,{'b':(206,136,70,255),'p':p,'e':k,'k':k,'l':(252,228,186,255)},24,17,(150,90,40,255))
for n,fn in(('gingerbread',gingerbread),('cookiefail',cookiefail),('siryu',siryu)):
    im,d=new(48,32);_plate(d);im=outline(im);d=ImageDraw.Draw(im);d._image=im;fn(d);D[n]=im
