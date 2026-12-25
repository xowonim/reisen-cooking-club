# 레이센표 와사비 떡볶이: the usual tteokbokki, just turned wasabi green
import colorsys
def _wasabi():
    im=A['tteok'].copy();p=im.load()
    for x in range(48):
        for y in range(32):
            r,g,b,a=p[x,y]
            if not a or (r,g,b)==K[:3]:continue
            h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255)
            # red sauce and everything warm in it goes yellow-green; the plate is already green-blue
            if(h<.14 or h>.94)and s>.3:
                p[x,y]=tuple(int(v*255) for v in colorsys.hls_to_rgb(.22+(h if h<.5 else h-1)*.35,min(.92,l+.05),min(s,.65)))+(a,)
    return im
A['wasabitteok']=_wasabi()
