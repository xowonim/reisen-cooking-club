from PIL import Image,ImageDraw,ImageFont
exec(open('marchicon.py').read().split("def icon(")[0])
def pix(rows,pal):
    im=Image.new('RGBA',(18,18));p=im.load();top=(18-len(rows))//2
    for j,r in enumerate(rows):
        left=(18-len(r))//2
        for i,c in enumerate(r):
            if c!='.':p[left+i,top+j]=C(pal[c])
    return outline(im)
W={'d':'1f5138','m':'347a4a','l':'7cc070'}
wA=pix(['.........mm.....','........mmlm....','.......dmlmmm...','.......mmlmm....','..mm....mlm.....','.mmlm..dmlmm....','.dmlmm.mmlmmm...','..mmlm..mlmm....','...mlmm.mlm.....','..dmlmm.mlmm....','..mmlm..mlmmm...','...dmlm.mlm.....','....mlmmml......','.....mlmld......','......dld.......','......dd........'],W)
def wB():
    im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im)
    d.polygon([(8,16),(5,14),(6,12),(2,11),(4,8),(1,6),(5,5),(4,2),(8,3),(10,1),(11,4),(15,3),(13,7),(16,9),(13,11),(15,13),(11,13),(11,16)],fill=C('2c6a42'))
    for a,b in(((9,16),(9,11)),((9,11),(7,5)),((9,11),(11,5)),((9,12),(4,8)),((9,12),(13,9))):d.line([a,b],fill=C('7cc070'))
    return outline(im)
S={'w':'fff4e8','p':'f6b8a0','r':'e08670','y':'f0d8b8'}
cA=pix(['......wwww......','...wwpwwwwpww...','..wpwpwwwwpwpw..','.wppwpwwwwpwppw.','.wwpwwpwwpwwpww.','.wwpprpwwprppww.','..wwpwprrpwpww..','...wwpwprpwww...','....wwprrpww....','.....wprrpw.....','....yyyyyyyy....','....yyy..yyy....'],S)
B={'a':'f4e6c8','b':'c8a070','c':'8a6248','d':'5e4234','h':'fffaf0'}
cB=pix(['.....bbbbbb.....','...bbaaaaaabb...','..baahhaaaaaab..','.baahaaaaaaaaab.','.bbbaaaaaaaabbb.','baaabbbbbbbbaaab','baaaaaaaaaaaaaab','bcccaaaaaaaacccb','.baacccccccccab.','.bcaaaaaaaaaacb.','..bccccccccccb..','...dbaaaaaabd...','.....dddddd.....'],B)
import math
def ribbon():
    # two wavy strands of seaweed swaying up from one root
    im=Image.new('RGBA',(18,18));p=im.load()
    for x0,top,ph,lean,body in((6,3,0,-2,'2f6a44'),(11,1,2.4,2,'347a4a')):
        for y in range(top,17):
            t=(16-y)/(16-top);cx=x0+(9-x0)*(1-t)**2+lean*t+1.7*math.sin(y*.75+ph)
            w=1 if y<top+2 or y>13 else 2
            for x in range(round(cx)-w,round(cx)+w+1):
                if 0<x<17:p[x,y]=C('7cc070') if x==round(cx) else C(body)
    return outline(im)
def asari():
    # a short-necked clam: pointed hinge on top, growth rings following the round lower edge
    im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im);p=im.load()
    d.polygon([(8,3),(10,3),(13,5),(16,8),(16,11),(14,13),(11,15),(6,15),(3,13),(1,11),(1,8),(4,5)],fill=C('e8d4b0'))
    shape={(x,y) for x in range(18) for y in range(18) if p[x,y][3]}
    for r,col in((5,'8a6a58'),(8,'b08c6c'),(11,'8a6a58')):
        for x,y in shape:
            if abs(math.hypot(x-9,(y-3)*1.05)-r)<.6:p[x,y]=C(col)
    for x,y in((9,3),(8,4),(9,4),(10,4)):p[x,y]=C('6e4e40')
    for x,y in((5,7),(4,8),(5,6)):p[x,y]=C('fffaf0')
    return outline(im)
for n,im in(('w_A',ribbon()),('w_B',wB()),('c_A',cA),('c_B',asari())):im.save(n+'.png')
c=Image.new('RGB',(960,250),'#fdeef2');d=ImageDraw.Draw(c)
for i,(n,l) in enumerate((('w_A','wakame A'),('w_B','wakame B'),('c_A','clam A'),('c_B','clam B'))):
    im=Image.open(n+'.png').resize((180,180),0);c.paste(im,(i*240+30,20),im);d.text((i*240+120,225),l,fill='#4a2e26',anchor='mm',font=ImageFont.load_default(size=26))
c.save('ing_march.png')
