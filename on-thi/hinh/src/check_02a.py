import numpy as np
from smith import *

print("=== Example 8 (common p.49-51): Z0=50, ZL=25+j50, l=3.3 lambda ===")
Z0=50; ZL=25+50j; zL=ZL/Z0; GL=loc(zL)
print("zL", fmt(zL), " GammaL", fmt(GL), pol(GL), " VSWR", round(vswr(GL),3))
row("L (tai)", "z", zL)
dmax=cw_dist(GL, abs(GL)+0j); dmin=cw_dist(GL, -abs(GL)+0j)
print("dmax", round(dmax,4), "dmin", round(dmin,4), " zmax", round(vswr(GL),3), " zmin", round(1/vswr(GL),4))
l=3.3; lm=l%0.5; Gin=rot(GL,l); zi=val(Gin)
print("l mod 0.5 =", lm, " rot deg (mod 360) =", (720*l)%360, " total deg", 720*l)
print("zin", fmt(zi,4), "Zin", fmt(zi*Z0,2), " check zin()", fmt(zin(zL,l),4))
row("In", "z", zi, Gin)
yi=1/zi; print("yin", fmt(yi,4), "Yin (S)", fmt(yi/Z0,5))
row("yin (doi xung)", "y", yi)
# maxima and minima along 0..3.3
mx=[dmax+k*0.5 for k in range(10) if dmax+k*0.5<=l]; mn=[dmin+k*0.5 for k in range(10) if dmin+k*0.5<=l]
print("maxima at", [round(x,3) for x in mx], len(mx)); print("minima at", [round(x,3) for x in mn], len(mn))
# voltages: Vmax/Vmin relative |V+|
print()

print("=== Ex2.1 (Review p.3) ===")
for name,G in [("a",0.5),("b",0.5*np.exp(1j*np.radians(60))),("c",-1),("d",0.3*np.exp(-1j*np.radians(30))),("e",0),("f",1j)]:
    if G==-1: print(name,"Gamma=-1 -> z=0"); continue
    if abs(G-1j)<1e-12:
        z=val(G); print(name, "Gamma=j -> z", fmt(z), " WTG", wtg(G)); continue
    z=val(G); print(name, "Gamma", pol(G), "-> z", fmt(z,4), " WTG", round(wtg(G),4) if abs(G)>0 else '-', " y", fmt(1/z,4) if abs(z)>0 else '')
print()

print("=== HK243 C1(c): ZL=25, Z0=50, L=1.35 lambda ===")
zL=0.5; GL=loc(zL); print("GammaL", pol(GL), "VSWR", vswr(GL), "WTG_L", wtg(GL))
L=1.35
dmax=cw_dist(GL, abs(GL)+0j); dmin=cw_dist(GL, -abs(GL)+0j)
print("dmax", dmax, "dmin", dmin)
mx=[dmax+k*0.5 for k in range(10) if dmax+k*0.5<=L+1e-9]; mn=[dmin+k*0.5 for k in range(10) if dmin+k*0.5<=L+1e-9]
print("maxima", mx, len(mx)); print("minima", mn, len(mn))
Gin=rot(GL,L); print("input: WTG", wtg(Gin), "angle", ang(Gin), "zin", fmt(val(Gin),4), "Zin", fmt(val(Gin)*50,3))
Vp=0.5; print("Vmax", Vp*(1+abs(GL)), "Vmin", Vp*(1-abs(GL)))
print()

print("=== Exercise 1 (p.36-37): ZL=100+j50, Z0=50, d=0.18 ===")
zL=2+1j; GL=loc(zL); Gd=rot(GL,0.18); print("GL",pol(GL),"Gd",fmt(Gd,4),pol(Gd),"Zd",fmt(val(Gd)*50,2),"VSWR",vswr(GL),"dmax",cw_dist(GL,abs(GL)),"dmin",cw_dist(GL,-abs(GL)))
print("=== Exercise 3 (p.40-41): ZL=150+j75, Z0=75, d=0.05 ===")
zL=2+1j; GL=loc(zL); Gd=rot(GL,0.05); zd=val(Gd)
print("GL", fmt(GL,4), pol(GL), " Gd", fmt(Gd,4), pol(Gd), " zd", fmt(zd,4), " Zd", fmt(zd*75,2))
row("L","z",zL); row("d=0.05","z",zd,Gd)
print("VSWR", vswr(GL), "dmax", cw_dist(GL,abs(GL)), "dmin", cw_dist(GL,-abs(GL)))
print()

print("=== Exercise 9 (p.91): 15 m, er=2.3, 220 MHz, Zin=75-j35, Z0=50 ===")
c=3e8; f=220e6; er=2.3; lam=c/(f*np.sqrt(er)); L=15
print("lambda", lam, " L/lambda", L/lam, " mod 0.5", (L/lam)%0.5)
zi=(75-35j)/50; Gi=loc(zi); print("zin", fmt(zi), "Gin", pol(Gi), "WTG_in", wtg(Gi), " VSWR", vswr(Gi))
dl=(L/lam)%0.5
GLd=rot(Gi,-dl)   # toward load
zL=val(GLd); print("zL", fmt(zL,4), " ZL", fmt(zL*50,3), " WTG_L(=WTL view)", wtg(GLd))
print("check zin(zL, L/lam)", fmt(zin(zL, L/lam),4))
yL=1/zL; print("yL", fmt(yL,4), " YL (S)", fmt(yL/50,6))
w=2*np.pi*f; ZLv=zL*50
if ZLv.imag>0: print("series L =", ZLv.imag/w*1e9, "nH")
else: print("series C =", 1/(w*abs(ZLv.imag))*1e12, "pF")
row("in","z",zi); row("L","z",zL,GLd); row("yL","y",yL)
print()

print("=== Example 11 (p.52-54): ZL=50+j25, R=30 shunt at 0.3, total 0.6 ===")
zL=1+0.5j; zA=zin(zL,0.3); yA=1/zA; yB=yA+50/30; zB=1/yB; zi=zin(zB,0.3)
print("zA", fmt(zA,4), "yA", fmt(yA,4), "yB", fmt(yB,4), "zB", fmt(zB,4), "zin", fmt(zi,4), "Zin", fmt(zi*50,2))
row("L","z",zL); row("A (0.3)","z",zA,rot(loc(zL),0.3)); row("yA","y",yA); row("yB","y",yB); row("zB","z",zB); row("in","z",zi)
