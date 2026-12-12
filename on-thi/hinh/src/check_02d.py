import numpy as np
from smith import *

print("=== lambda/4 transformer, real load: Z0=50, ZL=40 (common p.63) ===")
print(" Z1 =", np.sqrt(50*40))
print("=== lambda/4 with complex load ZL=100+j50 (zL=2+j1), Z0=50 ===")
zL=2+1j; GL=loc(zL); S=vswr(GL); print(" Gamma",pol(GL)," VSWR",S," WTG(zL)",wtg(GL))
dmax=cw_dist(GL,abs(GL)); dmin=cw_dist(GL,-abs(GL)); print(" dmax",dmax," dmin",dmin)
print(" check z at dmax", fmt(zin(zL,dmax),5), " z at dmin", fmt(zin(zL,dmin),5))
Rmax=50*S; Rmin=50/S; print(" Rmax",Rmax," Z1=",np.sqrt(50*Rmax),"  | Rmin",Rmin," Z1=",np.sqrt(50*Rmin))
for R,d in [(Rmax,dmax),(Rmin,dmin)]:
    Z1=np.sqrt(50*R); Zin_=Z1**2/R; print(f"  d={d:.4f}: R={R:.2f}, Z1={Z1:.2f}, Zin={Zin_:.3f}")
    # Smith on Z1-normalized chart: R/Z1 -> rotate 0.25 -> Z0/Z1
    print(f"   normalized to Z1: zA={R/Z1:.4f} -> after lambda/4 -> {Z1/R:.4f} = Z0/Z1={50/Z1:.4f}")
# bandwidth check (optional): |Gamma| vs f for the two designs, relative
def gam_vs_f(Z1, R, frel):
    th=np.pi/2*frel; t=np.tan(th); Zi=Z1*(R+1j*Z1*t)/(Z1+1j*R*t); return abs((Zi-50)/(Zi+50))
print()

print("=== Double stub: Pozar Ex 5.4: ZL=60-j80, Z0=50, open stubs, spacing lambda/8 ===")
def double_stub(yL, d):
    """stub1 at load, stub2 at d toward generator. Return list of (b1, y1, y2, b2)."""
    t=np.tan(2*np.pi*d); g,bL=yL.real,yL.imag
    disc=(1+t*t)*g - g*g*t*t
    out=[]
    if disc<0: return out
    for s in (+1,-1):
        b1=-bL+(1+s*np.sqrt(disc))/t
        y1=g+1j*(bL+b1); y2=zin(y1,d); b2=-y2.imag
        out.append(dict(b1=b1,y1=y1,y2=y2,b2=b2))
    return out
yL=1/((60-80j)/50); print(" yL",fmt(yL,4))
for s in double_stub(yL,1/8):
    print(f"  b1={s['b1']:+.4f} y1={fmt(s['y1'],4)} y2={fmt(s['y2'],4)} b2={s['b2']:+.4f}  open l1={open_stub_len(s['b1']):.4f} l2={open_stub_len(s['b2']):.4f}  short l1={short_stub_len(s['b1']):.4f} l2={short_stub_len(s['b2']):.4f}")
    row("   yL","y",yL); row("   y1 (sau stub1)","y",s['y1']); row("   y2 (sau lambda/8)","y",s['y2']); row("   stub1 target","y",1j*s['b1']); row("   stub2 target","y",1j*s['b2'])
print(" forbidden g >", 1/np.sin(2*np.pi/8)**2)
print()

print("=== Bai 3 (p.98): ZL=100+j50 (text) / 100-j50 (figure); l1 open at load, l2 short at lambda/8 ===")
for ZL in (100+50j, 100-50j):
    yL=50/ZL; print(" ZL",ZL," yL",fmt(yL,4))
    for s in double_stub(yL,1/8):
        print(f"  b1={s['b1']:+.4f} y1={fmt(s['y1'],4)} y2={fmt(s['y2'],4)} b2={s['b2']:+.4f}  open l1={open_stub_len(s['b1']):.4f}  short l2={short_stub_len(s['b2']):.4f}")
        row("   yL","y",yL); row("   y1","y",s['y1']); row("   y2","y",s['y2'])
print()

print("=== Variant: ZL=15+j10 with lambda/8 double stub (forbidden?) ===")
zL=(15+10j)/50; yL=1/zL; print(" yL",fmt(yL,4)," g>2?", yL.real>2, double_stub(yL,1/8))
# fix: add line section d0 before stub1 so that g<=2, e.g. move toward generator
for d0 in np.arange(0,0.5,0.005):
    y=zin(yL,d0)
    if y.real<=2: print(" first d0 with g<=2:", round(d0,3), fmt(y,4)); break
