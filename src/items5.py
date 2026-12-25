# stock: stand-up pouch with an anchovy and golden broth on the label
def _broth():
    im=Image.new('RGBA',(18,18));d=ImageDraw.Draw(im)
    d.polygon([(3,2),(14,2),(15,14),(16,16),(1,16),(2,14)],fill=C('d8dce8'))
    d.rectangle([3,1,14,2],fill=C('a8aec4'))
    for x in range(4,15,2): d.point((x,1),fill=C('eef0f8'))
    d.line([(4,4),(4,14)],fill=C('f8f9fd'))
    d.rectangle([4,5,13,13],fill=C('fff2cc'));d.rectangle([4,10,13,13],fill=C('e8a830'));d.line([(5,10),(12,10)],fill=C('fcd870'))
    d.line([(6,7),(10,7)],fill=C('5c7c9c'),width=2);d.line([(7,7),(9,7)],fill=C('b8c8dc'));d.point([(12,6),(12,9),(11,7),(11,8)],fill=C('5c7c9c'));d.point((6,7),fill=C('101820'))
    I['broth']=outline(im)
_broth()
# sesame oil: slim dark bottle, yellow cap, small label, a golden drop beside it
grid('sesameoil',{'y':'ffcc28','k':'c08c10','b':'5c2c08','m':'8c480c','h':'c87c24','w':'fff4d0','r':'b82c20','g':'ffb820','l':'ffe880'},[
"....yyyk.......",
"....yyyk.......",
".....hb........",
".....hb........",
".....hb........",
"....hmmb.......",
"...hmmmmb......",
"...hmmmmb......",
"...wwwwww......",
"...wrrrrw......",
"...wwwwww......",
"...wrwwrw...g..",
"...hmmmmb..gg..",
"...hmmmmb.glgg.",
"...hmmmmb.gggg.",
"....bbbb...gg..",
])
# katsuobushi: thin curled shavings heaped in a small dark bowl
def _bonito():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.chord([2,4,19,16],0,180,fill=C('4c3c44'));d.rectangle([7,16,14,16],fill=C('342830'));d.line([(3,11),(18,11)],fill=C('7c6872'))
    def curl(x,y,c,e):
        d.ellipse([x,y,x+7,y+5],fill=C(c),outline=C(e));d.arc([x+2,y+1,x+6,y+4],120,400,fill=C('fff0e0'))
    curl(2,6,'e8a888','a86450');curl(12,6,'dc9474','9c5844');curl(7,7,'f4c0a0','b87058')
    curl(4,3,'f0b494','b06c54');curl(10,2,'e8a484','a46048');curl(7,0,'f8d0b0','bc7c60')
    I['bonito']=outline(im)
_bonito()
# meat: bone-in cut with a fat rim
def _meat():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.polygon([(1,9),(3,4),(8,2),(13,3),(18,2),(20,6),(19,11),(15,15),(9,16),(4,14)],fill=C('f8e4d4'))
    d.polygon([(3,9),(5,6),(8,4),(13,5),(17,4),(18,7),(17,10),(14,13),(9,14),(5,12)],fill=C('cc3444'))
    d.polygon([(5,9),(7,7),(10,7),(9,10),(7,11)],fill=C('e45864'))
    d.ellipse([12,5,16,9],fill=C('fff8ee'));d.ellipse([13,6,15,8],fill=C('d8b8a4'))
    d.line([(8,13),(11,11),(12,9)],fill=C('f8d0c8'));d.line([(5,10),(7,9)],fill=C('f8d0c8'));d.line([(12,12),(14,11)],fill=C('f8d0c8'))
    d.line([(4,13),(9,15),(14,14),(19,10)],fill=C('dcb8a4'))
    I['meat']=outline(im)
_meat()
# turner seen at an angle: slotted steel head, thin neck, black riveted handle
def _turner():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.polygon([(1,5),(6,1),(13,7),(8,12)],fill=C('c8cede'))
    d.line([(1,5),(6,1)],fill=C('ffffff'));d.line([(8,12),(13,7)],fill=C('8c94ac'))
    for a,b in(((4,5),(8,8)),((6,3),(10,6)),((3,7),(6,10))): d.line([a,b],fill=C('4a2e26'))
    d.line([(10,9),(13,11)],fill=C('9aa0b8'),width=2)
    d.line([(13,11),(19,15)],fill=C('2c2830'),width=4);d.line([(13,10),(18,13)],fill=C('645c68'))
    d.point([(15,12),(18,14)],fill=C('e8ecf4'))
    I['spatula']=outline(im)
_turner()
# thin, ragged, curled flakes: separate ribbons rather than round lumps
grid('bonito',{'a':'f6c8a8','b':'e09c7c','c':'b86c54','w':'ffe8d8','k':'8c4c3c'},[
".........ww.........",
".....aa...waa.......",
"....a..bb...aab.....",
"....bb..aab...b.ww..",
"..ww..c..aab....aab.",
".aab...wwa.cc..bb...",
"aa..b.aabbb...aa..c.",
"..bbc.a...caaab..aa.",
".aaa..bbww..bb..wab.",
"a..cc...aabb...aabbc",
"bbaaawwb..cccwwb...c",
".cbbaaabbwaaabbbaac.",
"..cccbbbbbbbbbbccc..",
"....kkkccccccckk....",
])
# a few big paper-thin flakes, each curled at one edge, on a plate
def _bonito():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.ellipse([0,11,21,17],fill=C('f4f6fc'),outline=C('b8bed4'))
    def flake(pts,c,fold):
        d.polygon(pts,fill=C(c),outline=INK);d.line(fold,fill=C('fff0e2'))
    flake([(8,1),(13,0),(12,3),(17,4),(15,9),(10,8),(6,10),(7,5)],'eeb090',[(9,3),(11,5),(14,6)])
    flake([(1,7),(5,4),(7,7),(11,6),(10,11),(12,13),(5,15),(5,11),(2,12)],'f8c8a8',[(4,7),(6,10),(8,12)])
    flake([(12,7),(16,8),(20,6),(19,11),(21,13),(15,15),(9,14),(13,11)],'e49c7c',[(18,9),(15,11),(12,13)])
    I['bonito']=outline(im)
_bonito()
# a bag of katsuobushi: fish on the label, pink shavings spilling out
def _bonito():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.polygon([(2,2),(13,2),(14,16),(1,16)],fill=C('b8342c'))
    d.rectangle([2,1,13,2],fill=C('e0b050'))
    for x in range(3,14,2): d.point((x,1),fill=C('fff0b0'))
    d.rectangle([3,5,12,11],fill=C('fff4dc'))
    d.ellipse([4,6,9,10],fill=C('3c5c8c'));d.polygon([(9,8),(11,6),(11,10)],fill=C('3c5c8c'));d.point((5,7),fill=C('ffffff'));d.line([(5,9),(8,9)],fill=C('a8c0e0'))
    d.line([(3,14),(9,14)],fill=C('e0b050'))
    for pts,c in(([(11,13),(14,11),(15,14),(12,16)],'f4bc98'),([(14,12),(17,10),(18,13),(15,15)],'e49c7c'),([(15,15),(19,13),(21,16),(17,17)],'f8ccac'),([(10,15),(13,14),(16,17),(10,17)],'eca888')):
        d.polygon(pts,fill=C(c));d.line([pts[0],pts[2]],fill=C('fff0e0'))
    I['bonito']=outline(im)
_bonito()
