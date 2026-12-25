# broth: a steel pot of clear stock with kelp and two dried anchovies in it
def _broth():
    im=Image.new('RGBA',(22,18));d=ImageDraw.Draw(im)
    d.rectangle([0,7,2,9],fill=C('8c96a8'));d.rectangle([19,7,21,9],fill=C('8c96a8'))
    d.chord([2,0,19,17],0,180,fill=C('c4ccd8'));d.arc([2,0,19,17],10,70,fill=C('8c96a8'),width=2);d.line([(4,11),(5,13)],fill=C('ffffff'))
    d.ellipse([2,3,19,12],fill=C('eef2f8'));d.ellipse([4,4,17,11],fill=C('f0bc3c'))
    d.polygon([(5,6),(9,4),(11,8),(7,10)],fill=C('2c5c3c'));d.line([(7,6),(8,8)],fill=C('4c8058'))
    for x,y in((11,6),(10,9)):
        d.line([(x,y),(x+4,y)],fill=C('dce4ec'));d.point((x+5,y-1),fill=C('dce4ec'));d.point((x+5,y+1),fill=C('dce4ec'));d.point((x,y),fill=C('3c4454'))
    d.point([(15,5),(16,6)],fill=C('ffe890'))
    I['broth']=outline(im)
_broth()
