import numpy as np
from smith import *

def report(yL, title, w=None, Z0=50, stubZ0=None):
    print(f"--- {title}: yL={fmt(yL,4)}  |G|={abs(loc(yL)):.4f}  WTG(yL)={wtg(loc(yL)):.4f}  VSWR={vswr(loc(yL)):.4f}")
    for k,s in enumerate(single_stub(yL),1):
        bs=s['bs']; bs_n = bs if stubZ0 is None else bs*stubZ0/Z0
        lo=open_stub_len(bs_n); ls=short_stub_len(bs_n)
        # verify: y(d) with zin formula on admittance
        yd=zin(yL, s['d'])
        line=f"  sol{k}: d={s['d']:.4f}  yd={fmt(s['yd'],4)} (check {fmt(yd,4)})  WTG={wtg(s['loc']):.4f}  b_stub={bs:+.4f}"
        if stubZ0: line+=f" (norm to stub {bs_n:+.4f})"
        line+=f"  open l={lo:.4f}  short l={ls:.4f}"
        if w:
            B=bs/Z0
            line+= f"  | lumped: C={B/w*1e12:.2f} pF" if B>0 else f"  | lumped: L={1/(w*-B)*1e9:.2f} nH"
        print(line)
        # stub endpoint WTG on chart for open/short
        g_stub=loc(1j*bs_n)
        print(f"         stub target y=j{bs_n:+.4f}: WTG={wtg(g_stub):.4f} (open starts 0.0000, short starts 0.2500)")
    return single_stub(yL)

print("=== Bai mau: ZL=25-j50, Z0=50, f=100 MHz (common Ex9/10 p.65-68) ===")
zL=(25-50j)/50; yL=1/zL; print("zL",fmt(zL),"GammaL",pol(loc(zL)),"WTG(zL)",round(wtg(loc(zL)),4))
report(yL,"Ex9/10",w=2*np.pi*100e6)
print()

print("=== HK241 C1: |G|=0.6, theta=57.6 deg (d_max=0.08) ===")
GL=0.6*np.exp(1j*np.radians(57.6)); zL=val(GL); print("zL",fmt(zL,4),"ZL",fmt(zL*50,2))
yL=1/zL; report(yL,"HK241 open stub")
Pav=5**2/(8*50); print("Pavail (5V peak, 50 ohm)",Pav," before",Pav*(1-0.36)," after",Pav)
print(" using Vmax=8,Vmin=2: |V+|=",(8+2)/2," P_L=Vmax*Vmin/(2Z0)=",8*2/100,"  Pinc=",5**2/100)
row("zL","z",zL); row("yL","y",yL)
print()

print("=== HK243 C1(d): ZL=25, target Gamma=0.5/_-30 at junction ===")
Gt=0.5*np.exp(-1j*np.radians(30)); zt=val(Gt); yt=1/zt
print("target zt",fmt(zt,4)," yt",fmt(yt,4)," Zt",fmt(zt*50,2))
yL=2+0j; print("standard topology: g along SWR circle of yL ranges", 1/vswr(loc(yL)), "to", vswr(loc(yL)), "-> need g=",round(yt.real,4), "=> infeasible")
# alternative: stub at load then line d
for sgn in (+1,-1):
    b=sgn*np.sqrt(5/3); y1=yL+1j*b; g1=loc(y1)   # location of y-reading
    Gz=-g1   # physical Gamma of impedance
    print(f" stub at load b={b:+.4f}: |Gamma|={abs(Gz):.4f}, angle(Gamma_z)={ang(Gz):.2f}; open l={open_stub_len(b):.4f}")
    # rotate Gamma_z clockwise to -30
    d=cw_dist(Gz, Gt); print(f"   line d={d:.4f} lambda (rotate {720*d:.2f} deg cw);  check Gamma at junction:", pol(rot(Gz,d)))
    zj=val(rot(Gz,d)); print("   z at junction", fmt(zj,4))
    row("   yL","y",yL); row("   y after stub","y",y1); row("   z after stub","z",1/y1); row("   target zt","z",zt)
print()

print("=== Bai 4 (p.99): Rs=50, l=2.2, ZL=30-j20, open stub; Vs=2 V rms ===")
zL=(30-20j)/50; yL=1/zL; print("zL",fmt(zL),"yL",fmt(yL,4))
report(yL,"Bai4")
print(" Pmax = Vrms^2/(4Rs) =", 2**2/(4*50), "W")
GL=loc(zL); I_no = None
# without matching: Zs=Z0 -> P_L = Pav*(1-|G|^2)
print(" without match: P_L =", 0.02*(1-abs(GL)**2), "W  (|G|=",abs(GL),")")
print()

print("=== Bai 1 (p.94-96): ZL=30-j40, d=0.2083, Lstub=0.1136 short ===")
zL=(30-40j)/50; GL=loc(zL); yL=1/zL
print("zL",fmt(zL),"Gamma",pol(GL),"SWR",vswr(GL),"yL",fmt(yL,4),"WTG(yL)",wtg(loc(yL)))
dmax=cw_dist(GL,abs(GL)); dmin=cw_dist(GL,-abs(GL)); print("dmax",dmax,"dmin",dmin)
report(yL,"Bai1")
yd=zin(yL,0.2083); print(" y at d=0.2083:",fmt(yd,4))
ys=-1j/np.tan(2*np.pi*0.1136); print(" short stub 0.1136 gives y=",fmt(ys,4))
ytot=yd+ys; print(" total y=",fmt(ytot,4)," Gamma",pol(loc(ytot))," SWR",vswr(loc(ytot)))
print(" correct short stub for d=0.2083:", short_stub_len(-zin(yL,0.2083).imag))
print()

print("=== Variant p.77-79: ZL=50/(2+j(2+sqrt3)), stub Z0s=100 short ===")
yL=2+1j*(2+np.sqrt(3)); print("yL",fmt(yL,4),"WTG(yL)",wtg(loc(yL)))
report(yL,"stub 100 ohm",stubZ0=100)
print()

print("=== Example 13 (p.80): ZL=75-j20 short stub ===")
zL=(75-20j)/50; yL=1/zL; report(yL,"Ex13")
