g={};exec(open('sandwich.py').read().replace("ART={","_A={"),g) if False else exec(open('sandwich.py').read(),g)
C=g['C'];g['L']['curryw']=[(2,'ffeac2',None,0),(2.2,'68b038','b0e468',1),(7.6,'eaa41c','ffd050',0),(2,'ffeac2',None,0)]
src=open('sandwich.py').read()
def currysand():
    im=g['plate']()
    for x0,dy in((17,-4),(10,0)):
        l,d=g['new']();Lt,P_,R=(x0,9+dy),(x0,26+dy),(x0+15,27+dy);e=(7,-4)
        Le,Re=(Lt[0]+e[0],Lt[1]+e[1]),(R[0]+e[0],R[1]+e[1]);crust=C('b87830')
        d.polygon([Lt,P_,R],fill=C('fff3d8'))
        g['cut'](d,'curryw',Lt,(R[0]-Lt[0],R[1]-Lt[1]),e,'b87830')
        d.line([Lt,P_,R,Lt],fill=crust);d.line([Lt,Le,Re,R],fill=crust)
        for s,kind in((.2,'p'),(.5,'c'),(.8,'p')):          # potato and carrot chunks in the curry
            cx=round(Lt[0]+(R[0]-Lt[0])*s+e[0]*.5);cy=round(Lt[1]+(R[1]-Lt[1])*s+e[1]*.5)
            a,b=('ffe894','fffacc') if kind=='p' else ('ff6c1c','ffa860')
            d.rectangle([cx-2,cy-1,cx+1,cy+2],fill=C(a));d.line([(cx-2,cy-1),(cx+1,cy-1)],fill=C(b))
        g['put'](im,l)
    return im
