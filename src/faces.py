from PIL import Image
src=open('spr.py').read();exec(src[:src.rindex('json.dump(')].rsplit('\n',1)[0])
heads={'reisen':head(),'s':_siryu_head(),'a':_atsushi_head(),'m':_head2('m'),'r':_head2('r'),'y':_head2('y')}
os=__import__('os');os.makedirs('dots/faces',exist_ok=True);faces=[]
for k,h in heads.items():
    b=h.crop(h.getbbox());n=max(b.size)+2
    q=Image.new('RGBA',(n,n));q.alpha_composite(b,((n-b.width)//2,(n-b.height)//2));faces.append(q)
    q.resize((n*(512//n),)*2,0).save(f'dots/faces/{k}.png')
c=Image.new('RGBA',(40*3,40*2),(255,246,240,255))
for i,q in enumerate(faces):c.alpha_composite(q,((i%3)*40+(40-q.width)//2,(i//3)*40+(40-q.height)//2))
c.resize((c.width*8,c.height*8),0).save('/home/claude/dot faces.png')
