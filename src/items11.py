# doenjang: the same store tub as gochujang, in brown, with soybeans on the label
grid('doenjang',{'r':'a8641c','d':'7a4410','h':'d89848','w':'fff2d8','y':'e8c050','l':'fff0a0','s':'b88820'},[
"..hhhhhhhhhhhhhhhh..",
".rrrrrrrrrrrrrrrrrr.",
".dddddddddddddddddd.",
"..rrrrrrrrrrrrrrrd..",
"..rhwwwwwwwwwwwwrd..",
"..rhwwwwlyywwwwwrd..",
"..rhwwwwyyyswwwwrd..",
"..rhwlyywsswlyywrd..",
"..rhwyyyswwwyyyswd..",
"..rhwwsswwwwwsswrd..",
"..rhwwwwwwwwwwwwrd..",
"..rhssssssssssssrd..",
"...rrrrrrrrrrrrdd...",
"...dddddddddddddd...",
])
# perilla: round heart-shaped leaf, saw edge, stem, paired veins
def _leaf():
    g=['..........g.........',
       '.........ggg........']
    half=[1,2,3,5,6,6,8,7,9,8,9,8,8,6,5,3]  # half widths, jagged like the real edge
    W_,H_=20,22;im=Image.new('RGBA',(W_,H_));d=ImageDraw.Draw(im)
    for j,h in enumerate(half):d.line([(10-h,j+1),(10+h-1,j+1)],fill=C('3f8c34'))
    d.line([(10,3),(10,21)],fill=C('c0e890'))
    for y,dx in((6,4),(9,6),(12,6),(15,4)):
        d.line([(10,y),(10-dx,y-3)],fill=C('78bc50'));d.line([(10,y),(10+dx-1,y-3)],fill=C('78bc50'))
    I['perilla']=outline(im)
_leaf()
# sesame: a white bowl filled with roasted seeds
def _sesame():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.chord([1,0,20,17],0,180,fill=C('f4f6fc'));d.arc([1,0,20,17],10,80,fill=C('b8c0d4'),width=2)
    d.line([(2,11),(19,11)],fill=C('6c90d8'))
    d.ellipse([1,2,20,11],fill=C('d0d6e6'));d.ellipse([3,3,18,10],fill=C('c89848'));d.ellipse([5,1,16,8],fill=C('c89848'))
    for x,y in((7,2),(11,2),(9,4),(13,4),(5,5),(15,6),(11,6),(7,7),(13,8),(4,7),(9,8)):
        d.point([(x,y),(x+1,y)],fill=C('fff0c4'));d.point((x+2,y),fill=C('8c6428'))
    I['sesame']=outline(im)
_sesame()
grid('barley',{'g':'c8dcec','a':'c8801c','l':'e8a840','c':'3c6cb4','w':'ffffff'},[
"....cccc....",
"....cccc....",
"....gggg....",
"..gggggggg..",
".gwaaaaaaag.",
".gwllllllag.",
".gwaaaaaaag.",
".gwallaaaag.",
".gwaaallaag.",
".gwaaaaaaag.",
".gwalaaalag.",
".gaaaaaaaag.",
"..gggggggg..",
])
grid('hojicha',{'b':'8c5028','d':'60301c','h':'b47848','w':'fff2d8','t':'a85c20','k':'d8b060'},[
"..kkkkkkkk..",
".kkkkkkkkkk.",
".dddddddddd.",
".bhbbbbbbbd.",
".bhwwwwwwbd.",
".bhwwwttwbd.",
".bhwwtttwbd.",
".bhwttwwwbd.",
".bhwtwwwwbd.",
".bhwwwwwwbd.",
".bhbbbbbbbd.",
"..dddddddd..",
])
grid('oolong',{'p':'b85c38','d':'844028','h':'dc8c60','k':'5c2c1c'},[
"........kk........",
"......pppppp......",
"....dddddddddd....",
"hh.pphppppppppp...",
".phpphpppppppppppp",
"..pphhppppppppp..p",
"...phhppppppppp..p",
"...pppppppppppppp.",
"...ppppppppppppd..",
"....ppppppppppd...",
"......dddddddd....",
])
