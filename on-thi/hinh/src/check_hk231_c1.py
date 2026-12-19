"""Check every number of chua-de/HK231-C1.md (two line sections with a shunt branch)."""
import sys
import numpy as np
from amp import P, pol, cf, dBm, gamma

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

Z0, ZS, VS = 50.0, 50.0, 1.0
ZL, Z1 = 75 + 50j, 25.0
b1 = 2 * np.pi * 1.2
b2 = 2 * np.pi * 0.5


def zin(ZL, bl):
    t = np.tan(bl)
    return Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t)


print("beta L1 =", np.degrees(b1), "-> mod 360", np.degrees(b1) % 360, " tan =", np.tan(b1))
Za = zin(ZL, b2)
print("Z nhin vao L2 =", cf(Za))
Yj = 1 / Z1 + 1 / Za
Zj = 1 / Yj
print("1/ZL =", cf(1 / ZL, 6), " Yj =", cf(Yj, 6), " Zj =", cf(Zj), pol(Zj))
Zi = zin(Zj, b1)
t = np.tan(b1)
print("tu so:", cf(Zj + 1j * Z0 * t), " mau so:", cf(Z0 + 1j * Zj * t))
print("Zin =", cf(Zi), pol(Zi))
Ii = VS / (ZS + Zi)
Vi = Ii * Zi
print("(a) Iin mA =", pol(Ii * 1e3, 3), " Vin =", pol(Vi))

Gj = gamma(Zj)
den = np.exp(1j * b1) + Gj * np.exp(-1j * b1)
Vp1 = Vi / den
Vj = Vp1 * (1 + Gj)
Ij = Vp1 * (1 - Gj) / Z0
print("(b) Gj =", pol(Gj), cf(Gj), " mau =", cf(den), pol(den), " V1+ =", pol(Vp1), " 1+Gj =", pol(1 + Gj), cf(1 + Gj), " 1-Gj =", pol(1 - Gj))
print("    loi tat VS/2 e^-jbL1 =", pol(VS / 2 * np.exp(-1j * b1)))
I1 = Vj / Z1
I2 = Vj / Za
print("    Vj =", pol(Vj), " Ij mA =", pol(Ij * 1e3, 3), " I qua Z1 =", pol(I1 * 1e3, 3), " I vao L2 =", pol(I2 * 1e3, 3))
print("    KCL:", abs(I1 + I2 - Ij), " tong mA", cf(I1 * 1e3), cf(I2 * 1e3), cf(Ij * 1e3))

GL = gamma(ZL)
Vp2 = Vj / (np.exp(1j * b2) + GL * np.exp(-1j * b2))
VL = Vp2 * (1 + GL)
print("(c) GL =", cf(GL), pol(GL), " |GL|^2 =", abs(GL) ** 2, " 1+GL =", pol(1 + GL), " V2+ (tai tai) =", pol(Vp2), " VL =", pol(VL))
Pi = abs(Vp2) ** 2 / (2 * Z0)
Pr = Pi * abs(GL) ** 2
PL = Pi - Pr
IL = VL / ZL
for n, p in (("toi", Pi), ("px", Pr), ("tai", PL), ("tai theo 1/2|I|^2R", 0.5 * abs(IL) ** 2 * ZL.real)):
    print(f"    P {n} = {p*1e3:.4f} mW = {dBm(p):.2f} dBm")
P1 = abs(Vj) ** 2 / (2 * Z1)
Pin = 0.5 * np.real(Vi * np.conj(Ii))
print("    P Z1 =", P1 * 1e3, " Pin =", Pin * 1e3, " P1+PL =", (P1 + PL) * 1e3)
print("    Pavs =", VS ** 2 / (8 * ZS) * 1e3, " *(1-|Gj|^2) =", VS ** 2 / (8 * ZS) * (1 - abs(Gj) ** 2) * 1e3)
print("    neu VS hieu dung: +3.01 dB ->", dBm(2 * Pi), dBm(2 * Pr), dBm(2 * PL))
# sai thuong gap: dung Gamma_L cho L1
Zbad = zin(ZL, b1)
print("    loi: bo quen Z1 -> Zin =", cf(Zbad))
