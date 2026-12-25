# kiwi: a cut half showing the green flesh, white core and ring of seeds, whole fruit behind
def _kiwi():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.ellipse([8,0,20,11],fill=C('8c6434'));d.ellipse([10,1,17,6],fill=C('a87c48'))
    d.ellipse([1,4,15,17],fill=C('8c6434'));d.ellipse([2,5,14,16],fill=C('8cc43c'));d.ellipse([5,8,11,13],fill=C('c4e478'));d.ellipse([7,9,9,12],fill=C('f8fce0'))
    d.point([(5,8),(8,7),(11,8),(12,11),(11,14),(8,15),(5,13),(4,11)],fill=C('2c3018'))
    I['kiwi']=outline(im)
_kiwi()
# miso: light brown paste in a wooden bowl with a wooden spoon
grid('miso',{'p':'e8b860','l':'ffd890','d':'b8843c','w':'a86430','h':'c88850','k':'784420'},[
"..............hh..",
".............hw...",
"............hw....",
".....llll..hw.....",
"...llppppllw......",
"..lppppdpppppl....",
".kkkkkkkkkkkkkkk..",
".hhwwwwwwwwwwwwk..",
".hwwwwwwwwwwwwwk..",
"..hwwwwwwwwwwwk...",
"...hwwwwwwwwwk....",
"....kkkkkkkkk.....",
])
