exec(open('steakx.py').read())           # same palettes and fruit
BASE=Image.open(io.BytesIO(base64.b64decode(uri(A['pasta']).split(',')[1]))).convert('RGBA')
NOODLE=[C(h) for h in('e25428','ba341e','f58438','ffb45c')]
def make(k):
    im=BASE.copy();p=im.load()
    if k in P:          # the sauce dots themselves change colour
        a,b,c=P[k];cl=lambda h:C(h)
        mix=tuple((int(a[i:i+2],16)+int(b[i:i+2],16))//2 for i in(0,2,4))+(255,)
        M={NOODLE[0]:C(a),NOODLE[1]:C(c),NOODLE[2]:mix,NOODLE[3]:C(b)}
        for y in range(32):
            for x in range(48):
                if p[x,y] in M:p[x,y]=M[p[x,y]]
        return im
    if k=='mayo':
        d=ImageDraw.Draw(im)
        for box in((9,12,39,20),(12,8,36,16),(16,5,33,12)):
            l=Image.new('RGBA',(48,32));m=ImageDraw.Draw(l);x0,y0,x1,y1=box
            m.ellipse(box,fill=C('fff2bc'),outline=C('b88428'))
            m.arc([x0+2,y0+1,x1-2,y1-2],190,320,fill=C('fffef4'));m.arc([x0+1,y0,x1-1,y1-1],20,160,fill=C('eccc74'))
            im.alpha_composite(l)
        d.polygon([(21,6),(23,4),(28,2),(26,4),(28,6)],fill=C('fff2bc'),outline=C('b88428'));d.line([(22,6),(27,6)],fill=C('fff2bc'))
        return im
    if k in FRUIT:      # fruit scattered all over the noodles
        SMALL={'berry':(['.g.','rsr','rrr','.r.'],{'r':'e42a3c','s':'ffd0c8','g':'4c9c38'},'7c1420'),
               'blueberry':(['bb.','bhb','.bd'],{'b':'4c5cb0','h':'b8c8f8','d':'2c3070'},'1c2050'),
               'muscat':(['gg.','ghg','.gd'],{'g':'a8d850','h':'ecfcc0','d':'6c9c28'},'3c5c10')}
        rows,pl,line=SMALL[k]
        for x,y in((19,9),(27,11),(13,16),(22,15),(33,16),(17,21),(29,21),(8,23),(38,22)):put(im,rows,pl,x,y,line)
        return im
    sh,a,b,c,o=F[k];pl={'a':a,'b':b,'c':c,'d':b}
    MINI={'cube':['bba.','baac','aacc','.cc.'],'slice':['.bb.','baab','aada','.cc.'],'ball':['.aa.','abaa','aaac','.cc.'],
          'ring':['.aa.','a..a','a..a','.aa.'],'leaf':['..aa','.aba','aac.','ac..'],'shrimp':['.aaa.','abbaa','aa..a','.c...'],
          'noodle':['a.ab.a.','.a.a.ab','ab.a.a.','.a.ab.a'],'mound':['.bbb.','baaaa','aaaac','.ccc.'],
          'sheet':['aab.','aaaa','abaa','aaaa'],'flakes':['a..b.','..a..a','.b..a.','a..a..']}
    spots=((19,11),(25,13),(13,16),(21,18),(29,19),(31,15))
    if sh in('noodle','flakes'):spots=((17,11),(24,15),(14,19),(27,19))
    for x,y in spots:
        for j,r in enumerate(MINI[sh]):
            for i,ch in enumerate(r):
                if ch!='.' and p[x+i,y+j] in NOODLE:p[x+i,y+j]=C(pl[ch])
    return im
F_ALL=list(P)+['mayo','berry','blueberry','muscat','tuna']
