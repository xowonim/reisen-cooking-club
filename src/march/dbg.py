exec(open('march/rona.py').read().split("rona(0).save")[0])
h=head()
for y in range(14,30):
    print(y,''.join('.' if not h.getpixel((x,y))[3] else 'K' if h.getpixel((x,y))==K else 'h' if h.getpixel((x,y)) in(hair,hd,hl) else 'S' if h.getpixel((x,y))==S else '?' for x in range(36)))
