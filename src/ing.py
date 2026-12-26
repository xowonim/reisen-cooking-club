from PIL import Image,ImageDraw,ImageFont
K=(74,46,38,255)
def C(h):return tuple(int(h[i:i+2],16) for i in(0,2,4))+(255,)
P={'c':C('b8702c'),'o':C('e09c48'),'w':C('fff4d8'),'m':C('ffe6b0'),'s':C('f0cc88'),
   'D':C('3c8028'),'g':C('68b438'),'l':C('a4dc5c'),'y':C('dcf4a0'),
   'R':C('b82828'),'r':C('e84438'),'p':C('ff8068'),'h':C('ffd8c8'),'G':C('58a83c'),'K':C('2c1810'),'a':C('ff8c50'),'b':C('e85c28'),'e':C('ffc49c'),'F':C('2e6c28')}
BREAD=["................",
"...cccc..cccc...",
"..coooocccooooc.",
".cowwwwooowwwwoc",
".cowwwwwwwwwwwoc",
".cowwmwwwwwwwmoc",
"..cowwwwwwwmwoc.",
"..cowwwwwwwwmoc.",
"..cowwwwmwwwmoc.",
"..cowwwwwwwwmoc.",
"..cowmwwwwwwmoc.",
"..cowwwwwwmmsoc.",
"..cowwmmmmmssoc.",
"..coooooooooooc.",
"...ccccccccccc..",
"................"]
LETTUCE=["................",
".....gg..gg.....",
"...gglggglllg...",
"..gllllgllyllg..",
".gllyllllyllgg..",
".gglllylyllllllg",
"..gllllyylllyyg.",
".glyyllyylyylg..",
"gllllyyyyyllllg.",
".gggllyyylllggg.",
"..Dglllyyllllg..",
"..gllggyygggllg.",
"...gg.gyyg..gg..",
"......DyyD......",
"......DssD......",
"................"]
TOMATO=["................",
".......F........",
"....G..F..G.....",
".....GGFGGG.....",
"...rrGGFGGGrr...",
"..rppGGrGGrrrr..",
".rphhpGrrGrrrrr.",
".rphpprrrrrrrrR.",
".rpprrrrrrrrrrR.",
".rprrrrrrrrrrrR.",
".rrrrrrrrrrrrRR.",
"..rrrrrrrrrrRR..",
"..RrrrrrrrrRRR..",
"...RRrrrrRRRR...",
".....RRRRRR.....",
"................"]
SHRIMP=["................",
".....aaaaaa.....",
"...aaeeeaaaaa...",
"..aeeaaabaabaa..",
".aeaabaaabaabaa.",
".aaabaabbbbbaKa.",
".abaab.....baaa.",
".aaaa.......abb.",
".babaa...R...b..",
"..aaaa..RR....b.",
"..baba.rrr......",
"...aaaarrr......",
"....baarrrr.....",
".......rr.rr....",
"................",
"................"]
def icon(g):
    im=Image.new('RGBA',(18,18))
    for y,row in enumerate(g):
        for x,ch in enumerate(row[:16]):
            if ch!='.':im.putpixel((x+1,y+1),P[ch])
    a=im.load();o=im.copy();q=o.load()
    for y in range(18):
        for x in range(18):
            if not a[x,y][3] and any(0<=x+i<18 and 0<=y+j<18 and a[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))):q[x,y]=K
    return o
ICONS={'bread':icon(BREAD),'lettuce':icon(LETTUCE),'tomato':icon(TOMATO),'shrimp':icon(SHRIMP)}
