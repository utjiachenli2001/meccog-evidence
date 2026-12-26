"""measure.py - second, independent reading of the values that had to be measured off a figure.
Bars are found by their fill colour, axis ticks by the short dark strokes left of the axis line.
Usage: measure.py   (reads the figure files of the open papers in files/PMC.../)"""
from PIL import Image
import numpy as np
def load(p): return np.asarray(Image.open(p).convert("RGB")).astype(int)
def bar_top(a,x0,x1,y0,y1,rgb,tol=60,frac=0.6):
    """first row (from the top) in which `frac` of the columns x0..x1 have the fill colour"""
    s=a[y0:y1,x0:x1]; ok=(np.abs(s-np.array(rgb)).max(axis=2)<tol).mean(axis=1)
    r=np.where(ok>=frac)[0]; return y0+int(r[0]) if len(r) else None
def ticks(a,x0,x1,y0,y1,dark=130,frac=0.75):
    s=a[y0:y1,x0:x1].max(axis=2); r=np.where((s<dark).mean(axis=1)>=frac)[0]+y0
    g=[]
    for v in r:
        if g and v-g[-1][-1]<=1: g[-1].append(int(v))
        else: g.append([int(v)])
    return [sum(k)/len(k) for k in g]
if __name__=="__main__":
    import sys
    for name,f in (("krog","files/PMC12758178/KAUP_A_2576613_F0001_C.jpg"),("larra","files/PMC7285605/13024_2020_382_Fig4_HTML.jpg"),("blan","files/PMC11839026/nihpp-2025.02.09.637107v2-f0007.jpg"),("pd","files/PMC13260029/12035_2026_5996_Fig4_HTML.jpg")):
        a=load(f); print(name,a.shape)
        if name=="krog":
            t=ticks(a,81,87,20,240); b=bar_top(a,124,136,100,229,(236,0,140)); print(" ticks",t,"E4 bar top",b)
        if name=="larra":
            t=ticks(a,603,607,int(662*.45)+225,662); b=bar_top(a,630,645,int(662*.45)+240,int(662*.45)+345,(0,104,10)); print(" ticks",t,"E4 bar top",b)
        if name=="blan":
            t=ticks(a,494,498,225,350); print(" ticks",t); 
            for d,(x0,x1) in {"1":(533,545),"2":(588,599),"3":(642,653)}.items(): print("  donor",d,"E4 bar top",bar_top(a,x0,x1,240,342,(255,215,120),70,0.5))
        if name=="pd":
            off=int(452*.45); t=ticks(a,488,493,off+80,off+240); b=bar_top(a,549,566,off+150,off+232,(0,0,0)); print(" ticks",t,"E4 bar top",b)
