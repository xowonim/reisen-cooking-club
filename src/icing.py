# iced sugar cookies: heart, star, flower and round ones with a biscuit rim around the icing
def _icing():
    from PIL import Image,ImageDraw
    im=Image.new('RGBA',(48,32));d=ImageDraw.Draw(im)
    d.ellipse([2,17,45,30],fill=W);d.ellipse([7,19,40,27],fill=(225,232,245,255));im=outline(im)
    b=(232,180,104,255);edge=(160,100,48,255)
    def put(rows,x,y,ic,dot):
        pal={'s':(150,112,206,255),'b':b,'i':ic,'d':dot,'w':(255,255,255,255)}
        layer=Image.new('RGBA',(48,32))
        for dy in(1,0):
            for j,row in enumerate(rows):
                for i,c in enumerate(row):
                    if c!='.':layer.putpixel((x+i,y+j+dy),edge if dy else pal[c])
        im.alpha_composite(outline(layer))
    heart=["..bbb...bbb..",".biiib.biiib.","biwwiibiiiiib","biwiiiiiiiiib","biiiidiiidiib",".biiiiiiiiib.","..biiidiiib..","...biiiiib...","....biiib....",".....bib.....","......b......"]
    star=["......b......",".....bib.....","....biiib....","bbbbiiwiibbbb","biiiiwiiiiiib",".biidiiidiib.","..biiiiiiib..","..biiibiiib..",".biib...biib.",".bbb.....bbb."]
    flower=["......bbbbb......",".....biiiiib.....","..bbbbiwiiibbbb..",".biiiibiiibiiiib.","biiwiiibibiiiiiib","biiiiibdddbiiiiib",".biiiibdddbiiiib.","..bbbbibbbibbbb..","...biiiibiiiib...","...biiiibiiiib...","....bbbb.bbbb...."]
    cloud=["......bbbb.....",".....biiiib....","..bbbiwwiiibb..",".biiiiwiiiiiib.","biiiiiiiiiiiiib","biiiiiiiiiiiiib","biidiiiiiiidiib",".biiiiiiiiiiib.","..bbbbbbbbbbb.."]
    put(star,17,9,(255,214,80,255),(255,255,255,255))
    put(cloud,31,15,(186,224,255,255),(255,150,170,255))
    put(heart,5,14,(255,140,168,255),(255,255,255,255))
    put(flower,15,17,(196,164,240,255),(255,224,100,255))
    return im
D['icingcookie']=_icing()
