"""Checks for 03c (network analysis with S, reference-plane shift) and
chua-de HK241-C2, HK242-C2, HK243-C2, Review 'S Matrix - Cau 1'."""
import numpy as np
from snet import *

d = np.deg2rad
Z0 = 50.0
WILK = lambda Z0: [("TL", 1, 2, np.sqrt(2) * Z0, np.pi / 2), ("TL", 1, 3, np.sqrt(2) * Z0, np.pi / 2),
                   ("Z", 2, 3, 2 * Z0)]
SW = -1j / np.sqrt(2) * np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]])
BRANCH = lambda Z0: [("TL", 1, 2, Z0 / np.sqrt(2), np.pi / 2), ("TL", 4, 3, Z0 / np.sqrt(2), np.pi / 2),
                     ("TL", 1, 4, Z0, np.pi / 2), ("TL", 2, 3, Z0, np.pi / 2)]
SH = -1 / np.sqrt(2) * np.array([[0, 1j, 1, 0], [1j, 0, 0, 1], [1, 0, 0, 1j], [0, 1, 1j, 0]])

print("=== Gamma_in formula vs circuit (series 30+j40 then shunt 0.01+0.02j S, load 20-j35) ===")
els = [("Z", 1, 3, 30 + 40j), ("Z", 3, 0, 1 / (0.01 + 0.02j)), ("Z", 3, 2, 1e-9)]
S = smatrix(els, [1, 2])
ZL = 20 - 35j
r = solve(els + [("Z", 2, 0, ZL)], [1], Z0, Vs=[1.0])
print(" circuit Gin =", pol(r["b"][0] / r["a"][0]), "  formula Gin =", pol(gin(S, gamma(ZL))))
print()

print("=== Example 4(c) (slide chung tr. 17): short at port 2 ===")
S = np.array([[0.15, 0.85 * np.exp(-1j * d(45))], [0.85 * np.exp(1j * d(45)), 0.2]])
G = gin(S, -1)
print(" Gamma =", pol(G), cfmt(G), f" RL = {-db(G):.2f} dB")
print()

print("=== Exercise 3 (slide chung tr. 26): port 2 matched, port 3 short ===")
S = np.array([[0, 0.2, 0.5], [0.5, 0, 0.2], [0.5, 0.5, 0]])
a, b = terminate(S, [1, 0, 0], [None, 0, -1])
print(" Gamma_1 = b1/a1 =", cfmt(b[0]), "  T21 = b2/a1 =", cfmt(b[1]))
print(" reciprocal", is_reciprocal(S), " col power", col_power(S))
print()

print("=== Exercise 4 (slide chung tr. 27) ===")
S4 = np.array([[0.178 * np.exp(1j * d(90)), 0.6 * np.exp(1j * d(45)), 0.4 * np.exp(1j * d(45)), 0],
               [0.6 * np.exp(1j * d(45)), 0, 0, 0.3 * np.exp(-1j * d(45))],
               [0.4 * np.exp(1j * d(45)), 0, 0, 0.5 * np.exp(-1j * d(45))],
               [0, 0.3 * np.exp(-1j * d(45)), 0.5 * np.exp(-1j * d(45)), 0]])
print(" (a) reciprocal", is_reciprocal(S4), " col power", np.round(col_power(S4), 4), " lossless", is_lossless(S4))
print(f" (b) RL = {-db(S4[0,0]):.2f} dB  (c) IL = {-db(S4[3,1]):.2f} dB, delay = {-np.degrees(np.angle(S4[3,1])):.0f} deg")
a, b = terminate(S4, [1, 0, 0, 0], [None, 0, -1, 0])
print(" (d) Gamma_1 =", pol(b[0]), cfmt(b[0]), "  check S11 - S13*S31 =", pol(S4[0, 0] - S4[0, 2] * S4[2, 0]))
print()

print("=== Bai mau: Review 'S Matrix - Cau 1' (Wilkinson, Z0 = 50, P_inc = 2 mW) ===")
ZL2, ZL3 = 50 + 25j, 50 - 25j
G2, G3 = gamma(ZL2), gamma(ZL3)
print(" Gamma2 =", cfmt(G2), "=", pol(G2), "   Gamma3 =", cfmt(G3), "=", pol(G3))
Pinc = 2e-3
a1 = np.sqrt(2 * Pinc)                       # |a1|^2/2 = Pinc
a, b = terminate(SW, [a1, 0, 0], [None, G2, G3])
P = lambda x: abs(x) ** 2 / 2
print(f" b2 -> {P(b[1])*1e3:.4f} mW, b3 -> {P(b[2])*1e3:.4f} mW toward loads")
print(f" a2 (reflected by load 2) {P(a[1])*1e3:.5f} mW, a3 {P(a[2])*1e3:.5f} mW")
Gin = b[0] / a1
print(f" b1 = {cfmt(Gin)} * a1 -> Gamma_in = {pol(Gin)};  P back to P1 = {P(b[0])*1e6:.3f} uW = {10*np.log10(P(b[0])/1e-3):.2f} dBm; RL = {-db(Gin):.2f} dB")
PL2 = P(b[1]) - P(a[1]); PL3 = P(b[2]) - P(a[2])
Pdiss = sum(P(a)) - sum(P(b))
print(f" P_load2 = {PL2*1e3:.4f} mW, P_load3 = {PL3*1e3:.4f} mW, P_resistor = {Pdiss*1e3:.4f} mW")
print(f" check: 2 mW = {(PL2+PL3+P(b[0])+Pdiss)*1e3:.4f} mW;  |a2-a3|^2/4 = {abs(a[1]-a[2])**2/4*1e3:.4f} mW")
# full circuit: Wilkinson with lines + resistor, source Vs with Zs = Z0 so that a1 = sqrt(2*Pinc)
Vs = a1 * 2 * np.sqrt(Z0)
els = WILK(Z0)
r = solve(els, [1, 2, 3], Z0, Vs=[Vs, 0, 0], Zt=[Z0, ZL2, ZL3])
VR = r["Vn"][2] - r["Vn"][3]
print(f" circuit: Gamma_in = {pol(r['b'][0]/r['a'][0])}, P_load2 = {0.5*abs(r['V'][1])**2*np.real(1/ZL2)*1e3:.4f} mW,"
      f" P_load3 = {0.5*abs(r['V'][2])**2*np.real(1/ZL3)*1e3:.4f} mW, P_R(100 ohm) = {0.5*abs(VR)**2/100*1e3:.4f} mW")
print(" (b) lambda/2 at P1:")
Sp = shift(SW, [np.pi, 0, 0])
print(mat(Sp)); print("  = (j/sqrt2)*[[0,1,1],[1,0,0],[1,0,0]]?", np.allclose(Sp, -SW))
els_b = [("TL", 9, 1, Z0, np.pi)] + WILK(Z0)
Sc = smatrix(els_b, [9, 2, 3])
print("  circuit with the extra line:", np.allclose(Sc, Sp), "  |S23| =", abs(Sc[1, 2]))
print()

print("=== Bien the: P2 short, P3 matched, P_inc = 2 mW ===")
a, b = terminate(SW, [a1, 0, 0], [None, -1, 0])
print(f" b1 = {cfmt(b[0]/a1)} a1 -> back {P(b[0])*1e3:.3f} mW; P3 = {P(b[2])*1e3:.3f} mW; resistor = {(sum(P(a))-sum(P(b)))*1e3:.3f} mW")
r = solve(WILK(Z0), [1, 2, 3], Z0, Vs=[Vs, 0, 0], Zt=[Z0, 1e-9, Z0])
VR = r["Vn"][2] - r["Vn"][3]
print(f" circuit: back {abs(r['b'][0])**2/2*1e3:.3f} mW, P3 {0.5*abs(r['V'][2])**2/Z0*1e3:.3f} mW, resistor {0.5*abs(VR)**2/100*1e3:.3f} mW")
print()

print("=== HK242 C2: Wilkinson Z0 = 75, V1 = 2 V peak at P1, loads 75 ===")
Z75 = 75.0
S = smatrix(WILK(Z75), [1, 2, 3], Z75)
print(" circuit S = SW?", np.allclose(S, SW))
V1p = 2.0      # S11 = 0 and loads matched -> V1 = V1+
V2 = SW[1, 0] * V1p; V3 = SW[2, 0] * V1p
print(" V2 =", pol(V2), " V3 =", pol(V3), f" P2 = P3 = {abs(V2)**2/(2*Z75)*1e3:.4f} mW, P_in = {V1p**2/(2*Z75)*1e3:.4f} mW")
r = solve(WILK(Z75), [1, 2, 3], Z75, Vs=[4.0, 0, 0])
print(" circuit (source 4 V + 75 ohm): V1 =", pol(r["V"][0]), " V2 =", pol(r["V"][1]), " V3 =", pol(r["V"][2]))
Sp = shift(SW, [0, np.pi, np.pi])
print(" (b) lambda/2 at P2 and P3:"); print(mat(Sp)); print("  = -SW?", np.allclose(Sp, -SW))
els_b = WILK(Z75) + [("TL", 2, 8, Z75, np.pi), ("TL", 3, 9, Z75, np.pi)]
print("  circuit:", np.allclose(smatrix(els_b, [1, 8, 9], Z75), Sp))
print()

print("=== HK241 C2: resistive Delta divider, R = R0 = 50; (c) lambda/4 at P1, P3 ===")
DELTA = lambda R: [("Z", 1, 2, R), ("Z", 1, 3, R), ("Z", 2, 3, R)]
S = smatrix(DELTA(50.0), [1, 2, 3])
print(mat(S))
Sp = shift(S, [np.pi / 2, 0, np.pi / 2])
print(" S' ="); print(mat(Sp)); print(np.round(Sp * 2, 6))
els_c = [("TL", 7, 1, Z0, np.pi / 2), ("TL", 3, 9, Z0, np.pi / 2)] + DELTA(50.0)
print(" circuit with lines:", np.allclose(smatrix(els_c, [7, 2, 9]), Sp))
print()

print("=== HK243 C2: hybrid + two equal loads ZL at ports 2,3 -> 2-port (1,4) ===")
S = smatrix(BRANCH(Z0), [1, 2, 3, 4])
print(" circuit S = exam matrix?", np.allclose(S, SH))
for ZL in (0.0 + 1e-9, 1e9, 8.578643762690497, 291.4213562373095, 25 + 10j):
    G = gamma(ZL)
    a, b = terminate(SH, [1, 0, 0, 0], [None, G, G, 0])
    S11, S41 = b[0], b[3]
    a, b = terminate(SH, [0, 0, 0, 1], [0, G, G, None])
    S14, S44 = b[0], b[3]
    print(f" ZL={ZL:.4g}: Gamma={pol(G)}  S11={abs(S11):.1e} S41={pol(S41)} jGamma={pol(1j*G)} S14={pol(S14)} S44={abs(S44):.1e}")
k = 1 / np.sqrt(2)
for G in (k, -k):
    print(f" |Gamma| = 1/sqrt2, Gamma = {G:+.4f} -> ZL = {Z0*(1+G)/(1-G):.3f} ohm")
# (b) source 1 V (peak), 50 ohm at port 1; Z4 = 100 at port 4
ZL = 50 * (1 - k) / (1 + k)
G4 = gamma(100.0)
Pav = 1 ** 2 / (8 * 50)
S2 = np.array([[0, 1j * gamma(ZL)], [1j * gamma(ZL), 0]])
GT = abs(S2[1, 0]) ** 2 * (1 - abs(G4) ** 2)
print(f" Gamma4 = {G4:.4f}; Pav = {Pav*1e3:.3f} mW; G_T = {GT:.4f} ({10*np.log10(GT):.2f} dB); P_Z4 = {GT*Pav*1e3:.4f} mW = {10*np.log10(GT*Pav/1e-3):.2f} dBm")
print(f" Gamma_in seen by source = {pol(gin(S2, G4))}")
for ZLx in (ZL, 50 * (1 + k) / (1 - k)):
    els = BRANCH(Z0) + [("Z", 2, 0, ZLx), ("Z", 3, 0, ZLx)]
    r = solve(els, [1, 4], Z0, Vs=[1.0, 0], Zt=[50, 100])
    PZ4 = 0.5 * abs(r["V"][1]) ** 2 / 100
    Psrc = 0.5 * np.real(r["V"][0] * np.conj(r["I"][0]))
    PZL = 0.5 * abs(r["Vn"][2]) ** 2 / ZLx + 0.5 * abs(r["Vn"][3]) ** 2 / ZLx
    print(f"  circuit ZL={ZLx:.3f}: P_Z4 = {PZ4*1e3:.4f} mW, P into port 1 = {Psrc*1e3:.4f} mW, P in two ZL = {PZL*1e3:.4f} mW")
# alternative reading: 3 dB = P_Z4 / Pav = 1/2
g = np.sqrt(0.5 / (1 - abs(G4) ** 2))
print(f" alt. reading (P_Z4 = Pav/2): |Gamma| = {g:.4f} -> ZL = {Z0*(1-g)/(1+g):.3f} or {Z0*(1+g)/(1-g):.3f} ohm")
print()

print("=== chua-de: extra numbers (HK242-C2, HK243-C2, HK241-C2) ===")
V2 = abs(-1j / np.sqrt(2) * 2.0)               # |S21| * V1+, V1+ = 2 V (P1 matched)
P = V2 ** 2 / (2 * 75)
print(f" HK242 C2: |V2| = |V3| = {V2:.4f} V; P per load = {P*1e3:.4f} mW = {10*np.log10(P/1e-3):.2f} dBm; P1 supplies {2**2/(2*75)*1e3:.4f} mW = 2 x {P*1e3:.4f}")
print(f" HK243 C2: mismatch factor 1-|G4|^2 = {1-(1/3)**2:.4f} -> {10*np.log10(8/9):.2f} dB; total {10*np.log10(0.5*8/9):.2f} dB")
print(f"   alt reading P_Z4 = Pav/2 = {2.5/2:.3f} mW = {10*np.log10(1.25):.2f} dBm")
print(f" HK241 C2(c): S' reciprocal {is_reciprocal(Sp)}, |S'| equals |S| {np.allclose(abs(Sp), abs(shift(Sp, [-np.pi/2, 0, -np.pi/2])))}")
print()

print("=== 03c Khoi dong: Wilkinson 50, 2 mW incident at P1, P2 = 150 ohm, P3 = 50 ohm ===")
Vp = np.sqrt(2 * Z0 * 2e-3)                       # incident V+ for 2 mW
r = solve(WILK(Z0), [1, 2, 3], Z0, Vs=[2 * Vp, 0, 0], Zt=[Z0, 150.0, Z0])
V = r["V"]
G2 = gamma(150.0)
print(f" Gamma2 = {G2:.4f}")
print(f" circuit: Gamma_in = {pol((V[0] - Vp) / Vp)}")
print(f" formula: S12*S21*G2/(1 - S22*G2) = {pol(SW[0,1]*SW[1,0]*G2/(1 - SW[1,1]*G2))}")
P2 = 0.5 * abs(V[1]) ** 2 / 150; P3 = 0.5 * abs(V[2]) ** 2 / Z0
PR = 0.5 * abs(V[1] - V[2]) ** 2 / (2 * Z0)
Pback = 0.5 * abs(V[0] - Vp) ** 2 / Z0
print(f" P back to P1 = {Pback*1e3:.4f} mW, P2 load = {P2*1e3:.4f} mW, P3 load = {P3*1e3:.4f} mW, R = {PR*1e3:.4f} mW,"
      f" sum = {(Pback+P2+P3+PR)*1e3:.4f} mW")
a1 = 1.0; b2 = SW[1, 0] * a1; a2 = G2 * b2; b1 = SW[0, 1] * a2
print(f" wave tracing (a1 = 1): b2 = {pol(b2)}, a2 = {pol(a2)}, b1 = {pol(b1)}; power of a2 = {2*abs(a2)**2:.4f} mW")
print()

print("=== 03c bai mau (a), trinh bay lai: |G|^2 vs Re G, R power by subtraction ===")
for X in (25, 10, 80):
    G = gamma(50 + 1j * X)
    print(f" ZL = 50+j{X}: |G|^2 = {abs(G)**2:.5f}, Re G = {G.real:.5f}")
G2 = gamma(50 + 25j); G3 = gamma(50 - 25j)
print(" 1/17 =", 1 / 17)
Gin = -(G2 + G3) / 2
P_back = abs(Gin) ** 2 * 2.0
P_refl_each = abs(G2) ** 2 * 1.0
print(f" Gin = {pol(Gin)}; P back = {P_back*1e3:.3f} uW; reflected per load = {P_refl_each:.5f} mW;"
      f" R by subtraction = {2*P_refl_each - P_back:.5f} mW")
a1 = 2.0  # |a1|^2/2 = 2 mW
b2 = SW[1, 0] * a1; b3 = SW[2, 0] * a1
print(f" R by 1/4|a2-a3|^2 = {0.25*abs(G2*b2 - G3*b3)**2:.5f} mW; adding powers (wrong) would give {2*P_refl_each:.4f} mW back")
print()

print("=== 03c bai mau (a): two return paths to P1 as phasors (a1 = 1) ===")
S21 = SW[1, 0]; S12 = SW[0, 1]
G2 = gamma(50 + 25j); G3 = gamma(50 - 25j)
b2 = S21; a2 = G2 * b2; p2 = S12 * a2
b3 = S21; a3 = G3 * b3; p3 = S12 * a3
print(f" path P2: b2 = {pol(b2)}, a2 = G2*b2 = {pol(a2)}, to P1 = S12*a2 = {pol(p2)} = {cfmt(p2)}")
print(f" path P3: b3 = {pol(b3)}, a3 = G3*b3 = {pol(a3)}, to P1 = S12*a3 = {pol(p3)} = {cfmt(p3)}")
print(f" sum = {cfmt(p2 + p3)}")
print(f" each path alone -> {abs(p2)**2*2:.5f} mW; wrong power sum = {2*abs(p2)**2*2:.5f} mW; right = {abs(p2+p3)**2*2*1e3:.3f} uW")
