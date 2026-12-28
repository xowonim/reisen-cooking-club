# left-facing guest versions of the six playable classmates; lopsided details stay on the same side of the face
import io,base64
_ns={}
exec("from PIL import Image,ImageDraw\n"+open('spr.py').read().split('def head')[0],_ns);exec(open('chars.py').read().split('def _torso_siryu')[0],_ns)
def _swap(im,c1,c2):
    a=im.load()
    for y in range(32):
        for x in range(im.width):
            if a[x,y]==c1:a[x,y]=c2
            elif a[x,y]==c2:a[x,y]=c1
def _head_at(full,head):
    a=full.load();b=head.load()
    pts=[(x,y) for y in range(20) for x in range(head.width) if b[x,y][3]]
    return max(((ox,oy) for ox in range(-4,17) for oy in range(-2,12)),key=lambda o:sum(0<=x+o[0]<48 and 0<=y+o[1]<48 and a[x+o[0],y+o[1]]==b[x,y] for x,y in pts))
for who,pre in dict(reisen='',siryu='s_',atsushi='a_',mamoru='m_',art='r_',yuta='y_').items():
    for n,sfx in((0,''),(1,'_b')):
        m=_img(pre+'run0');p=Image.new('RGBA',(48,48));top=Image.new('RGBA',(48,48));top.paste(m,((48-m.width)//2,48-m.height))
        if who in('reisen','mamoru'):m=_img(pre+'hula%d'%n);p.paste(m,((48-m.width)//2,48-m.height))
        else:p.paste(_img('m_hula0').crop((0,39,48,48)),(0,39));p.alpha_composite(top.crop((0,0,48,39-n)),(0,n))
        src=p;p=p.transpose(Image.FLIP_LEFT_RIGHT)
        if who=='siryu':_swap(p,(232,110,190,255),(112,84,150,255))
        if who=='art':
            a=p.load();cols={}
            for y in range(20):
                for x in range(48):
                    r,g,b,al=a[x,y]
                    if al and((r>150 and g<130 and 80<b<170)or(b>150 and r<150 and g<150)):cols[a[x,y]]=cols.get(a[x,y],0)+1
            top2=sorted(cols,key=cols.get)[-2:]
            if len(top2)==2:_swap(p,*top2)
        f=io.BytesIO();p.save(f,'PNG');A['g_'+who+sfx]='data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
# Reisen's running frame has both arms behind: give him the same standing body as Siryu, in his cardigan
_sp={};exec("from PIL import Image,ImageDraw\n"+open('spr.py').read().split('def leg')[0].replace("from PIL","#"),_ns)
_ns.update({k:v for k,v in _ns.items()})
for sfx,n in(('',0),('_b',1)):
    p=_img('g_siryu'+sfx);s=_img('s_run0');full=Image.new('RGBA',(48,48));full.paste(s,((48-s.width)//2,48-s.height))
    sh=_ns['_siryu_head']();ox,oy=_head_at(full,sh);mask=sh.transpose(Image.FLIP_LEFT_RIGHT).load();a=p.load()
    for y in range(32):
        for x in range(36):
            X,Y=x+48-36-ox,y+oy+n
            if mask[x,y][3] and 0<=X<48 and 0<=Y<48:a[X,Y]=(0,0,0,0)
    for y in range(20,39):
        for x in range(48):
            a[x,y]={(250,250,255,255):_ns['J'],(206,208,224,255):_ns['Jd']}.get(a[x,y],a[x,y])
    rh=_ns['head']();r=_img('run0');full=Image.new('RGBA',(48,48));full.paste(r,((48-r.width)//2,48-r.height))
    rx,ry=_head_at(full,rh)
    p.alpha_composite(rh.transpose(Image.FLIP_LEFT_RIGHT),(48-36-ox,oy+n))
    f=io.BytesIO();p.save(f,'PNG');A['g_reisen'+sfx]='data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
