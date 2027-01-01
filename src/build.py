import base64,subprocess
import json,io
from PIL import Image
A=json.load(open('a.json'))
# January's limited guests
A.update({'g_'+k:'data:image/png;base64,'+base64.b64encode(open(f'guest_{k}.png','rb').read()).decode() for k in('hirashi','chiri','izumi','hirashi_b','chiri_b','izumi_b')})
# February: chocolates, what goes into them, Kitsune, and the classmates you play as standing in as guests
def _uri(path):return 'data:image/png;base64,'+base64.b64encode(open(path,'rb').read()).decode()
for k in('milk','dark','white','heart','animal','cracker','fondue','luxury','reisen'):A['choco_'+k]=_uri(f'choco_{k}.png')
for k in('cacao','cbutter','mpowder','vanilla','cacaopowder','goldleaf','cracker','heartmold','animalmold'):A[k]=_uri(f'ing_{k}.png')
A.update({'g_kitsune':_uri('guest_kitsune.png'),'g_kitsune_b':_uri('guest_kitsune_b.png')})
# new releases (January: onigiri, February: chocolate) and the two new February guests
for k in('onigiri','chocobar','chocomilk','chocomatcha','chocodark'):A[k]=_uri(f'new_{k}.png')
A['x_onigiri_1']=_uri('new_onigiri_plain.png')
for k in('umeboshi','matcha','ladle'):A[k]=_uri(f'ing_{k}.png')
A.update({'g_'+k:_uri(f'guest_{k}.png') for k in('tetsura','rukiha','tetsura_b','rukiha_b')})
A.update({'g_'+k+b:_uri(f'guest_{k}{b}.png') for k in('aroma','shuyul','rona') for b in('','_b')})
for k in('miso_soup','tonjiru','sumashi','ushio','tomato_shiru'):A[k]=_uri(f'{k}.png')
for k in('wakame','clam'):A[k]=_uri(f'ing_{k}.png')
A['onifuri']=_uri('new_onifuri.png')
A['onimayo']=_uri('new_onimayo.png')
# standing like the other guests: their own head and top on the plain standing legs, turned to face the player (left)
from PIL import ImageDraw
def _img(k):return Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[1]))).convert('RGBA')
exec(open('gleft.py').read())
# dishes with missing ingredients: one sprite per combination ('x_dish_mask'), plus the empty plate ('x_dish_e')
from missart import RULES,draw,empty
def uri(im):
    f=io.BytesIO();im.save(f,'PNG');return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
# sushi made without rice: the toppings alone ('sm' assorted, 'sm_mask' with toppings missing)
_sm={};exec(open('sashimi.py').read(),_sm)
for m in range(16):A['sm_%d'%m if m else 'sm']=uri(_sm['assorted']([k for i,k in enumerate(RULES['sushi']) if m>>i&1]))
A.update({'sm_'+k:uri(_sm['one'](k)) for k in('salmon','tuna')});A.update({'sm_shrimp':uri(_sm['shrimp']()),'sm_egg':uri(_sm['eggroll']()),'sm_futo':uri(_sm['norimaki']())})
_y={};exec(open('yang.py').read(),_y);A['wcabbage']=uri(_y['icon']())
for d,r in RULES.items():
    A['x_%s_e'%d]=uri(empty(d))
    for n in range(1,1<<len(r)):A['x_%s_%d'%(d,n)]=uri(draw(d,[k for i,k in enumerate(r) if n>>i&1]))
ims={k:Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGBA') for k,v in A.items()}
W=640;x=y=row=0;box={}
for k,m in sorted(ims.items(),key=lambda kv:-kv[1].height):
    if x+m.width>W:x=0;y+=row+1;row=0
    box[k]=[x,y,m.width,m.height];x+=m.width+1;row=max(row,m.height)
sheet=Image.new('RGBA',(W,y+row))
for k,(l,t,w,h) in box.items():sheet.paste(ims[k],(l,t))
o=io.BytesIO();sheet.save(o,'PNG',optimize=True)
s=open('t.html').read().replace('/*SHOP*/',open('themes.js').read()+open('shopgame.js').read()+open('settings.js').read()+open('quest.js').read()+open('valentine.js').read()+open('newfood.js').read()).replace('/*SHEET*/','data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()).replace('/*BOX*/',json.dumps(box,separators=(',',':')))
open('chars.txt','w').write(s.split('const SHEET=')[0]+s[s.index('const img='):]+''.join(map(chr,range(32,127))))
s=s.replace('/*FONT*/',"@font-face{font-family:'DanpungSaemmul';src:url(fonts/body.woff2) format('woff2');font-weight:400;font-display:swap}\n@font-face{font-family:'PixelFull13';src:url(fonts/title.woff2) format('woff2');font-weight:400;font-display:swap}")
open('reisen-cooking-club.html','w').write(s)
