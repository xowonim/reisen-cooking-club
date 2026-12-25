from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255)
def c(h):return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
pal={'.':None,'o':c('6b3416'),'d':c('9a5220'),'m':c('c47a30'),'l':c('e6a552'),'h':c('fbd894'),
 'k':c('4a2614'),'s':c('7a4a28'),'t':c('f0d2a8'),'r':c('dc4a34'),'R':c('a82e22'),'g':c('58a646'),'G':c('357a30'),'y':c('ffd23c'),'w':c('fffaec'),'O':c('ff9228'),'P':c('c96a18'),'b':c('6e2c24'),'B':c('a04a38')}
def put(im,x,y,rows):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if pal[ch] and 0<=x+i<48 and 0<=y+j<32: im.putpixel((x+i,y+j),pal[ch])
# rice cake sticks seen at an angle: outlined, glossy, clearly separate
SL=[".ooooooo...","ohhllllmo..","olllmmmmmo.","odmmmmddldo",".oddddddlmo","..oooooooo."]
SR=["...ooooooo.","..omllllhho","..mmmmmlllo","odldmmmmmdo","omldddddoo.",".oooooooo.."]
SH=[".ooooooooo.","ohhhlllllmo","olmmmmmmmdo","odddddddddo",".ooooooooo."]
SHROOM=[".kkkkk.","kssssk k".replace(' ',''),"ksttssk",".kktkk.","..ttk.."]
SHROOM=[".kkkkk.","ksssssk","kstsssk",".kkttk.","...k..."]
def carrot(im,x,y):put(im,x,y,["....OO","..OOPP","OOPP..","PP...."])
def pepper(im,x,y,col):put(im,x,y,[["gggg..","..GGgg"],["rrrr..","..RRrr"]][col])
def onion(im,x,y):put(im,x,y,[".www.","w...w"])
def beef(im,x,y):put(im,x,y,[".kkkk.","kBbBbk","kbbbBk",".kkkk."])
def egg(im,x,y,col):put(im,x,y,["."+col+".",col*3,"."+col+"."])
def plate(d,kind):
    if kind=='white':
        d.ellipse([1,11,46,31],fill=K);d.ellipse([2,12,45,30],fill=c('dfe6f0'));d.ellipse([3,12,44,28],fill=c('ffffff'));d.ellipse([6,14,41,26],outline=c('6f8fc4'))
    elif kind=='brass':
        d.ellipse([1,11,46,31],fill=K);d.ellipse([2,12,45,30],fill=c('b9852a'));d.ellipse([2,12,45,27],fill=c('f2cf6c'));d.ellipse([5,13,42,26],fill=c('c99836'))
    else:
        d.ellipse([1,11,46,31],fill=K);d.ellipse([2,12,45,30],fill=c('e9e2d2'));d.ellipse([3,12,44,28],fill=c('fbf6ea'));d.ellipse([5,13,42,27],outline=c('c8a24a'))
def capsule(im,x0,y0,x1,y1,r=2.3):
    dx,dy=x1-x0,y1-y0;L=dx*dx+dy*dy
    def dist(x,y):
        t=max(0,min(1,((x-x0)*dx+(y-y0)*dy)/L));return ((x-x0-t*dx)**2+(y-y0-t*dy)**2)**.5,(x-x0-t*dx)*-dy+(y-y0-t*dy)*dx,t
    for x in range(48):
        for y in range(32):
            d,side,t=dist(x,y)
            if d<=r+1.0: 
                if d>r: col=c('6b3416')
                else:
                    up=(y-(y0+t*dy))
                    col=c('f6c98a') if up<-.9 else c('b8702e') if up>1.0 else c('de9a50')
                    if up<-.9 and .25<t<.6: col=c('fff0d0')
                im.putpixel((x,y),col)
def v(kind):
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im);plate(d,kind)
    d.ellipse([9,16,39,26],fill=c('a8642a'))
    put(im,30,7,SHROOM);put(im,11,9,SHROOM)
    capsule(im,17,11,30,10)
    capsule(im,11,19,21,13)
    capsule(im,27,13,38,18)
    pepper(im,20,13,0);carrot(im,24,13);onion(im,16,15)
    capsule(im,18,18,31,16)
    beef(im,30,20);beef(im,9,21)
    capsule(im,14,24,27,21)
    capsule(im,28,25,38,21)
    put(im,35,14,SHROOM);put(im,21,24,SHROOM)
    for x,y in((15,20),(29,13),(33,23)):carrot(im,x,y)
    pepper(im,24,18,1);pepper(im,10,16,0);pepper(im,31,17,0);pepper(im,17,26,1)
    for x in (22,):
        put(im,19,7,["yy....ww","..yy.ww.","...yww..","..wwyy.."])
    for p in((22,11),(17,16),(33,16),(24,17),(19,23),(32,23),(26,23),(14,23),(28,9)):im.putpixel(p,c('fff6d8'))
    a=im.load();o=im.copy();q=o.load()
    for x in range(48):
        for y in range(32):
            if a[x,y][3]==0 and any(0<=x+i<48 and 0<=y+j<32 and a[x+i,y+j][3] and a[x+i,y+j]!=K for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=K
    return o
A['gungjung']=v('ivory')
