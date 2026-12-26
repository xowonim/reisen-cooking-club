from PIL import Image,ImageDraw
g={};exec(open('sandwich.py').read(),g)
C=g['C'];MK=(255,0,255,255)
g['L']['fx']=[(2,'ffeac2',None,0),(2.2,'68b038','b0e468',1),(7.6,'ff00ff',None,0),(2,'ffeac2',None,0)]
# key: (kind, base, main colour, light colour, second colour)
F={'potato':('mash','ffe48c','fff4c0','fffbe0','68b038'),
 'meat':('slice','f8d890','8c4a24','c87c40','fff0c0'),'mush':('mush','ffe8a8','b07c48','f4dcb0','d8a870'),
 'onion':('ring','ffe8a8','fff8f0','c88cc0','ffffff'),'cabbage':('shred','fff6d0','a8d870','e4f8b8','78b848'),
 'carrot':('shred','fff0c0','ff7c1c','ffac50','e86010'),'spinach':('leaf','ffe488','2c7434','58a848','1c5428'),
 'fishcake':('cube','ffe8a8','f0b868','fce0a8','e0903c'),'tofu':('cube','f4c878','fffdf0','ffffff','e8d8b0'),
 'danmuji':('shred','fff6d8','ffd010','fff060','f0b000'),'ricecake':('cube','f07030','fffaf0','ffffff','ffd8b0'),
 'ramenmen':('noodle','c8702c','ffd860','fff0a0','68b038'),'rice':('grain','f4d898','fffdf6','ffffff','e8dcc4'),
 'garlic':('cube','ffe488','fff4d0','fffaf0','e8c070'),'basil':('leaf','fff2c0','3c9c40','80cc60','e83c34'),
 'nori':('band','fff6d8','1c3424','3c6444','ff8890'),'chili':('ring','ffe8a8','e02818','ff7860','ffd060'),
 'gochujang':('sauce','d8301c','f06040','ff9870','fff0c0'),'chunjang':('sauce','4a2818','7c4830','a87050','ffe8b0'),
 'ketchup':('sauce','e83828','ff6850','ffa890','ffe080'),'syrup':('sauce','e89818','ffbc30','ffe890','fff6d0'),
 'butter':('cube','fff2b0','ffd840','fff49c','f0b820'),'perilla':('leaf','ffe8a8','4c8c44','90c468','2c5c30'),
 'wasabi':('sauce','a8d860','c8ec84','e8fcc0','f8a0a8')}
def sand(k):
    kind,base,m,l2,sec=F[k];im=g['plate']()
    for x0,dy in((17,-4),(10,0)):
        l,d=g['new']();Lt,P_,R=(x0,9+dy),(x0,26+dy),(x0+15,27+dy);e=(7,-4)
        Le,Re=(Lt[0]+e[0],Lt[1]+e[1]),(R[0]+e[0],R[1]+e[1]);crust=C('b87830')
        d.polygon([Lt,P_,R],fill=C('fff3d8'))
        g['cut'](d,'fx',Lt,(R[0]-Lt[0],R[1]-Lt[1]),e,'b87830')
        px=l.load();mask=[(x,y) for y in range(32) for x in range(48) if px[x,y]==MK]
        for p in mask:px[p]=C(base)
        def at(s,t=.5):return round(Lt[0]+(R[0]-Lt[0])*s+e[0]*t),round(Lt[1]+(R[1]-Lt[1])*s+e[1]*t)
        inside=set(mask)
        def dot(x,y,c):
            if (x,y) in inside:px[x,y]=C(c)
        def blob(s,pat,cols,t=.5):
            cx,cy=at(s,t)
            for j,row in enumerate(pat):
                for i,ch in enumerate(row):
                    if ch!='.':dot(cx-len(row)//2+i,cy-len(pat)//2+j,cols[ch])
        c={'a':m,'b':l2,'c':sec}
        if kind=='mash':
            for x,y in mask:
                if (x*3+y*5)%11==0:px[x,y]=C(l2)
            for s,col in((.15,sec),(.4,'ff7c1c'),(.62,sec),(.85,'ff7c1c')):blob(s,['aa','aa'],{'a':col})
        elif kind=='slice':
            for s in(.2,.5,.8):blob(s,['.bbb.','baaab','aaaaa','.aaa.'],c)
        elif kind=='mush':
            for s in(.2,.5,.8):blob(s,['.aaa.','aaaaa','.bbb.','.bcb.'],c)
        elif kind=='ring':
            for s in(.2,.5,.8):
                blob(s,['.bbb.','b...b','b...b','.bbb.'],c)
                if k=='onion':blob(s,['.....','.aaa.','.a.a.','.....'],c)
                else:blob(s,['.....','..c..','..c..','.....'],c)
        elif kind=='shred':
            for x,y in mask:
                v=(x+y*2)%6
                if v<2:px[x,y]=C(m)
                elif v==3:px[x,y]=C(l2)
                elif v==5 and (x+y)%3==0:px[x,y]=C(sec)
        elif kind=='leaf':
            for s,t in((.15,.4),(.4,.65),(.62,.4),(.85,.6)):blob(s,['.aa..','abaa.','.aaba','..ac.'],c,t)
            if k=='basil':
                for s in(.28,.74):blob(s,['.cc.','cccc','.cc.'],c)
        elif kind=='cube':
            for s,t in((.18,.5),(.5,.55),(.82,.5)):blob(s,['.bb.','baaa','aaac','.cc.'],c,t)
        elif kind=='noodle':
            for x,y in mask:
                v=(y+(0,1,1,0,-1,-1)[x%6])%3
                if v==0:px[x,y]=C(m)
                elif v==1 and x%4==0:px[x,y]=C(l2)
            for s in(.3,.7):blob(s,['aa'],{'a':sec})
        elif kind=='grain':
            for x,y in mask:
                if (x*2+y)%5<2:px[x,y]=C(m)
                elif (x+y*3)%7==0:px[x,y]=C(sec)
            for s,col in((.25,'68b038'),(.55,'ff7c1c'),(.8,'68b038')):blob(s,['a'],{'a':col})
        elif kind=='band':
            for x,y in mask:
                if (y+x//2)%5<2:px[x,y]=C(m)
                elif (y+x//2)%5==3:px[x,y]=C(sec)
        elif kind=='sauce':
            for x,y in mask:
                px[x,y]=C(base if (x+y)%9 else m)
            for s,t in((.2,.4),(.5,.6),(.8,.4)):blob(s,['.aaa.','abaaa','aaaaa','.aaa.'],{'a':m,'b':l2},t)
            for s in(.35,.65):blob(s,['aa','aa'],{'a':sec})
        d.line([Lt,P_,R,Lt],fill=crust);d.line([Lt,Le,Re,R],fill=crust)
        g['put'](im,l)
    return im
