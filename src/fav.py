from PIL import Image
q=Image.open('dots/faces/reisen.png').convert('RGBA');s=512//round(512/40)
src=open('faces.py').read().replace("os.makedirs","(lambda *a,**k:None)")
exec(src.split("os=__import__")[0])
h=head();b=h.crop(h.getbbox());n=max(b.size)
base=Image.new('RGBA',(n,n));base.alpha_composite(b,((n-b.width)//2,(n-b.height)//2))
big=base.resize((n*16,n*16),0)
def size(px):
    k=px//n
    if k>=1:
        c=Image.new('RGBA',(px,px));c.alpha_composite(base.resize((n*k,n*k),0),((px-n*k)//2,(px-n*k)//2));return c
    return big.resize((px,px),Image.BOX)
size(512).save('fav/favicon-512.png');size(192).save('fav/favicon-192.png');size(32).save('fav/favicon-32.png');size(16).save('fav/favicon-16.png')
size(48).save('fav/favicon.ico',sizes=[(16,16),(32,32),(48,48)],append_images=[size(16),size(32)])
a=Image.new('RGBA',(180,180),(255,228,235,255));k=150//n;a.alpha_composite(base.resize((n*k,n*k),0),((180-n*k)//2,(180-n*k)//2));a.save('fav/apple-touch-icon.png')
# preview
c=Image.new('RGBA',(640,300),(255,250,244,255))
c.alpha_composite(size(512).resize((256,256),0),(20,22));c.alpha_composite(a,(310,60))
c.alpha_composite(size(32),(530,100));c.alpha_composite(size(16),(590,108));c.save('/home/claude/favicon preview.png')
print(n)
