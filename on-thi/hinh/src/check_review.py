"""Check every number of chua-de/Review-HK261.md (Review_Final_Thay_Hieu_261_de.pdf)."""
import sys
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def pol(z, n=4):
    return f"{abs(z):.{n}f}∠{np.degrees(np.angle(z)):.2f}°"


def cf(z, n=4):
    z = complex(z)
    return f"{z.real:.{n}f} {'+' if z.imag >= 0 else '-'} j{abs(z.imag):.{n}f}"


print("=== Ex1.4 ===")
Vg, Zg, Z0, ZL, bl = 300.0, 50.0, 50.0, 75.0, 2 * np.pi * 0.15
t = np.tan(bl)
GL = (ZL - Z0) / (ZL + Z0)
num, den = ZL + 1j * Z0 * t, Z0 + 1j * ZL * t
Zin = Z0 * num / den
Ii = Vg / (Zg + Zin)
Vi = Ii * Zin
Pin = 0.5 * np.real(Vi * np.conj(Ii))
print("beta l =", np.degrees(bl), " tan =", t, " GL =", GL)
print("tu:", cf(num), " mau:", cf(den), " Zin =", cf(Zin), pol(Zin))
print("Zg+Zin =", cf(Zg + Zin), pol(Zg + Zin), " Ii =", pol(Ii), " Vi =", pol(Vi), " Pin =", Pin, 0.5 * abs(Ii)**2 * Zin.real)
m = np.exp(1j * bl) + GL * np.exp(-1j * bl)
Vp = Vi / m
VL, IL = Vp * (1 + GL), Vp * (1 - GL) / Z0
PL = 0.5 * np.real(VL * np.conj(IL))
print("mau V+ =", cf(m), pol(m), " V+ =", pol(Vp), " VL =", pol(VL), " IL =", pol(IL), " PL =", PL)
Pg = 0.5 * np.real(Vg * np.conj(Ii))
PZg = 0.5 * abs(Ii)**2 * Zg
print("Pg =", Pg, " cos =", np.cos(np.angle(Ii)), " PZg =", PZg, " tong =", PZg + Pin)
# kiem doc lap: ma tran ABCD cua doan day
A, B, C, D = np.cos(bl), 1j * Z0 * np.sin(bl), 1j * np.sin(bl) / Z0, np.cos(bl)
IL2 = Vg / (A * ZL + B + Zg * (C * ZL + D))
assert np.isclose(IL2, IL) and np.isclose(IL2 * ZL, VL)
assert np.isclose(Pin, PL) and np.isclose(Pg, PZg + Pin) and np.isclose(Vp, Vg / 2 * np.exp(-1j * bl))
print("Ex1.4: KHOP")

print("\n=== Ex3.1 ===")
from snet import smatrix, mat
Z0 = 50.0
k = 1 / np.sqrt(2)
R = Z0 * (1 - k) / (1 + k)
R3 = (Z0**2 - R**2) / (2 * R)
print("R1 = R2 =", R, " R3 =", R3, " 1/R3 =", 1 / (Z0 - R) - 1 / (Z0 + R))
S = smatrix([("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R)], [1, 2])
print(mat(S))
assert np.allclose(S, [[0, k], [k, 0]])
assert np.isclose(R3 * (R + Z0) / (R3 + R + Z0), Z0 - R)
k3 = 10**(-3 / 20)
Rb = Z0 * (1 - k3) / (1 + k3)
print("dung -3,00 dB: k =", k3, " R =", Rb, " R3 =", (Z0**2 - Rb**2) / (2 * Rb))
print("Ex3.1: KHOP")

print("\n=== Question 2 ===")
Vs, Rs, RA, Zc, RB = 12.0, 50.0, 100.0, 50.0, 150.0
GL = (RB - Zc) / (RB + Zc)
Zin = Zc**2 / RB
ZA = RA * Zin / (RA + Zin)
VA = Vs * ZA / (Rs + ZA)
Vp = VA / (1j + GL * (-1j))
VB = Vp * (1 + GL)
Ii = VA / Zin
print("GL =", GL, " Zin =", Zin, " ZA =", ZA, " VA =", VA, " V+ =", pol(Vp), " VB =", pol(VB), " Ii =", Ii, " -jZcIi =", pol(-1j * Zc * Ii))
P100, P150 = VA**2 / (2 * RA), abs(VB)**2 / (2 * RB)
print("P100 =", P100 * 1e3, "mW  P150 =", P150 * 1e3, "mW  P vao day =", 0.5 * VA * Ii * 1e3, "mW")
Vth, Rth = Vs * RA / (Rs + RA), Rs * RA / (Rs + RA)
print("Thevenin tai A:", Vth, "V", Rth, "ohm")


def giai(Y_B):
    """Giai nut A, B day du; day lambda/4: I_A = j VB/Zc, I_B(vao day) = j VA/Zc."""
    M = np.array([[1 / Rs + 1 / RA, 1j / Zc], [1j / Zc, Y_B]], complex)
    return np.linalg.solve(M, [Vs / Rs, 0])


a, b = giai(1 / RB)
assert np.isclose(a, VA) and np.isclose(b, VB)
assert np.isclose(0.5 * np.real((Vs - VA) / Rs * VA), P100 + P150)
# (e) them C = 2 pF: thu nhieu tan so, |VB| va P150 luon giam, pha luon tre them
for f in (0.1e9, 0.5e9, 1e9, 3e9, 10e9):
    w = 2 * np.pi * f
    X = Zc**2 * w * 2e-12
    b = giai(1 / RB + 1j * w * 2e-12)[1]
    assert np.isclose(b, -1j * Zc * Vth / (Rth + Zin + 1j * X)) and abs(b) < abs(VB) and np.angle(b) < np.angle(VB)
    print(f"  f = {f/1e9:4.1f} GHz: X = {X:.2f}, VB = {pol(b)}, P150 = {abs(b)**2/(2*RB)*1e3:.1f} mW")
print("Question 2: KHOP")

print("\n=== Question 5 ===")
from amp import P, delta, kfac, mu, gin, GT, GTU, gain_parts, dB
S5 = (P(0.60, -130), P(0.08, 30), P(3.20, 45), P(0.45, -75))      # s11, s12, s21, s22
s11, s12, s21, s22 = S5
D = delta(S5)
print("S11S22 =", cf(s11 * s22), pol(s11 * s22), " S12S21 =", cf(s12 * s21), pol(s12 * s21), " Delta =", cf(D), pol(D))
print("|D|^2 =", abs(D)**2, " tu K =", 1 - abs(s11)**2 - abs(s22)**2 + abs(D)**2, " mau =", 2 * abs(s12 * s21), " K =", kfac(S5), " mu =", mu(S5))
ZL5 = 100 + 50j
GL5 = (ZL5 - 50) / (ZL5 + 50)
Gi = gin(S5, GL5)
m22 = 1 - s22 * GL5
print("GL =", cf(GL5), pol(GL5), " S22GL =", cf(s22 * GL5), pol(s22 * GL5), " 1-S22GL =", cf(m22), pol(m22))
print("tu =", cf(s12 * s21 * GL5), pol(s12 * s21 * GL5), " so hang 2 =", cf(s12 * s21 * GL5 / m22), pol(s12 * s21 * GL5 / m22), " S11 =", cf(s11), " Gin =", cf(Gi), pol(Gi))
gt, gtu = GT(S5, 0, GL5), GTU(S5, 0, GL5)
print("1-|GL|^2 =", 1 - abs(GL5)**2, " |1-S22GL|^2 =", abs(m22)**2, " |S21|^2 =", abs(s21)**2, " GT =", gt, dB(gt), "dB  GTU =", gtu, dB(gtu))
# kiem doc lap: song a, b voi nguon 50 ohm (a1 = 1), tai GL
b2 = s21 / (1 - s22 * GL5)
assert np.isclose(abs(b2)**2 * (1 - abs(GL5)**2), gt) and np.isclose(s11 + s12 * GL5 * b2, Gi) and np.isclose(gt, gtu)
print("Question 5: KHOP")

print("\n=== Cau 1 (S Matrix) ===")
from snet import terminate, shift
Sw = -1j / np.sqrt(2) * np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]])
G2, G3 = (25j) / (100 + 25j), (-25j) / (100 - 25j)
print("G2 =", cf(G2), pol(G2), " G3 =", cf(G3), pol(G3))
Gi1 = Sw[0, 1] * G2 * Sw[1, 0] + Sw[0, 2] * G3 * Sw[2, 0]
print("Gin1 = -(G2+G3)/2 =", cf(Gi1), pol(Gi1), " |Gin1|^2 =", abs(Gi1)**2, " Ppx =", 2 * abs(Gi1)**2, "mW")
a1 = np.sqrt(2 * 2e-3)                       # 1/2|a1|^2 = 2 mW
a, b = terminate(Sw, [a1, 0, 0], [None, G2, G3])
print("a1 =", a1, " b2 =", pol(b[1], 5), " a2 =", pol(a[1], 5), " a3 =", pol(a[2], 5), " b1 =", pol(b[0], 6), " P =", 0.5 * abs(b[0])**2 * 1e3, "mW")
assert np.isclose(b[0] / a1, Gi1) and np.isclose(0.5 * abs(b[0])**2 * 1e3, 2 * abs(Gi1)**2)
Sp = shift(Sw, [np.pi, 0, 0])
print(mat(Sp))
assert np.allclose(Sp, -Sw)
# kiem ca mach Wilkinson that (2 day lambda/4, R = 100) co them day lambda/2
els = [("TL", 1, 2, 50 * np.sqrt(2), np.pi / 2), ("TL", 1, 3, 50 * np.sqrt(2), np.pi / 2), ("Z", 2, 3, 100.0)]
assert np.allclose(smatrix(els, [1, 2, 3]), Sw)
assert np.allclose(smatrix(els + [("TL", 4, 1, 50.0, np.pi)], [4, 2, 3]), Sp)
print("Cau 1: KHOP")

print("\n=== Question 3 ===")
from amp import P, lnet, gin, GT, noise_F, dB
import smith as sm
F0 = 3e9
Sq = (P(.460, -142), P(.108, 27), P(3.850, 31.5), P(.275, -86.5))      # s11, s12, s21, s22
s11, s12, s21, s22 = Sq
Fm, gopt, rn = .58, P(.380, 122), .055
De = s11 * s22 - s12 * s21
Kn, Kd = 1 - abs(s11)**2 - abs(s22)**2 + abs(De)**2, 2 * abs(s12 * s21)
print("S11S22 =", cf(s11 * s22), pol(s11 * s22), " S12S21 =", cf(s12 * s21), pol(s12 * s21))
print("Delta =", cf(De), pol(De), " K =", Kn, "/", Kd, "=", Kn / Kd)
B1, C1 = 1 + abs(s11)**2 - abs(s22)**2 - abs(De)**2, s11 - De * np.conj(s22)
B2, C2 = 1 + abs(s22)**2 - abs(s11)**2 - abs(De)**2, s22 - De * np.conj(s11)
r1, r2 = np.sqrt(B1**2 - 4 * abs(C1)**2), np.sqrt(B2**2 - 4 * abs(C2)**2)
MS, ML = (B1 - r1) / (2 * C1), (B2 - r2) / (2 * C2)
print("B1 =", B1, " C1 =", pol(C1), " can =", r1, " GMS =", pol(MS))
print("B2 =", B2, " C2 =", pol(C2), " can =", r2, " GML =", pol(ML))
U = abs(s11 * s12 * s21 * s22) / ((1 - abs(s11)**2) * (1 - abs(s22)**2))
print("U =", U, " ->", dB((1 + U)**-2), dB((1 - U)**-2), "dB")
assert np.isclose(gin(Sq, ML), np.conj(MS)); print("Gin(GML) =", pol(gin(Sq, ML)))
gm = GT(Sq, MS, ML); print("GTmax =", gm, dB(gm), "dB;  cong thuc K:", dB(abs(s21 / s12) * (Kn / Kd - np.sqrt((Kn / Kd)**2 - 1))))
print("GTmax thua so: 1/(1-|GS|^2) =", 1 / (1 - abs(MS)**2), " |S21|^2 =", abs(s21)**2, " GL =", (1 - abs(ML)**2) / abs(1 - s22 * ML)**2)
w = 2 * np.pi * F0
zg = (1 + np.conj(MS)) / (1 - np.conj(MS)); print("Net_G: zv =", cf(zg), " yv =", cf(1 / zg))
for q in lnet(zg):
    xs, bp = q["x1"], q["b2"]; print("   ", {k: (cf(v) if isinstance(v, complex) else v) for k, v in q.items()}, " mid z =", cf(q["mid"]), " y =", cf(1 / q["mid"]))
    print("      noi tiep:", (f"L = {xs * 50 / w * 1e9:.3f} nH" if xs > 0 else f"C = {1 / (w * abs(xs) * 50) * 1e12:.3f} pF"), " song song:", (f"C = {bp / 50 / w * 1e12:.3f} pF" if bp > 0 else f"L = {50 / (w * abs(bp)) * 1e9:.3f} nH"))
    zS = 1 / (1 + 1j * bp) + 1j * xs; assert np.isclose((zS - 1) / (zS + 1), MS)                # di xuoi tu 50 ohm
zd = (1 + np.conj(ML)) / (1 - np.conj(ML)); print("Net_D: zv =", cf(zd), " WTG", sm.wtg(sm.loc(zd)), " yv =", cf(1 / zd), " WTG", sm.wtg(sm.loc(1 / zd)))
for q in sm.single_stub(1 / zd):
    l = sm.open_stub_len(q["bs"]); print("    d =", q["d"], " yd =", cf(q["yd"]), " WTG", sm.wtg(sm.loc(q["yd"])), " bs =", q["bs"], " l ho =", l)
    y0 = 1 + 1j * np.tan(2 * np.pi * l); tt = np.tan(2 * np.pi * q["d"]); yy = (y0 + 1j * tt) / (1 + 1j * y0 * tt)
    assert np.isclose((1 - yy) / (1 + yy), ML)                                                    # di xuoi tu 50 ohm
fm = 10**(Fm / 10); tu1, m1, m2 = abs(MS - gopt)**2, 1 - abs(MS)**2, abs(1 + gopt)**2
Fq = fm + 4 * rn * tu1 / (m1 * m2)
print("Fmin =", fm, " |GS-Gopt|^2 =", tu1, " 1-|GS|^2 =", m1, " |1+Gopt|^2 =", m2, " F =", Fq, " NF =", dB(Fq), " chenh", dB(Fq) - Fm)
assert np.isclose(Fq, noise_F(Fm, rn, gopt, MS))
print("Question 3: KHOP")
