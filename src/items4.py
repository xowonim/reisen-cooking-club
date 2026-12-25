# white egg standing, plus a cracked half showing the yolk
grid('egg',{'w':'ffffff','s':'e8e4dc','d':'c4bcae','y':'ffb414','l':'ffd860','o':'ec8c00','k':'4a2e26','c':'f4f0e6'},[
"....ww..............",
"...wwwws............",
"..wwwwwss...........",
"..wwwwwws...........",
".wwwwwwwss..........",
".wwwwwwwss..........",
"wwwwwwwwsss.........",
"wwwwwwwwssd..ylll...",
"wwwwwwwsssd.yllyyy..",
"wwwwwwwssddkyyyyyok.",
".wwwwwsssdkwwkwwkwwk",
".wwsssssddkwwwwwwssk",
"..sssssdd..kwwwwssk.",
"....dddd....kkssdk..",
])
# wasabi: squeeze tube with a fresh dollop
grid('wasabi',{'w':'ffffff','s':'d4d8e4','g':'4c9c3c','d':'2f7028','l':'b4e070','m':'8cc444','n':'5c9430'},[
"sssssssssss.........",
"wwwwwwwwwws.........",
".wwwwwwwwws.........",
".ggggggggg..........",
".gwwwwwwwg..........",
".gwlllllwg..........",
".gwwwwwwwg..........",
".ddddddddd..........",
"..wwwwwws.....l.....",
"...wwwws.....llm....",
"....gggd....llmm....",
"....gggd...llmmmmn..",
"....mm....lmmmmmmnn.",
".....lm..mmmmnnnnnn.",
])
# sesame: a wooden scoop heaped with seeds, a few spilled
def _sesame():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.line([(15,12),(20,6)],fill=C('a06a38'),width=3)
    d.chord([1,6,17,17],0,180,fill=C('b87c44'));d.ellipse([1,8,17,14],fill=C('8c5a2c'))
    d.polygon([(2,11),(5,6),(9,3),(13,6),(16,11),(12,13),(6,13)],fill=C('e8cc94'))
    im=outline(im);d=ImageDraw.Draw(im)
    for x,y in((8,4),(6,6),(10,6),(4,9),(8,8),(12,8),(6,11),(10,10),(13,11),(9,12),(3,11),(11,4)):
        d.line([(x,y),(x+1,y)],fill=C('fffaea'));d.point((x+1,y+1),fill=C('b08848'))
    I['sesame']=im
_sesame()
# stock: bowl of clear golden broth with dried anchovies and kelp
def _broth():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.chord([1,0,20,16],0,180,fill=C('f4f6fc'));d.rectangle([7,16,14,16],fill=C('c4c9da'))
    d.ellipse([1,3,20,12],fill=C('ffffff'));d.ellipse([3,4,18,11],fill=C('e8b040'));d.arc([5,5,16,10],20,160,fill=C('fcd878'))
    d.polygon([(12,4),(16,1),(19,3),(15,8)],fill=C('28503c'));d.line([(14,5),(17,3)],fill=C('4c7c5c'))
    def fish(x,y):
        d.line([(x,y),(x+4,y)],fill=C('b8c4d4'),width=2);d.line([(x+1,y),(x+3,y)],fill=C('e4ecf4'));d.point([(x+6,y-1),(x+6,y+2),(x+5,y)],fill=C('8c98ac'));d.point((x+1,y),fill=C('202830'))
    fish(5,6);fish(8,9)
    d.line([(3,13),(18,13)],fill=C('6a98d0'))
    I['broth']=outline(im)
_broth()
