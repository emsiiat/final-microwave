"""Check every formula, key sequence and sample number printed on on-thi/to-A4.pdf.

Each formula is typed here exactly as written on the sheet, then compared with an
independent calculation (amp.py, smith.py, snet-free matrix algebra) or with exam answers.
"""
import sys
import numpy as np
from amp import (P, pol, cf, dBm, dB, gamma, zof, delta, gin, gout, GT, GA, GP, kfac, scm, gtmax,
                 noise_F, noise_circle, stab_circles, gtumax, pavs)
import smith as sm

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

bad = 0


def ok(name, a, b, tol=1e-6):
    global bad
    good = np.all(np.abs(np.asarray(a) - np.asarray(b)) <= tol)
    bad += (not good)
    print(("  dung  " if good else "**SAI** "), name, "" if good else f"{a} vs {b}")


rad = np.radians
conj = np.conj
rng = np.random.default_rng(1)

print("== MAT 1: day truyen song")
Z0 = 50.0
Vs, Zs, ZL, l = 300, 50, 75, .15
bl = 2 * np.pi * l
GL = gamma(ZL)
t = np.tan(bl)
Zin = Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)
Ii = Vs / (Zs + Zin); Vi = Ii * Zin
Vp = Vi / (P(1, 54) + GL * P(1, -54))
VL = Vp * (1 + GL); IL = Vp * (1 - GL) / Z0
print("  Ex1.4:", cf(Zin, 2), pol(Vi, 1), pol(VL, 1), "PL", .5 * (VL * conj(IL)).real)
ok("V+ = Vs/2 goc -bl khi Zs=Z0", Vp, Vs / 2 * P(1, -54))
ok("PL = Pavs(1-|G|^2)", .5 * (VL * conj(IL)).real, Vs ** 2 / (8 * Zs) * (1 - abs(GL) ** 2))
ok("Pin = PL", .5 * (Vi * conj(Ii)).real, .5 * abs(IL) ** 2 * 75)
for _ in range(3):
    ZL = rng.uniform(10, 150) + 1j * rng.uniform(-80, 80); V = 1.7 * P(1, 33); G = gamma(ZL)
    Vin = V * (P(1, 90) + G * P(1, -90)); Iin = V / Z0 * (P(1, 90) - G * P(1, -90))
    ok("lambda/4: VL = -j Z0 Iin", V * (1 + G), -1j * Z0 * Iin)
    ok("lambda/4: Zin = Z0^2/ZL", Vin / Iin, Z0 ** 2 / ZL)
    d = np.linspace(0, .5, 200001); v = abs(np.exp(2j * np.pi * d) + G * np.exp(-2j * np.pi * d))
    th = np.degrees(np.angle(G)); dmx = (th / 720) % .5; dmn = (dmx + .25) % .5
    ok("dmax = th/720", dmx, d[np.argmax(v)], 1e-5); ok("dmin", dmn, d[np.argmin(v)], 1e-5)
    ok("thL = 720 dmin - 180", P(1, 720 * dmn - 180), P(1, th))
    S = (1 + abs(G)) / (1 - abs(G))
    ok("Z tai bung = Z0 S", zof(G * P(1, -720 * dmx)), Z0 * S); ok("Z tai nut = Z0/S", zof(G * P(1, -720 * dmn)), Z0 / S)
    ok("WTG = .25 - th/720", (0.25 - th / 720) % .5, sm.wtg(G))
S = 4; G = (S - 1) / (S + 1) * P(1, 720 * .08); print("  HK241(a): ZL =", cf(zof(G), 1))

print("== MAT 1: stub, mang L, lambda/4, stub doi")
for zL in (.5 - 1j, 1.5 + .7j, .2 + .9j):
    yL = 1 / zL; g = abs(sm.loc(yL)); b = 2 * g / np.sqrt(1 - g * g)
    for s in (1, -1):
        yd = 1 + 1j * s * b
        d = (sm.wtg(sm.loc(yd)) - sm.wtg(sm.loc(yL))) % .5
        tt = np.tan(2 * np.pi * d)
        ok("y(d) = (yL+jt)/(1+j yL t)", (yL + 1j * tt) / (1 + 1j * yL * tt), yd, 1e-9)
        bs = -s * b
        lo = (np.degrees(np.arctan(bs)) / 360) % .5; ls = (np.degrees(np.arctan(-1 / bs)) / 360) % .5
        ok("stub ho", 1j * np.tan(2 * np.pi * lo), 1j * bs); ok("stub ngan", -1j / np.tan(2 * np.pi * ls), 1j * bs)
        ok("ho < l/4 <=> bs>0", int(lo < .25), int(bs > 0)); ok("ngan < l/4 <=> bs<0", int(ls < .25), int(bs < 0))
        if zL == .5 - 1j:
            print(f"  mau zL=.5-j1: b={b:.3f} d={d:.3f} ho={lo:.3f} ngan={ls:.3f}")
ok("stub khac Z0: b'=b Z0s/Z0", 2.732 * 100 / 50, 5.464)
for zL in (.2 - .8j, .8 + .8j):
    r, x = zL.real, zL.imag; yL = 1 / zL; gg, bb = yL.real, yL.imag
    for s in (1, -1):
        X = s * np.sqrt(r * (1 - r)); xs, bp = X - x, X / r
        ok("L kieu 1", 1 / (zL + 1j * xs) + 1j * bp, 1); m1 = (round(xs, 3), round(bp, 3))
        if gg <= 1:
            B = s * np.sqrt(gg * (1 - gg)); bp2, xs2 = B - bb, B / gg
            ok("L kieu 2", 1 / (yL + 1j * bp2) + 1j * xs2, 1); print("  mang L", zL, "kieu1 x,b =", m1, " kieu2 b,x =", round(bp2, 3), round(xs2, 3))
G = gamma(100 + 50j); S = (1 + abs(G)) / (1 - abs(G)); R = Z0 * S
ok("Z1 = Z0 sqrt(S)", np.sqrt(Z0 * R), Z0 * np.sqrt(S)); print("  lambda/4 cho 100+j50: dmax", (np.degrees(np.angle(G)) / 720), "Z1", Z0 * np.sqrt(S), Z0 / np.sqrt(S))
yL = 1 / (1.2 - 1.6j)
for s in (1, -1):
    b1 = -yL.imag + 1 + s * np.sqrt(2 * yL.real - yL.real ** 2); y1 = yL + 1j * b1; y2 = (y1 + 1j) / (1 + 1j * y1)
    ok("stub doi: y2 tren g=1", y2.real, 1); print("  stub doi Pozar 5.4: b1", round(b1, 3), "b2", round(-y2.imag, 3))

print("== MAT 2: S")


def s_from_abcd(M, Z0=50.0):
    (A, B), (C, D) = M
    T = A + B / Z0 + C * Z0 + D
    return np.array([[(A + B / Z0 - C * Z0 - D) / T, 2 * (A * D - B * C) / T], [2 / T, (-A + B / Z0 - C * Z0 + D) / T]])


def s_by_circuit(M, Z0=50.0):
    """Independent: solve source-Z0 / load-Z0 circuit from ABCD and use S21 = 2 V2/Vs."""
    (A, B), (C, D) = M
    Z = (A * Z0 + B) / (C * Z0 + D); V1 = Z / (Z + Z0); V2 = V1 / (A + B / Z0)
    return gamma(Z), 2 * V2


Zx = 30 + 40j
ser = np.array([[1, Zx], [0, 1]]); shu = np.array([[1, 0], [1 / Zx, 1]])
z = Zx / 50; y = 50 / Zx
ok("noi tiep", s_by_circuit(ser), (z / (z + 2), 2 / (z + 2))); ok("song song", s_by_circuit(shu), (-y / (y + 2), 2 / (y + 2)))
ok("ABCD->S noi tiep", s_from_abcd(ser)[:, 0], s_by_circuit(ser)); ok("ABCD->S song song", s_from_abcd(shu)[:, 0], s_by_circuit(shu))
k = 1 / np.sqrt(2); R1 = 50 * (1 - k) / (1 + k); R3 = 2 * 50 * k / (1 - k * k); Rsh = 50 * (1 + k) / (1 - k); Rse = 50 * (1 - k * k) / (2 * k)
a = np.array([[1, R1], [0, 1]]); c = np.array([[1, 0], [1 / R3, 1]])
ok("suy hao T", s_by_circuit(a @ c @ a), (0, k)); print("  T 3 dB:", R1, R3)
a = np.array([[1, 0], [1 / Rsh, 1]]); c = np.array([[1, Rse], [0, 1]]); ok("suy hao Pi", s_by_circuit(a @ c @ a), (0, k)); print("  Pi 3 dB:", Rsh, Rse)
th = rad(63); L = np.array([[np.cos(th), 100j * np.sin(th)], [1j * np.sin(th) / 100, np.cos(th)]])
ok("ABCD day", gamma((L[0, 0] * 50 + L[0, 1]) / (L[1, 0] * 50 + L[1, 1])), gamma(100 * (50 + 100j * np.tan(th)) / (100 + 50j * np.tan(th))))
# FET HK231
w = 2 * np.pi * 2e9; Ri, Cgs, gm, Rds, Cds = 7, .3e-12, .04, 400, .12e-12
Z11 = Ri - 1j / (w * Cgs); Z22 = 1 / (1 / Rds + 1j * w * Cds); Vc = (1 / (Z11 + 50)) / (1j * w * Cgs); V2 = -gm * Vc * Z22 * 50 / (Z22 + 50)
ok("S21 FET", 2 * V2, 2j * 50 * Z22 * gm / (w * Cgs) / ((Z11 + 50) * (Z22 + 50)))
# Wilkinson, hybrid, resistive
W = -1j / np.sqrt(2) * np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]])
a2, a3 = .3 * P(1, 40), .2 * P(1, -75); bv = W @ np.array([0, a2, a3])
ok("Wilk: ve P1 = 1/4|a2+a3|^2", .5 * abs(bv[0]) ** 2, abs(a2 + a3) ** 2 / 4)
ok("Wilk: PR = 1/4|a2-a3|^2", .5 * (abs(a2) ** 2 + abs(a3) ** 2) - .5 * sum(abs(bv) ** 2), abs(a2 - a3) ** 2 / 4)
G2, G3 = gamma(50 + 25j), gamma(50 - 25j); ok("Wilk: Gin = -(G2+G3)/2", (W @ np.diag([0, G2, G3]) @ W)[0, 0], -(G2 + G3) / 2)
print("  review Wilkinson: ve P1 (uW)", 2e3 * abs((G2 + G3) / 2) ** 2)
H = -1 / np.sqrt(2) * np.array([[0, 1j, 1, 0], [1j, 0, 0, 1], [1, 0, 0, 1j], [0, 1, 1j, 0]])
ok("hybrid unitary", H.conj().T @ H, np.eye(4), 1e-12); g = .4 * P(1, 25); T = H @ np.diag([0, g, g, 0]) @ H
ok("hybrid + 2 tai: S11=0, S41=jG", (T[0, 0], T[3, 0]), (0, 1j * g))
ok("chia Y: Zin", 50 / 3 + (50 / 3 + 50) / 2, 50); ok("chia Delta: Zin", (50 + 50) / 2, 50)
Dm = np.diag([P(1, -90), 1, P(1, -90)]); Sr = .5 * (np.ones((3, 3)) - np.eye(3)); Sp = Dm @ Sr @ Dm
ok("dich mat phang HK241", Sp, np.array([[0, -.5j, -.5], [-.5j, 0, -.5j], [-.5, -.5j, 0]]))

print("== MAT 2: khuech dai, trinh tu bam may")
rows = {
    "S11=.450/-140.5 (HK242 5GHz)": ((.450, -140.5), (.101, 26.8), (3.998, 33.9), (.265, -88.9), .45, (.372, 124.5), .058),
    "S11=.425/-154.2 (HK221 4GHz)": ((.425, -154.2), (.112, 25.2), (3.910, 28.2), (.239, -91.6), .49, (.356, 134.1), .052),
    "S11=.411/-165.5 (HK241 3GHz)": ((.411, -165.5), (.119, 23.1), (3.736, 22.7), (.240, -97.3), .50, (.339, 143.3), .047),
    "S11=.460/-142 (Review Q3)": ((.460, -142), (.108, 27), (3.850, 31.5), (.275, -86.5), .58, (.380, 122), .055),
}
for name, (s11, s12, s21, s22, Fm, go, rn) in rows.items():
    A, B, C, D = P(*s11), P(*s12), P(*s21), P(*s22); SS = (A, B, C, D)
    E = A * D - B * C
    K = (1 - abs(A) ** 2 - abs(D) ** 2 + abs(E) ** 2) / (2 * abs(B * C))
    x = A - E * conj(D); yy = 1 + abs(A) ** 2 - abs(D) ** 2 - abs(E) ** 2
    F = (yy - np.sqrt(yy ** 2 - 4 * abs(x) ** 2)) / (2 * x)              # Gamma_MS
    zz = conj(D + B * C * F / (1 - A * F))                             # Gamma_ML
    ms, ml, _ = scm(SS)
    ok("GMS, GML bam may = cong thuc B2,C2", (F, zz), (ms, ml), 1e-9)
    ok("thu lai: A + BCz/(1-Dz) = GMS*", A + B * C * zz / (1 - D * zz), conj(F), 1e-9)
    Gm = abs(C) / abs(B) * (K - np.sqrt(K * K - 1)); ok("GTmax", Gm, GT(SS, F, zz), 1e-6)
    gopt = P(*go); f = noise_F(Fm, rn, gopt, F)
    s = f"  {name}: K={K:.3f} |D|={abs(E):.3f} GMS={pol(F,3,1)} GML={pol(zz,3,1)} GT50={20*np.log10(abs(C)):.2f} GTmax={dB(Gm):.2f} NF(GMS)={dB(f):.2f} Zopt={cf(zof(gopt),1)}"
    for nm, G in (("NetG", F), ("NetD", zz)):
        yv = 1 / ((1 + conj(G)) / (1 - conj(G))); sol = [q for q in sm.single_stub(yv) if q["bs"] > 0][0]
        s += f" | {nm} d={sol['d']:.3f} ho={sm.open_stub_len(sol['bs']):.3f}"
        # di xuoi: tam -> +jb -> quay d theo kim dong ho -> phai toi dich (doc theo y)
        yf = 1 + 1j * sol["bs"]; tt = np.tan(2 * np.pi * sol["d"]); yt = (yf + 1j * tt) / (1 + 1j * yf * tt)
        ok("di xuoi " + nm, (1 - yt) / (1 + yt), G, 1e-9)
    print(s)
A, B, C, D = P(.72, -116), P(.03, 57), P(2.6, 76), P(.73, -54); GS = P(.25, -120); GLo = conj(D + B * C * GS / (1 - A * GS))
ok("GS co dinh: GT = GA", GT((A, B, C, D), GS, GLo), GA((A, B, C, D), GS)); print("  HK231:", pol(GLo, 4), dB(GA((A, B, C, D), GS)))
SS = (P(.6, -130), P(.08, 30), P(3.2, 45), P(.45, -75)); GL = gamma(100 + 50j); Gi = gin(SS, GL)
print("  Review Q5: Gin", pol(Gi, 3, 1), "GT dB", dB(GT(SS, 0, GL)), "K", kfac(SS), "|D|", abs(delta(SS)))
ok("GP", GP(SS, GL), abs(SS[2]) ** 2 * (1 - abs(GL) ** 2) / ((1 - abs(Gi) ** 2) * abs(1 - SS[3] * GL) ** 2))
CL, RL, CS, RS = stab_circles(SS)
for a_ in (10, 130, 250):
    ok("vong on dinh tai: |Gin|=1", abs(gin(SS, CL + RL * P(1, a_))), 1, 1e-9)
N, CF, RF = noise_circle(.58, .055, P(.38, 122), 1.0); gg = CF + RF * P(1, 77); ok("vong nhieu 1 dB", dB(noise_F(.58, .055, P(.38, 122), gg)), 1.0, 1e-9)
ok("R_F", RF, np.sqrt(N * (N + 1 - .38 ** 2)) / (N + 1))
ok("GTU,max HK243", gtumax((P(1 / np.sqrt(2), -135), 0, 9.617, gamma(80 + 20j))), 9.617 ** 2 / ((1 - .5) * (1 - abs(gamma(80 + 20j)) ** 2)))
print("== GP, GA theo GT; vong on dinh va vong nhieu viet bang chu A..E; dich khong phai tam")
for _ in range(3):
    gl, gs = rng.uniform(.1, .7) * P(1, rng.uniform(0, 360)), rng.uniform(.1, .7) * P(1, rng.uniform(0, 360))
    ok("GP = GT khi GS = Gin*", GT(SS, conj(gin(SS, gl)), gl), GP(SS, gl), 1e-9)
    ok("GA = GT khi GL = Gout*", GT(SS, gs, conj(gout(SS, gs))), GA(SS, gs), 1e-9)
A, B, C, D = SS; E = A * D - B * C
for a_ in (25, 140, 290):
    g = conj(D - E * conj(A)) / (abs(D) ** 2 - abs(E) ** 2) + abs(B * C / (abs(D) ** 2 - abs(E) ** 2)) * P(1, a_)
    ok("vong tai (mat GL): |Gin|=1", abs(A + B * C * g / (1 - D * g)), 1, 1e-9)
    g = conj(A - E * conj(D)) / (abs(A) ** 2 - abs(E) ** 2) + abs(B * C / (abs(A) ** 2 - abs(E) ** 2)) * P(1, a_)
    ok("vong nguon (mat GS): |Gout|=1", abs(D + B * C * g / (1 - A * g)), 1, 1e-9)
    go, Fm, F_ = P(.38, 122), 10 ** .058, 10 ** .1
    N = (F_ - Fm) / (4 * .055) * abs(1 + go) ** 2
    g = go / (N + 1) + np.sqrt(N * (N + 1 - abs(go) ** 2)) / (N + 1) * P(1, a_)
    ok("vong nhieu: F dung", Fm + 4 * .055 * abs(g - go) ** 2 / ((1 - abs(g) ** 2) * abs(1 + go) ** 2), F_, 1e-9)
# HK231 ngo vao: nguon 25 ohm (y=2) -> day giu |G| -> giao vong g cua dich -> stub giu g
yS = (1 - P(.25, -120)) / (1 + P(.25, -120)); dd = np.linspace(0, .5, 500001); tt = np.tan(2 * np.pi * dd)
yy_ = (2 + 1j * tt) / (1 + 2j * tt); k_ = np.where(np.diff(np.sign(yy_.real - yS.real)))[0]
for i in k_:
    lo = (np.degrees(np.arctan((yS - yy_[i]).imag)) / 360) % .5
    ok("day giu |G|, stub giu g: toi dich HK231", yy_[i] + 1j * np.tan(2 * np.pi * lo), yS, 1e-4); print("   d, ho =", round(dd[i], 4), round(lo, 4))
ok("so nghiem HK231 ngo vao", len(k_), 2)
print("\nSO LOI:", bad)
