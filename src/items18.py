# shine muscat: a bunch of big pale green grapes
def _muscat():
    im=Image.new('RGBA',(20,24));d=ImageDraw.Draw(im)
    d.line([(10,1),(10,5)],fill=C('8c6434'),width=2);d.polygon([(11,2),(16,1),(15,5),(12,5)],fill=C('5ca848'))
    out=Image.new('RGBA',(20,24))
    for x,y in((2,3),(7,2),(12,3),(0,7),(5,7),(10,7),(2,11),(8,11),(5,14)):
        g=Image.new('RGBA',(8,8));e=ImageDraw.Draw(g)
        e.ellipse([1,1,6,6],fill=C('a8d848'));e.point([(3,2),(2,3),(3,3)],fill=C('eefcb8'));e.point([(5,4),(4,5),(5,5)],fill=C('7cac30'))
        out.alpha_composite(outline(g),(x,y+1))
    im=outline(im);im.alpha_composite(out);I['muscat']=im.crop(im.getbbox())
_muscat()
grid('cola',{'r':'d82c34','d':'9c1c24','k':'3a140c','h':'7a3c20','w':'ffffff','g':'c8d8e4'},[
"...rrrr...",
"...dddd...",
"....gg....",
"...gkkg...",
"..ghkkkg..",
".ghkkkkkg.",
".rrrrrrrr.",
".rwwrrwwd.",
".rrwwwwrd.",
".rrrrrrrd.",
".ghkkkkkg.",
".ghkwkkkg.",
".ghkkkwkg.",
".ghkkkkkg.",
"..gkkkkg..",
"...gggg...",
])
def _ginger():
    # a knobby ginger hand: round fingers branching off, thin rings in the skin, one cut end
    rows=["..........ooo.......",
          ".........obbbo......",
          "...oo....obhbbo.....",
          "..obbo...obbbbo.....",
          ".obhbbo..orrrbo..oo.",
          ".obbbbo.obbbbbo.obbo",
          ".orrbbboobbbbboobhbo",
          "..obbbbbbbhhbbbbbbbo",
          "..obbbbbbhhbbbbbrro.",
          "oobbrrbbbbbbrrbbbbo.",
          "oyyobbbbbbbbbbbbbdo.",
          "oyYyobbbbbbbbbbbddo.",
          "oyyyobbbbrrbbbbddo..",
          ".oooddbbbbbddbbbo...",
          "....oodddddooobbbo..",
          "......ooooo...oddo..",
          "...............oo..."]
    pal={'o':K,'b':C('dcb070'),'h':C('f6dca4'),'r':C('a87c44'),'d':C('bc9054'),'y':C('fae888'),'Y':C('dcb840')}
    im=Image.new('RGBA',(20,len(rows)))
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c!='.':im.putpixel((i,j),pal[c])
    I['ginger']=im
_ginger()
# animal cookie cutter: a bunny-shaped metal outline
def _cutter():
    im=Image.new('RGBA',(20,22));d=ImageDraw.Draw(im)
    for b in([4,0,8,11],[11,0,15,11],[2,7,17,20]):d.ellipse(b,fill=C('ff8cac'))
    hole=Image.new('L',(20,22),0);h=ImageDraw.Draw(hole)
    for b in([5,2,7,11],[12,2,14,11],[4,9,15,18]):h.ellipse(b,fill=255)
    im.paste((0,0,0,0),(0,0),hole)
    I['cutter']=outline(im)
_cutter()
