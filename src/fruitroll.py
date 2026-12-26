# fruit roll cakes: cream-filled slices with the fruit cut through in the middle
exec(open('opts2.py').read())
def _px(im,x,y,rows,col):
    for j,row in enumerate(rows):
        for i,ch in enumerate(row):
            if ch!='.':im.putpixel((x+i,y+j),col[ch])
def cut(kind,im,x,y):
    if kind=='muscat':
        _px(im,x,y,['.ooo.','oaaao','oawao','oaaao','.ooo.'],dict(o=C('6c9428'),a=C('b4dc48'),w=C('f4ffd0')))
    elif kind=='berry':
        _px(im,x,y,['ooooo','oawao','oawao','.oao.','..o..'],dict(o=C('c41c34'),a=C('f4505c'),w=C('fff0ec')))
    else:
        _px(im,x,y,['.oo.','oawo','oaao','.oo.'],dict(o=C('2a2a68'),a=C('6670b8'),w=C('c8d4f8')))
def top(kind,im,x,y):
    if kind=='muscat':
        for dx,dy in((-1,2),(5,2),(2,0)):
            l,d=new();d.ellipse([x+dx,y+dy,x+dx+4,y+dy+4],fill=C('b4dc48'));put(im,l);im.putpixel((x+dx+1,y+dy+1),C('f4ffd0'))
    elif kind=='berry':berry(im,x,y)
    else:
        for dx,dy in((-1,3),(5,3),(2,0)):
            l,d=new();d.ellipse([x+dx,y+dy,x+dx+4,y+dy+4],fill=C('4a549c'));put(im,l);im.putpixel((x+dx+1,y+dy+1),C('b8c4f0'));im.putpixel((x+dx+2,y+dy+2),C('26265c'))
def fruitroll(kind):
    p=PAL[False];im=plate()
    cream={'muscat':('fffdf2','eef0d0'),'berry':('fff2f2','f8d4da'),'blueberry':('f0e8fa','d4c4ec')}[kind]
    for cx,cy,depth,dy in((31,15,5,0),(16,20,4,0)):
        l,d=new()
        for k in range(depth,0,-1):d.ellipse([cx-9+k,cy-9-k*.4,cx+9+k,cy+9-k*.4],fill=p['skin'] if k<depth-1 else p['dk'])
        d.arc([cx-9+depth-2,cy-9-depth*.4+1,cx+9+depth-2,cy+9-depth*.4+1],230,330,fill=p['lit'],width=2);put(im,l)
        l,d=new()                                   # thin golden sponge around a lot of cream
        d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=p['rim']);d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=p['sp'])
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=C(cream[0]));d.chord([cx-6,cy-6,cx+6,cy+6],20,160,fill=C(cream[1]))
        put(im,l)
        d=ImageDraw.Draw(im)
        d.arc([cx-7,cy-7,cx+7,cy+7],300,150,fill=p['sp'],width=2)     # end of the swirl
        if kind=='muscat':cut(kind,im,cx-5,cy-4);cut(kind,im,cx+1,cy-3);cut(kind,im,cx-2,cy+1)
        elif kind=='berry':cut(kind,im,cx-5,cy-3);cut(kind,im,cx+1,cy-4);cut(kind,im,cx-2,cy+1)
        else:
            for dx,dy_ in((-5,-3),(1,-4),(-2,0),(2,1),(-4,2)):cut(kind,im,cx+dx,cy+dy_)
    l,d=new();d.ellipse([26,4,36,8],fill=C(cream[0]));d.ellipse([28,2,34,6],fill=C(cream[0]));put(im,l)
    top(kind,im,28,0)
    return im
