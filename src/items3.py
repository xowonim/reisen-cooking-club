# drawn with the reference photos: waxy yellow potato, smooth beige egg
grid('potato',{'y':'e2bc62','l':'f4da8c','w':'fcebb0','d':'bc9040','b':'8c6428'},[
".......yyyyy......",
".....llllyyyyy....",
"...llwwlllyybyyd..",
"..llwwllyyyyyyyyd.",
".lllwlyybyyyyyyydd",
".llllyyyyyyyyyyydd",
"llbyyyyyyyybyyyddd",
"lyyyyyyyyyyyyyyddd",
"yyyyybyyyyyyyydddd",
".yyyyyyyyyydbddd..",
"..dyyyyyyddddddd..",
"....dddddddddd....",
])
grid('egg',{'o':'eecfa4','l':'f8e4c4','w':'fffaf0','d':'d4ac7c','s':'bc9464'},[
"......oo......",
"....lllooo....",
"...llwwloooo..",
"..llwwwlooooo.",
"..llwwlooooooo",
".lllwlooooooodo".replace('do','d')[:14],
".lllloooooooood"[:14],
".lloooooooooodd"[:14],
".llooooooooooddd"[:14],
".ooooooooooodd",
"..ooooooooodds",
"...ooooooddds.",
".....ddddss...",
])
# raw beef cut: thick slab, white fat cap along the top, marbling, side face
grid('meat',{'r':'b8283a','m':'d43c4c','h':'e8606c','f':'f8e8d8','g':'dcc0a8','d':'7c1824'},[
"......ffffffff....",
"...fffffffffffff..",
".ffffmmhmmmmmfffg.",
"fffmmmfmmmfmmmmffg",
"ffmhmffmmmmffmmmfg",
"fmmmffmmhmmmfmmmmg",
"fmmfmmmmmffmmmfmmg",
"gmmmmhmffmmmmffmrg",
"grmmmmmfmmhmffmrrg",
"dgrrrmmmmmmmrrrgg.",
"ddggrrrrrrrrggg...",
"dddddgggggggdd....",
".dddddddddddd.....",
])
# Korean curry powder pouch: yellow, red logo, curry-rice picture
grid('curry',{'y':'ffc81c','l':'ffe468','d':'d89c00','r':'d8282c','w':'ffffff','b':'a86018','c':'f07820','g':'3c8c3c','k':'f4d478'},[
"..dydydydydydy..",
"..yyyyyyyyyyyd..",
"..lyrrrrrrrryd..",
"..lrrwrrwwrrrd..",
"..lyrrrrrrrryd..",
"..lyyyyyyyyyyd..",
"..lyggyyyyyyyd..",
"..lwwwwbbbbbyd..",
"..wwwwwbbkbcbd..",
"..lwwwbcbbbkbd..",
"..lywwwbbbbbyd..",
"..lyyyyyyyyyyd..",
"..dydydydydydy..",
])
# sesame oil: amber glass, gold cap, yellow label with sesame seeds
grid('sesameoil',{'c':'e8b830','k':'a87c14','a':'b86810','h':'eca848','b':'6c3008','y':'ffd838','r':'c82c24','s':'fff4cc','t':'9c6c20'},[
"....cccck....",
"....cccck....",
".....haab....",
".....haab....",
"....haaaab...",
"...haaaaaab..",
"..haaaaaaaab.",
"..yyyyyyyyyy.",
"..yrrrrrrrry.",
"..yyyyyyyyyy.",
"..yystyystyy.",
"..ytyystyysy.",
"..yyyyyyyyyy.",
"..haaaaaaaab.",
"...bbbbbbbb..",
])
# bamboo rolling mat: horizontal slats, cotton strings, one rolled edge
def _mat():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.rectangle([2,3,18,15],fill=C('e8d090'))
    for y in range(4,16,2): d.line([(2,y),(18,y)],fill=C('b89850'))
    for x in(5,10,15): d.line([(x,2),(x,16)],fill=C('fffdf2'));d.point((x,1),fill=C('fffdf2'));d.point((x+1,17),fill=C('fffdf2'))
    d.ellipse([16,2,20,16],fill=C('d8bc74'));d.line([(17,4),(17,14)],fill=C('f4e4ac'));d.line([(19,5),(19,13)],fill=C('9c7c38'))
    I['mat']=outline(im)
_mat()
# garae-tteok cut for tteokbokki: white cylinders with round ends, loosely piled
def _tteok():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    def rod(x0,y0,x1,y1):
        for r,col in((3,INK),(2,C('f6efdc'))):
            d.line([(x0,y0),(x1,y1)],fill=col,width=2*r+1);d.ellipse([x0-r,y0-r,x0+r,y0+r],fill=col);d.ellipse([x1-r,y1-r,x1+r,y1+r],fill=col)
        d.line([(x0,y0-1),(x1,y1-1)],fill=C('ffffff'));d.line([(x0+1,y0+2),(x1,y1+2)],fill=C('dccfb0'))
        d.ellipse([x1-2,y1-2,x1+2,y1+2],fill=C('ffffff'),outline=C('cbbb98'))
    rod(5,5,14,3);rod(4,14,11,8);rod(9,14,18,11)
    I['ricecake']=im
_tteok()
# flat fish cake sheets (sagak eomuk), golden with browned freckles
def _eomuk():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    def sheet(pts,c,edge):
        d.polygon(pts,fill=C(c),outline=INK);d.line([(pts[3][0]+1,pts[3][1]-1),(pts[2][0]-1,pts[2][1]-1)],fill=C(edge))
    sheet([(6,1),(20,3),(18,11),(4,9)],'c8843c','a86428')
    sheet([(3,4),(18,6),(16,14),(1,12)],'dca050','b87430')
    sheet([(2,8),(16,9),(15,16),(1,15)],'ecb664','c08038')
    for x,y in((5,11),(9,10),(12,13),(7,13),(4,13),(13,11),(10,14)): d.point((x,y),fill=C('b8702c'))
    for x,y in((6,10),(10,12),(14,12)): d.point((x,y),fill=C('fcd690'))
    I['fishcake']=im
_eomuk()
# white sugar: torn-open pouch with a heaped wooden spoon
grid('sugar',{'w':'ffffff','s':'e6e8f2','d':'b8bed4','p':'f4647c','q':'c8405c','n':'b87c44','m':'dca468'},[
"..wswswsws........",
"..wwwwwwwwd.......",
"..ppppppppq.......",
"..ppwwwwppq.......",
"..ppppppppq.......",
"..wwwwwwwwd.......",
"..wwwwwwwwd.......",
"..wwwwwwww..ww....",
"..wwwwwwd.wwwwws..",
"..wwwwwd.wwswwwsd.",
"..sddddd.mmmmmmmnnnn",
"..........nnnnnn..",
])
# clear golden stock in a small pot with a ladle
grid('broth',{'s':'c4c9da','l':'f0f2f8','g':'8c94ac','o':'e8ac30','y':'fcd468','k':'4a3438','n':'3c8c3c','h':'fff0b0'},[
"..............gg..",
".............gg...",
"............gg....",
"...lllllllllggl...",
".llooooooooggoooll.",
".loyyhooooggooool.",
".lloyyooosssoonll.",
".slllooosggsoolls.",
"kkslllllllllllssk",
"k.sssssssssssssg.k",
"..lssssssssssssg..",
"..lssssssssssssg..",
"...gggggggggggg...",
])
