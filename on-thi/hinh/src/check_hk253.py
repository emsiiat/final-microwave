"""Check every number of chua-de/HK253.md. Question 1: two lambda/4 lines, R1 between the loads."""
import sys
import numpy as np

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def pol(z):
    return f"{abs(z):.4f} ∠ {np.degrees(np.angle(z)):.2f}°"


print("=== CAU 1 ===")
Z0, RL, R1, V1 = 50 * np.sqrt(2), 50.0, 100.0, 2.0

# --- cach trong bai: bo R1, xet tung nhanh ---
Zin = Z0**2 / RL
GL = (RL - Z0) / (RL + Z0)
Gin = (Zin - Z0) / (Zin + Z0)
print("Zin1 =", Zin, " GL =", GL, " Gin (chuan Z0 day) =", Gin, " Gin (chuan 50) =", (Zin - 50) / (Zin + 50))
I1 = V1 / Zin
VL = -1j * Z0 * I1
print("I vao moi day =", I1, "A;  VL =", pol(VL))
Vp = V1 / (1j + GL * (-1j))
print("V+ tai tai =", pol(Vp), " VL = V+(1+GL) =", pol(Vp * (1 + GL)))
Pin = 0.5 * V1 * (2 * I1)
PL = abs(VL)**2 / (2 * RL)
print("Zin tai Port1 =", Zin / 2, " I tong =", 2 * I1, " Pin =", Pin * 1e3, "mW  PL =", PL * 1e3, "mW")

IL = Vp * (1 - GL) / Z0
print("mau so V+ =", pol(1j + GL * (-1j)), " 1+GL =", 1 + GL, " 1-GL =", 1 - GL, " IL =", pol(IL * 1e3), "mA")
print("PL = 1/2 Re(VL IL*) =", 0.5 * np.real(VL * np.conj(IL)) * 1e3, "mW;  P vao moi day =", 0.5 * V1 * I1 * 1e3, "mW")
assert np.isclose(0.5 * np.real(VL * np.conj(IL)), PL) and np.isclose(GL * np.exp(-1j * np.pi), Gin)

# --- kiem doc lap: giai mach day du co R1 bang ma tran Y cua day lambda/4 ---
# day lambda/4: I1 = j V2/Z0, I2 = j V1/Z0 (dong di vao day o hai dau)
y = 1j / Z0
A = np.array([[1 / RL + 1 / R1, -1 / R1], [-1 / R1, 1 / RL + 1 / R1]], complex)
V2, V3 = np.linalg.solve(A, [-y * V1, -y * V1])
IR = (V2 - V3) / R1
Ia, Ib = y * V2, y * V3
Pin2 = 0.5 * np.real(V1 * np.conj(Ia + Ib))
print("Giai du mach: VL1 =", pol(V2), " VL2 =", pol(V3), " I(R1) =", abs(IR), " Pin =", Pin2 * 1e3, "mW")
assert np.isclose(V2, VL) and np.isclose(V3, VL) and abs(IR) < 1e-12
assert np.isclose(V1 / Ia, Zin) and np.isclose(Pin2, 2 * PL) and np.isclose(Pin2, Pin)
print("CAU 1: KHOP")

print("\n=== CAU 2 ===")
from snet import smatrix, shift, col_power, mat
R0 = 50.0
R = R0 / 3
Zin = R + (R + R0) / 2
Vm = ((R + R0) / 2) / Zin          # chia V1 = 1 V
V2 = Vm * R0 / (R + R0)
print("R =", R, " Zin1 =", Zin, " Vm/V1 =", Vm, " S21 = V2/V1 =", V2)
Sde = 0.5 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
Y = [("Z", 1, 4, R), ("Z", 4, 2, R), ("Z", 4, 3, R)]
S = smatrix(Y, [1, 2, 3])
print("S giai mach:\n" + mat(S), "\ntong cot:", col_power(S))
assert np.allclose(S, Sde)
# (c) cap lambda/4 o P1, P2
q = np.pi / 2
Sp = shift(Sde, [q, q, 0])
Sbai = 0.5 * np.array([[0, -1, -1j], [-1, 0, -1j], [-1j, -1j, 0]])
Sm = smatrix(Y + [("TL", 5, 1, R0, q), ("TL", 6, 2, R0, q)], [5, 6, 3])
print("S' = A S A:\n" + mat(Sp))
assert np.allclose(Sp, Sbai) and np.allclose(Sm, Sbai)
print("CAU 2: KHOP (giai ca mach co cap)")

print("\n=== CAU 3 (hang 3 GHz) ===")
from amp import P, pol as polA, cf, delta, kfac, scm, gin, gout, GT, gtmax, gain_parts, dB, zof, noise_F, lnet, lc, lc_str, gamma_seen_lnet, gamma_seen_stub
from smith import wtg, single_stub, open_stub_len
Sq = (P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9))     # s11, s12, s21, s22
f0 = 3e9
D = delta(Sq)
GMS, GML, q3 = scm(Sq)
print("S11S22 =", cf(Sq[0] * Sq[3]), " S12S21 =", cf(Sq[1] * Sq[2]), polA(Sq[1] * Sq[2]), " Delta =", cf(D), polA(D))
print("K =", kfac(Sq))
print("B1 =", q3["B1"], " C1 =", cf(q3["C1"]), polA(q3["C1"]), " can1 =", np.sqrt(q3["disc1"]))
print("B2 =", q3["B2"], " C2 =", cf(q3["C2"]), polA(q3["C2"]), " can2 =", np.sqrt(q3["disc2"]))
print("GMS =", polA(GMS), "ZS =", cf(zof(GMS)), " GML =", polA(GML), "ZL =", cf(zof(GML)))
assert np.isclose(gin(Sq, GML), np.conj(GMS)) and np.isclose(gout(Sq, GMS), np.conj(GML))
print("GTmax =", dB(GT(Sq, GMS, GML)), dB(gtmax(Sq)))

loc = lambda v: (v - 1) / (v + 1)
print("w =", 2 * np.pi * f0)
zg = (1 + np.conj(GMS)) / (1 - np.conj(GMS))
print("Net_G: zv =", cf(zg), "WTG", wtg(loc(zg)), " yv =", cf(1 / zg))
for sol in lnet(zg):
    ser, sh = lc(x=sol["x1"], f=f0), lc(b=sol["b2"], f=f0)
    print("  ", sol["kind"], " mid z =", cf(sol["mid"]), "|G|", abs(loc(sol["mid"])), "WTG", wtg(loc(sol["mid"])), " y =", cf(1 / sol["mid"]),
          "WTG", wtg(loc(1 / sol["mid"])), " x1 =", sol["x1"], sol["x1"] * 50, "ohm", lc_str(ser), " b2 =", sol["b2"], sol["b2"] / 50, "S", lc_str(sh))
    assert np.isclose(gamma_seen_lnet(sol), GMS)
    # kiem bang linh kien that, di tu nguon 50 ohm
    w = 2 * np.pi * f0
    Ysh = 1j * w * sh[1] if sh[0] == "C" else 1 / (1j * w * sh[1])
    Zse = 1j * w * ser[1] if ser[0] == "L" else 1 / (1j * w * ser[1])
    ZG = 1 / (1 / 50 + Ysh) + Zse
    assert np.isclose((ZG - 50) / (ZG + 50), GMS)

zd = (1 + np.conj(GML)) / (1 - np.conj(GML))
yd = 1 / zd
print("Net_D: zv =", cf(zd), "WTG", wtg(loc(zd)), " yv =", cf(yd), "WTG", wtg(loc(yd)))
for sol in single_stub(yd):
    print("   d =", sol["d"], " y =", cf(sol["yd"]), "WTG", wtg(loc(sol["yd"])), " bs =", sol["bs"], " l ho =", open_stub_len(sol["bs"]))
    assert np.isclose(gamma_seen_stub(sol["bs"], sol["d"]), GML)

Gopt = P(0.372, 124.5)
F = noise_F(0.450, 0.058, Gopt, GMS)
print("Fmin =", 10 ** 0.045, " |GS-Gopt|^2 =", abs(GMS - Gopt) ** 2, " 1-|GS|^2 =", 1 - abs(GMS) ** 2, " |1+Gopt|^2 =", abs(1 + Gopt) ** 2)
print("phan them =", F - 10 ** 0.045, " F =", F, " NF =", dB(F), "dB;  hon Fmin", dB(F) - 0.45, "dB")
# lam tron nhu trong bai
Fr = noise_F(0.450, 0.058, Gopt, P(0.709, 153.0))
print("NF voi GMS lam tron 0.709/153.0 =", dB(Fr))
print("CAU 3: KHOP")
