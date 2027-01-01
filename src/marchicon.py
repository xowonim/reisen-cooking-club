from PIL import Image,ImageDraw
exec(open('march/dishes.py').read().split("def bowl(")[0].replace("range(32)","range(18)").replace("range(48)","range(18)").replace("<48","<18").replace("<32","<18"))
def icon(fn,path):
    im=Image.new('RGBA',(18,18));fn(ImageDraw.Draw(im));outline(im).save(path)
def wakame(d):
    d.polygon([(2,13),(4,9),(2,7),(6,5),(6,2),(10,4),(13,2),(14,6),(16,8),(13,10),(14,13),(10,13),(8,16),(5,13)],fill=C('2f6444'))
    d.line([(4,12),(7,10),(9,8),(12,5)],fill=C('6aac6c'));d.line([(8,13),(10,10),(13,8)],fill=C('4c8a54'))
def clam(d):
    d.chord([2,3,15,16],180,360,fill=C('d8b890'));d.polygon([(2,10),(15,10),(12,13),(5,13)],fill=C('b89470'));d.rectangle([7,13,10,14],fill=C('b89470'))
    for x in(4,7,10,13):d.line([(8,11),(x,5 if x in(7,10) else 7)],fill=C('a07c64'))
    d.arc([2,3,15,16],190,260,fill=C('f8e8cc'))
icon(wakame,'ing_wakame.png');icon(clam,'ing_clam.png')
