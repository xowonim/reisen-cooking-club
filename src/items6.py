# meat: thick marbled block seen at an angle
def _meat():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.polygon([(1,7),(7,2),(20,4),(14,10)],fill=C('e0505c'))
    d.polygon([(1,7),(14,10),(14,15),(1,12)],fill=C('b82c3c'))
    d.polygon([(14,10),(20,4),(20,9),(14,15)],fill=C('94202c'))
    f=C('fbe6da')
    for pts in([(5,6),(8,5),(9,6),(12,5)],[(9,8),(11,7),(14,8),(16,6)],[(10,3),(12,4),(15,4)],[(4,8),(6,7)]): d.line(pts,fill=f)
    for pts in([(3,9),(5,11),(7,10),(9,12)],[(10,12),(12,13),(13,12)],[(16,9),(18,7)]): d.line(pts,fill=C('eeb8b0'))
    d.line([(1,7),(7,2),(20,4)],fill=C('fff4ea'))
    I['meat']=outline(im)
_meat()
# stock: a plain white bowl full of clear golden soup, steaming
def _broth():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.chord([1,0,20,16],0,180,fill=C('f6f7fc'));d.rectangle([7,16,14,16],fill=C('c4c9da'))
    d.ellipse([1,5,20,12],fill=C('ffffff'));d.ellipse([3,6,18,11],fill=C('e8a424'));d.ellipse([5,7,16,9],fill=C('f8c848'));d.line([(7,8),(10,7)],fill=C('fff0b0'))
    d.line([(4,13),(17,13)],fill=C('e0505c'))
    im=outline(im);d=ImageDraw.Draw(im)
    for x in(6,11,16): d.line([(x,3),(x-1,2),(x,1),(x+1,0)],fill=C('b89c90'))
    I['broth']=im
_broth()
# turner: wide slotted blade, bent neck, long wooden handle, drawn corner to corner
grid('spatula',{'s':'c6ccdc','h':'f8fbff','e':'8e98b0','k':'4a2e26','w':'c8883c','l':'ecb46c','n':'8c5424'},[
"...hhhhh..........",
"..hssssssh........",
".hsskssssshh......",
"hssssksksssse.....",
"hsssssksskssse....",
".hsskssksssse.....",
"..esssksssse......",
"...esssssse.......",
"....eeessse.......",
".........ees......",
"..........ses.....",
"...........llw....",
"...........lwwn...",
"............lwwn..",
".............lwwn.",
"..............lwkn",
"...............nn.",
])
# same turner with three long slots
def _turner():
    im=I['spatula'];d=ImageDraw.Draw(im)
    d.polygon([(4,4),(7,3),(11,4),(12,6),(12,8),(9,9),(5,7)],fill=C('c6ccdc'))
    for a,b in(((4,5),(7,8)),((6,4),(10,8)),((9,4),(11,6))): d.line([a,b],fill=C('4a2e26'))
_turner()
