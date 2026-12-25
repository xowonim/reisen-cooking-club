# adds a hand-set 中 on the body font's own pixel grid (16 units = 1px, same box as Hangul)
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
f=TTFont('../mona/MapleSaemmul_fit.woff2')
rows=["....#....","....#....","#########","#...#...#","#...#...#","#########","....#....","....#....","....#...."]
pen=TTGlyphPen(None)
for r,row in enumerate(rows):
    y1=192-r*16;y0=y1-16;c=0
    while c<len(row):
        if row[c]=='#':
            e=c
            while e<len(row) and row[e]=='#':e+=1
            pen.moveTo((c*16,y0));pen.lineTo((c*16,y1));pen.lineTo((e*16,y1));pen.lineTo((e*16,y0));pen.closePath();c=e
        else:c+=1
name='uni4E2D';f.setGlyphOrder(f.getGlyphOrder()+[name]);f['glyf'][name]=pen.glyph();f['glyf'].glyphOrder=f.getGlyphOrder()
f['hmtx'][name]=(160,0)
if 'vmtx' in f:f['vmtx'][name]=(240,0)
for t in f['cmap'].tables:
    if t.isUnicode():t.cmap[0x4E2D]=name
f['maxp'].numGlyphs=len(f.getGlyphOrder())
f.flavor='woff2';f.save('/home/claude/fonts/body.woff2')
