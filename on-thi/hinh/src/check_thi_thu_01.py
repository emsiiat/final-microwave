"""Kiem moi so cua de thi thu 01 (on-thi/thi-thu/De-thi-thu-01.tex, De-thi-thu-01-dap-an.md).

Moi cau tinh hai lan: (1) bang cong thuc nhu trong dap an, (2) giai thang ca mach bang phuong phap nut (snet.solve).
Cuoi moi cau phai in KHOP.
"""
import numpy as np
from amp import P, pol, cf, delta, kfac, gin, GT, noise_F, dB, lnet, lc
from snet import solve, smatrix, shift, mat
import smith as sm

ok = np.testing.assert_allclose

print("=== Cau 1 ===")
Vs, Rs, Z1, Z2, R = 10.0, 50.0, 50.0, 75.0, 150.0
GB = (R - Z2) / (R + Z2); S2 = (1 + GB) / (1 - GB)
ZA = R * R / (R + R); Zin = Z1**2 / ZA
print(f"(a) GB = {GB:.4f}  VSWR = {S2:.3f}  ZA = {ZA:.2f}  Zin = {Zin:.3f}")
Vin = Vs * Zin / (Rs + Zin); Iin = Vs / (Rs + Zin); VA = -1j * Z1 * Iin; VB = -VA
PA, PB, Pin, Pav = abs(VA)**2 / (2 * R), abs(VB)**2 / (2 * R), .5 * Vin * Iin, Vs**2 / (8 * Rs)
print(f"(b) Vin = {Vin:.4f}  Iin = {Iin:.4f}  VA = {pol(VA)}  VB = {pol(VB)}  PA = {PA*1e3:.2f}  PB = {PB*1e3:.2f}  Pin = {Pin*1e3:.2f}  Pavs = {Pav*1e3:.2f} mW")
GA = (ZA - Z1) / (ZA + Z1); Vp = Vin / (1j + GA * -1j)                       # cach dai cua file 01: V+ tai tai
print(f"    cach V+: Gamma_A = {GA:.4f}  V+ = {pol(Vp)}  VA = V+(1+GA) = {pol(Vp * (1 + GA))}"); ok(Vp * (1 + GA), VA)


def mach1(k):
    """Ca mach o tan so k*f0."""
    r = solve([("TL", 1, 2, Z1, k * np.pi / 2), ("Z", 2, 0, R), ("TL", 2, 3, Z2, k * np.pi * (1 - 1e-9)), ("Z", 3, 0, R)], [1], 50.0, [Vs], [Rs])
    return r["Vn"][1], r["Vn"][2], r["Vn"][3], r["P"][0]


v = mach1(1); ok(v[:3], (Vin, VA, VB), atol=1e-6); ok(v[3], Pin, atol=1e-6)
v2 = mach1(2); print("(c) o 2f0: Vin, VA, VB =", [pol(x) for x in v2[:3]]); ok(v2[:3], (6, -6, -6), atol=1e-5)
x = np.linspace(0, .5, 2001); vv = abs(VB / (1 + GB)) * abs(np.exp(2j * np.pi * x) + GB * np.exp(-2j * np.pi * x))
print(f"    |V| tren cap 2: max {vv.max():.3f}  min {vv.min():.3f}"); ok(vv.max() / vv.min(), S2, rtol=1e-5)
print("Cau 1: KHOP")

print("\n=== Cau 2 ===")
W = -1j / np.sqrt(2) * np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]]); Zt = 50 * np.sqrt(2)
that = [("TL", 1, 2, Zt, np.pi / 2), ("TL", 1, 3, Zt, np.pi / 2), ("Z", 2, 3, 100.0)]
ok(smatrix(that, [1, 2, 3]), W, atol=1e-9)
print("(a) tong |S|^2 tung cot:", np.round(np.sum(abs(W)**2, 0), 4), " doi xung:", np.allclose(W, W.T))
for ten, V3 in (("cung pha", 4), ("nguoc pha", -4)):
    V1 = -1j / np.sqrt(2) * (4 / 2 + V3 / 2); PL = abs(V1)**2 / 100
    r = solve(that, [1, 2, 3], 50.0, [0, 4, V3]); PR = abs(r["Vn"][2] - r["Vn"][3])**2 / 200
    ok(r["V"][0], V1, atol=1e-9); ok(PL + PR, 2 * 4**2 / 400)
    print(f"(b) {ten}: V1 = {pol(V1)}  PL = {PL*1e3:.2f} mW  tren dien tro 100 ohm = {PR*1e3:.2f} mW")
print(f"    moi nguon Pavs = {4**2 / 400 * 1e3:.1f} mW")
Sp = shift(W, [0, 0, np.pi / 2]); print("(c) S' =\n" + mat(Sp))
that4 = that + [("TL", 4, 3, 50.0, np.pi / 2)]; ok(smatrix(that4, [1, 2, 4]), Sp, atol=1e-9)
ok(Sp, -1j / np.sqrt(2) * np.array([[0, 1, -1j], [1, 0, 0], [-1j, 0, 0]]), atol=1e-12)
V1 = Sp[0, 1] * 2 + Sp[0, 2] * 2; r = solve(that4, [1, 2, 4], 50.0, [0, 4, 4]); ok(r["V"][0], V1, atol=1e-9)
PR = abs(r["Vn"][2] - r["Vn"][3])**2 / 200
print(f"    V1 = {pol(V1)}  PL = {abs(V1)**2 / 100 * 1e3:.2f} mW  tren dien tro 100 ohm = {PR*1e3:.2f} mW")
print("Cau 2: KHOP")

print("\n=== Cau 3 ===")
F0 = 2.4e9; w = 2 * np.pi * F0
BANG = {2.0: (P(.641, -116.2), P(.048, 44.1), P(4.025, 61.4), P(.588, -22.3)),              # S11, S12, S21, S22
        2.4: (P(.602, -130.5), P(.052, 40.5), P(3.550, 52.0), P(.561, -26.0)),
        2.8: (P(.573, -143.1), P(.055, 37.3), P(3.162, 43.6), P(.540, -29.4))}
print("    K tung hang:", {f: round(kfac(S), 3) for f, S in BANG.items()})
S = BANG[2.4]; s11, s12, s21, s22 = S; Fm, gopt, rn = .72, P(.420, 96.0), .130
D = delta(S); tu, mau = 1 - abs(s11)**2 - abs(s22)**2 + abs(D)**2, 2 * abs(s12 * s21); K = tu / mau
print("(b) S11S22 =", pol(s11 * s22), " S12S21 =", pol(s12 * s21), " Delta =", cf(D), pol(D), f" K = {tu:.4f}/{mau:.4f} = {K:.4f}")
B1, C1 = 1 + abs(s11)**2 - abs(s22)**2 - abs(D)**2, s11 - D * np.conj(s22)
B2, C2 = 1 + abs(s22)**2 - abs(s11)**2 - abs(D)**2, s22 - D * np.conj(s11)
r1, r2 = np.sqrt(B1**2 - 4 * abs(C1)**2), np.sqrt(B2**2 - 4 * abs(C2)**2); ok(r1, r2)
MS, ML = (B1 - r1) / (2 * C1), (B2 - r2) / (2 * C2); ok(gin(S, ML), np.conj(MS))
print(f"    B1 = {B1:.4f}  C1 = {pol(C1)}  can = {r1:.4f}  GMS = {pol(MS)}\n    B2 = {B2:.4f}  C2 = {pol(C2)}  can = {r2:.4f}  GML = {pol(ML)}")

zg, zd = (1 + np.conj(MS)) / (1 - np.conj(MS)), (1 + np.conj(ML)) / (1 - np.conj(ML))
W_ = lambda v: f"{cf(v, 3)} (WTG {sm.wtg(sm.loc(v)):.4f})"
print("(c) Net_G: z =", W_(zg), "  y =", W_(1 / zg))
NG = []
for q in sm.single_stub(1 / zg):
    l = sm.open_stub_len(q["bs"]); NG.append((q["d"], l)); print(f"      yd = {W_(q['yd'])}  d = {q['d']:.4f}  bs = {q['bs']:+.4f}  l ho = {l:.4f}")
print("    Net_D: z =", W_(zd), "  y =", W_(1 / zd))
ND = []
for q in lnet(zd):
    assert q["kind"] == "Rev"                                               # r > 1: chi co kieu song song sat cuc D
    s_, n_ = lc(b=q["b2"], f=F0), lc(x=q["x1"], f=F0); ND.append((q["b2"], q["x1"]))
    print(f"      y = {W_(q['mid'])}  z = {W_(1 / q['mid'])}  b = {q['b2']:+.4f}  x = {q['x1']:+.4f}  -> song song {s_[0]} = {s_[1]:.4g}, noi tiep {n_[0]} = {n_[1]:.4g}")

GTm = GT(S, MS, ML); G0 = abs(s21)**2
print(f"(d) GTmax = {GTm:.3f} = {dB(GTm):.3f} dB   |S21|^2 = {G0:.3f} = {dB(G0):.3f} dB   hon {dB(GTm / G0):.3f} dB   |S21/S12|(K-can) = {abs(s21/s12)*(K-np.sqrt(K*K-1)):.3f}")
print(f"    1/(1-|GS|^2) = {1/(1-abs(MS)**2):.4f}   (1-|GL|^2)/|1-S22GL|^2 = {(1-abs(ML)**2)/abs(1-s22*ML)**2:.4f}")
Fl = 10**(Fm / 10); n1, m1, m2 = abs(MS - gopt)**2, 1 - abs(MS)**2, abs(1 + gopt)**2; Fq = Fl + 4 * rn * n1 / (m1 * m2)
print(f"    Fmin = {Fl:.4f}  |GS-Gopt|^2 = {n1:.4f}  1-|GS|^2 = {m1:.4f}  |1+Gopt|^2 = {m2:.4f}  F = {Fq:.4f}  NF = {dB(Fq):.4f} dB  hon {dB(Fq)-Fm:.4f}"); ok(Fq, noise_F(Fm, rn, gopt, MS))

# giai ca tang khuech dai: nguon 50 - stub ho - day d - transistor (ma tran Y) - song song - noi tiep - tai 50
I2 = np.eye(2); Sm = np.array([[s11, s12], [s21, s22]]); Y = np.linalg.solve(I2 + Sm, I2 - Sm) / 50
zc = lambda x: 1j * x * 50
for d, l in NG:
    for b2, x1 in ND:
        r = solve([("TL", 1, 5, 50.0, 2 * np.pi * l), ("TL", 1, 2, 50.0, 2 * np.pi * d), ("Z", 2, 0, 1 / Y[0, 0]), ("Z", 3, 0, 1 / Y[1, 1]),
                   ("G", 2, 0, 3, 0, Y[0, 1]), ("G", 3, 0, 2, 0, Y[1, 0]), ("Z", 3, 0, 50 / (1j * b2)), ("Z", 3, 4, zc(x1))], [1, 4], 50.0, [1.0, 0])
        ok(abs(r["V"][1])**2 / 100 / (1 / 400), GTm, rtol=1e-6)
        ok(abs(r["b"][0]), 0, atol=1e-6); ok(r["P"][0], 1 / 400, rtol=1e-6)      # ngo vao khong doi song, nhan du Pavs
print("    ca 4 to hop nghiem deu cho GT = GTmax, ngo vao khong phan xa")
print("Cau 3: KHOP")
