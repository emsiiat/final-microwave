import numpy as np
from smith import *

def elem_series(x, R0, w):
    X=x*R0
    if w is None: return f"X={X:+.2f} ohm"
    return f"series L={X/w*1e9:.3f} nH" if X>0 else f"series C={1/(w*-X)*1e12:.3f} pF"
def elem_shunt(b, R0, w):
    B=b/R0
    if w is None: return f"B={B:+.5f} S"
    return f"shunt C={B/w*1e12:.3f} pF" if B>0 else f"shunt L={1/(w*-B)*1e9:.3f} nH"

def gamma_type(zL, R0, w):
    """Slides' 'Gamma' network: series x1 next to load, shunt b2 at source side."""
    r,xL=zL.real,zL.imag
    sols=[]
    if r>1: return sols
    for s in (+1,-1):
        X=s*np.sqrt(r*(1-r)); x1=X-xL; zt=r+1j*X; yt=1/zt; b2=-yt.imag
        sols.append(dict(x1=x1,zt=zt,yt=yt,b2=b2,e1=elem_series(x1,R0,w),e2=elem_shunt(b2,R0,w)))
    return sols
def gamma_inv_type(zL, R0, w):
    """Slides' inverted-Gamma network: shunt b2 next to load, series x1 at source side."""
    yL=1/zL; g,bL=yL.real,yL.imag
    sols=[]
    if g>1: return sols
    for s in (+1,-1):
        B=s*np.sqrt(g*(1-g)); b2=B-bL; yt=g+1j*B; zt=1/yt; x1=-zt.imag
        sols.append(dict(b2=b2,yt=yt,zt=zt,x1=x1,e1=elem_series(x1,R0,w),e2=elem_shunt(b2,R0,w)))
    return sols

print("=== L network: ZL=10-j40, R0=50, w=1e9 (common p.70-75, Hieu p.39-41) ===")
zL=(10-40j)/50; yL=1/zL; print("zL",fmt(zL),"yL",fmt(yL,4))
print("-- inverted-Gamma (shunt at load, series at source) --")
for s in gamma_inv_type(zL,50,1e9):
    print(" b2=%+.4f  yt=%s  zt=%s  x1=%+.4f  | %s ; %s"%(s['b2'],fmt(s['yt'],4),fmt(s['zt'],4),s['x1'],s['e2'],s['e1']))
    row("  zL","z",zL); row("  yL","y",yL); row("  yt","y",s['yt']); row("  zt","z",s['zt']); row("  center","z",1+0j)
print("-- Gamma (series at load, shunt at source) --")
for s in gamma_type(zL,50,1e9):
    print(" x1=%+.4f  zt=%s  yt=%s  b2=%+.4f  | %s ; %s"%(s['x1'],fmt(s['zt'],4),fmt(s['yt'],4),s['b2'],s['e1'],s['e2']))
    row("  zL","z",zL); row("  zt","z",s['zt']); row("  yt","y",s['yt'])
# verify full network input impedance
for s in gamma_inv_type(zL,50,1e9):
    y=yL+1j*s['b2']; z=1/y+1j*s['x1']; print(" verify invG ->", fmt(z,6))
for s in gamma_type(zL,50,1e9):
    z=zL+1j*s['x1']; y=1/z+1j*s['b2']; print(" verify G ->", fmt(1/y,6))
print()

print("=== p.102 Cau 2(b): ZL=40+j40, Z0=50, Gamma type (no f) ===")
zL=(40+40j)/50; print("zL",fmt(zL),"yL",fmt(1/zL,4))
for s in gamma_type(zL,50,None):
    print(" x1=%+.4f zt=%s yt=%s b2=%+.4f | %s ; %s"%(s['x1'],fmt(s['zt'],4),fmt(s['yt'],4),s['b2'],s['e1'],s['e2']))
    row("  zL","z",zL); row("  zt","z",s['zt']); row("  yt","y",s['yt'])
print(" inverted-Gamma also possible?", gamma_inv_type(zL,50,None) and 'yes')
print()

print("=== p.83 Cau 1(e): ZA=75, Z0=50, f=3 GHz, inverted-Gamma (L/C right before load) ===")
w=2*np.pi*3e9; zL=75/50+0j
for s in gamma_inv_type(zL,50,w):
    print(" b2=%+.4f yt=%s zt=%s x1=%+.4f | %s ; %s"%(s['b2'],fmt(s['yt'],4),fmt(s['zt'],4),s['x1'],s['e2'],s['e1']))
    row("  yL","y",1/zL); row("  yt","y",s['yt']); row("  zt","z",s['zt'])
print()

print("=== p.100 Bai 5: Zs=15+j30, Z0=75 line, ZL=75, Vs=5 peak, 2.4 GHz ===")
w=2*np.pi*2.4e9; Zs=15+30j; Vs=5
I=Vs/(Zs+75); P=0.5*abs(I)**2*75; print("no match: |I|",abs(I)," P",P,"W =",10*np.log10(P/1e-3),"dBm")
Pmax=Vs**2/(8*Zs.real); print("Pmax",Pmax,"W =",10*np.log10(Pmax/1e-3),"dBm")
zs=Zs/75; ys=1/zs; print("zs",fmt(zs),"ys",fmt(ys,4))
print(" Gamma-type from source (series next to source):")
for s in gamma_type(zs,75,w):
    print("  x1=%+.4f zt=%s yt=%s b2=%+.4f | %s ; %s"%(s['x1'],fmt(s['zt'],4),fmt(s['yt'],4),s['b2'],s['e1'],s['e2']))
print(" inverted (shunt next to source):")
for s in gamma_inv_type(zs,75,w):
    print("  b2=%+.4f yt=%s zt=%s x1=%+.4f | %s ; %s"%(s['b2'],fmt(s['yt'],4),fmt(s['zt'],4),s['x1'],s['e2'],s['e1']))
# verify the single shunt C: source sees 75 || C
B=2/75; C=B/w; Zin_net=1/(1/75+1j*w*C); print(" source sees", fmt(Zin_net,4), "(want 15-j30)  C=",C*1e12,"pF")
# power with match
I=Vs/(Zs+Zin_net); print(" P delivered", 0.5*abs(I)**2*Zin_net.real)
# second solution: series C (x=-0.8 -> X=-60) next to source, then shunt L b=-2 at line side
X=-0.8*75; Bsh=-2/75
Zl=1/(1/75+1j*Bsh); Zsrc_sees=Zl+1j*X; print(" sol2: source sees", fmt(Zsrc_sees,4), " C=",1/(w*60)*1e12,"pF  L=",1/(w*2/75)*1e9,"nH")
row(" zs","z",zs); row(" ys","y",ys); row(" zs(sol2 after series)","z",zs-0.8j); row(" ys(sol2)","y",1/(zs-0.8j))
