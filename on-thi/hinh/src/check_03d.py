"""Checks for 03d (power dividers, Wilkinson, 90-degree hybrid) and
chua-de HK241-C2 (a), HK242-C1 (bent lambda/2 cable), HK221 C1."""
import numpy as np
from snet import *

Z0 = 50.0

print("=== Bai mau 03d: resistive Y divider (Pozar 7.2), R = Z0/3 ===")
STAR = lambda R: [("Z", 1, 4, R), ("Z", 2, 4, R), ("Z", 3, 4, R)]
R = Z0 / 3
print(f" Zin with ports 2,3 = Z0: R + (R + Z0)/2 = {R + (R + Z0)/2:.4f}")
S = smatrix(STAR(R), [1, 2, 3])
print(mat(S)); print(" reciprocal", is_reciprocal(S), " col power", col_power(S))
r = solve(STAR(R), [1, 2, 3], Z0, Vs=[2.0, 0, 0])          # incident 1 V -> 10 mW
Pin = 0.5 * np.real(r["V"][0] * np.conj(r["I"][0]))
P2 = 0.5 * abs(r["V"][1]) ** 2 / Z0; P3 = 0.5 * abs(r["V"][2]) ** 2 / Z0
Vc = r["Vn"][4]
PR = sum(0.5 * abs(x) ** 2 / R for x in (r["V"][0] - Vc, r["V"][1] - Vc, r["V"][2] - Vc))
print(f" Vs = 2 V: V1 = {pol(r['V'][0])}, Vcenter = {pol(Vc)}, V2 = {pol(r['V'][1])}")
print(f" P_in = {Pin*1e3:.3f} mW, P2 = {P2*1e3:.3f}, P3 = {P3*1e3:.3f}, P in 3 resistors = {PR*1e3:.3f} mW")
for Rt in (10, Z0 / 3, 25):
    S = smatrix(STAR(Rt), [1, 2, 3])
    print(f"  R = {Rt:.3f}: S11 = {pol(S[0,0])}, S21 = {pol(S[1,0])}")
print()

print("=== HK241 C2(a): Delta divider, find R ===")
DELTA = lambda R: [("Z", 1, 2, R), ("Z", 1, 3, R), ("Z", 2, 3, R)]
for Rt in (25, 50, 100):
    S = smatrix(DELTA(Rt), [1, 2, 3])
    print(f"  R = {Rt}: Zin = (R+Z0)/2 = {(Rt+Z0)/2}; S11 = {pol(S[0,0])}, S21 = {pol(S[1,0])}, S32 = {pol(S[2,1])}")
print("  Y-Delta: R_delta = 3 R_star =", 3 * Z0 / 3)
r = solve(DELTA(50.0), [1, 2, 3], Z0, Vs=[2.0, 0, 0])
print(f"  Vs = 2 V: V1 = {pol(r['V'][0])}, V2 = {pol(r['V'][1])}, V3 = {pol(r['V'][2])}; current in R23 = {abs(r['V'][1]-r['V'][2])/50:.2e} A")
print()

print("=== Wilkinson (equal split) built from lines + resistor ===")
WILK = [("TL", 1, 2, np.sqrt(2) * Z0, np.pi / 2), ("TL", 1, 3, np.sqrt(2) * Z0, np.pi / 2), ("Z", 2, 3, 2 * Z0)]
S = smatrix(WILK, [1, 2, 3])
print(mat(S)); print(" reciprocal", is_reciprocal(S), " col power", np.round(col_power(S), 6))
print(" even mode: quarter-wave sqrt2*Z0 turns 2*Z0 into", (np.sqrt(2) * Z0) ** 2 / (2 * Z0))
print(" odd mode: port sees R/2 =", 2 * Z0 / 2, "(line shorted at P1 -> open at P2)")
r = solve(WILK, [1, 2, 3], Z0, Vs=[2.0, 0, 0])
VR = r["Vn"][2] - r["Vn"][3]
print(f" Vs = 2 V at P1: V2 = {pol(r['V'][1])}, V3 = {pol(r['V'][2])}, voltage across R = {abs(VR):.2e} V")
r = solve(WILK, [1, 2, 3], Z0, Vs=[0, 2.0, 0])
VR = r["Vn"][2] - r["Vn"][3]
print(f" Vs = 2 V at P2 (10 mW incident): P1 = {0.5*abs(r['V'][0])**2/Z0*1e3:.3f} mW, P3 = {0.5*abs(r['V'][2])**2/Z0*1e3:.2e} mW, P_R = {0.5*abs(VR)**2/(2*Z0)*1e3:.3f} mW")
# what if R missing: 3-port lossless reciprocal cannot be matched everywhere
Sn = smatrix(WILK[:2], [1, 2, 3])
print(" without resistor (lossless T-junction with quarter-wave arms):"); print(mat(Sn))
print("   lossless", is_lossless(Sn))
print()

print("=== Branch-line 90-degree hybrid (ports 1 TL, 2 TR, 3 BR, 4 BL) ===")
BR = [("TL", 1, 2, Z0 / np.sqrt(2), np.pi / 2), ("TL", 4, 3, Z0 / np.sqrt(2), np.pi / 2),
      ("TL", 1, 4, Z0, np.pi / 2), ("TL", 2, 3, Z0, np.pi / 2)]
S = smatrix(BR, [1, 2, 3, 4])
print(mat(S)); print(" reciprocal", is_reciprocal(S), " lossless", is_lossless(S))
print(" from port 1: S21 =", pol(S[1, 0]), " S31 =", pol(S[2, 0]), " S41 =", abs(S[3, 0]))
print(" phase difference port 2 vs 3:", np.degrees(np.angle(S[1, 0] / S[2, 0])), "deg")
print()

print("=== HK242 C1: two lambda/2 cables, sources 2Ro, load Ro (Ro = 50 for numbers) ===")
Ro = 50.0
BENT = [("TL", 1, 3, Ro, np.pi), ("Z", 3, 0, Ro), ("TL", 1, 2, Ro, np.pi)]
S = smatrix([("TL", 1, 3, Ro, np.pi), ("Z", 3, 0, Ro)], [1], Ro)
print(" (a) Gamma_in1 looking into l2 =", abs(S[0, 0]), "-> Zin1 = Ro")
for V1, V2, tag in ((-5.0, 5.0, "HK242: V1=5/180, V2=5/0"), (1.0, -1.0, "HK221: V1=1/0, V2=1/180"),
                    (5.0, 5.0, "in phase V1=V2=5/0")):
    r = solve(BENT, [1, 2], Ro, Vs=[V1, V2], Zt=[2 * Ro, 2 * Ro])
    Vn = r["Vn"]
    Pin1, Pin2 = r["P"]
    Pout = 0.5 * abs(Vn[3]) ** 2 / Ro
    Pav = abs(V1) ** 2 / (8 * 2 * Ro)
    print(f" {tag}: Input1 {pol(Vn[1])}, Input2 {pol(Vn[2])}, Output {pol(Vn[3])}")
    print(f"   P_in1 = {Pin1*1e3:.4f} mW, P_in2 = {Pin2*1e3:.4f} mW, P_out = {Pout*1e3:.4f} mW, P_avail each = {Pav*1e3:.4f} mW")
    print(f"   Z seen by source 1 = {cfmt(r['V'][0]/r['I'][0],3)}, source 2 = {cfmt(r['V'][1]/r['I'][1],3) if abs(r['I'][1])>1e-12 else 'inf'}")
print(" formula U1 = (V1 - V2)/4:", (-5 - 5) / 4, ";  P per input = 25/(16 Ro) =", 25 / (16 * Ro) * 1e3, "mW")
print()

print("=== chua-de HK242-C1: where the power flows (V1 = 5/180, V2 = 5/0, Ro = 50) ===")
r = solve(BENT, [1, 2], Ro, Vs=[-5.0, 5.0], Zt=[2 * Ro, 2 * Ro])
Vn = r["Vn"]; Pin1, Pin2 = r["P"]
P_l2 = 0.5 * abs(Vn[1]) ** 2 / Ro            # into l2 at Input1 (Zin1 = Ro)
P_l1 = Pin1 - P_l2                           # into l1 at Input1
I1 = (-5.0 - Vn[1]) / (2 * Ro)
IA = (5.0 - Vn[2]) / (2 * Ro)
print(f" into l2 at Input1 {P_l2*1e3:.4f} mW; into l1 at Input1 {P_l1*1e3:.4f} mW (negative: l1 delivers to Input1)")
print(f" I_source1 = {pol(I1)} A, I_A (into l1 at Input2) = {pol(IA)} A; U1/I1 = {cfmt(Vn[1]/I1, 3)} ohm")
print(f" power into l1 at Input2 = {0.5*np.real(Vn[2]*np.conj(IA))*1e3:.4f} mW")
print()

print("=== T-junction (Pozar 7.2, Ex 7.1): lossless junction of 3 lines, B = 0 ===")


def tj_formula(Zs):
    """S of a junction of lines Zs[i]; port i referenced to its own line Zs[i]."""
    Y = 1 / np.asarray(Zs, float); YT = Y.sum()
    n = len(Y); S = np.empty((n, n))
    for i in range(n):
        for j in range(n):
            S[i, j] = (2 * Y[i] - YT) / YT if i == j else 2 * np.sqrt(Y[i] * Y[j]) / YT
    return S


def tj_circuit(Zs):
    """Same S from the circuit: drive port j (source Vs, internal Zs[j]), others end in Zs[k].
    All ports meet at one node, so V_node = Vs*Yj / sum(Y)."""
    Zs = np.asarray(Zs, float); n = len(Zs); S = np.empty((n, n), complex)
    for j in range(n):
        Vs = 1.0
        V = Vs * (1 / Zs[j]) / np.sum(1 / Zs)            # nodal analysis, one node
        a_j = (Vs / 2) / np.sqrt(Zs[j])                  # incident wave: V+ = Vs/2
        for i in range(n):
            if i == j:
                S[i, j] = ((V - Vs / 2) / np.sqrt(Zs[j])) / a_j   # b_j from V- = V - V+
            else:
                S[i, j] = (V / np.sqrt(Zs[i])) / a_j              # matched port: V = V-
    return S


for Zs, tag in (([50, 50, 50], "three 50-ohm lines"), ([50, 100, 100], "equal split 50 -> 100 || 100"),
                ([50, 150, 75], "Pozar Ex 7.1, 2:1 split")):
    Sf, Sc = tj_formula(Zs), tj_circuit(Zs)
    print(f" {tag}: Zs = {Zs}; formula == circuit: {np.allclose(Sf, Sc)}")
    print(mat(Sc)); print("  reciprocal", is_reciprocal(Sc), " lossless", is_lossless(Sc),
                          " |S|^2 col 1:", np.round(np.abs(Sc[:, 0]) ** 2, 4))

print(" Ex 7.1: 1/Z1 + 1/Z2 = 1/Z0 with P1:P2 = 1:2 -> Z1 = 3Z0 =", 3 * Z0, ", Z2 = 3Z0/2 =", 1.5 * Z0)
print(f"  Zin = 150||75 = {150*75/225:.3f};  looking into 150 line: 50||75 = {50*75/125:.3f}, "
      f"Gamma = {(30-150)/(30+150):.4f};  into 75 line: 50||150 = {50*150/200:.3f}, Gamma = {(37.5-75)/(37.5+75):.4f}")
V0 = np.sqrt(2 * 50 * 3e-3)
print(f"  incident 3 mW: V0 = {V0:.4f} V, P150 = {V0**2/(2*150)*1e3:.4f} mW, P75 = {V0**2/(2*75)*1e3:.4f} mW")
print(f"  quarter-wave to 50 ohm: sqrt(150*50) = {np.sqrt(150*50):.2f}, sqrt(75*50) = {np.sqrt(75*50):.2f}")

print(" Ex 7.1 + quarter-wave transformers, all ports 50 ohm (circuit):")
TJ21 = [("TL", 1, 2, np.sqrt(150 * 50), np.pi / 2), ("TL", 1, 3, np.sqrt(75 * 50), np.pi / 2)]
S = smatrix(TJ21, [1, 2, 3]); print(mat(S))
print("  |S| :", np.round(np.abs(S), 4).tolist(), " lossless", is_lossless(S))

print(" equal-split T + lambda/4 70.7 ohm = Wilkinson without R (circuit, all ports 50):")
S = smatrix([("TL", 1, 2, np.sqrt(2) * Z0, np.pi / 2), ("TL", 1, 3, np.sqrt(2) * Z0, np.pi / 2)], [1, 2, 3])
print(mat(S)); print("  lossless", is_lossless(S))

print(" Bai tu lam: three 50-ohm lines, 9 mW incident at P1, P2 P3 matched:")
S = tj_circuit([50, 50, 50])
print(f"  back to P1 {9*abs(S[0,0])**2:.4f} mW, P2 {9*abs(S[1,0])**2:.4f} mW, P3 {9*abs(S[2,0])**2:.4f} mW")
V0 = 2 * np.sqrt(2 * 50 * 9e-3) * (1 / 50) / (3 / 50)   # Vs = 2 V+, node voltage
print(f"  V+ = {np.sqrt(2*50*9e-3):.4f} V, junction V0 = {V0:.4f} V")
print(" Bai bien the: three 50-ohm lines + lambda/4 50-ohm line at P2 and P3 (shift planes):")
S3 = tj_circuit([50, 50, 50]).astype(complex)
print(mat(shift(S3, [0, np.pi / 2, np.pi / 2])))
Sc = smatrix([("TL", 1, 2, 50, np.pi / 2), ("TL", 1, 3, 50, np.pi / 2)], [1, 2, 3])
print("  circuit agrees:", np.allclose(Sc, shift(S3, [0, np.pi / 2, np.pi / 2])))
print()

print("=== HK242 C1 by superposition (chapter-1 method), Ro = 50 ===")
Ro = 50.0
BENT = [("TL", 1, 3, Ro, np.pi), ("Z", 3, 0, Ro), ("TL", 1, 2, Ro, np.pi)]
V1, V2 = -5.0, 5.0
r1 = solve(BENT, [1, 2], Ro, Vs=[V1, 0.0], Zt=[2 * Ro, 2 * Ro])
r2 = solve(BENT, [1, 2], Ro, Vs=[0.0, V2], Zt=[2 * Ro, 2 * Ro])
print(f" V1 only: U1' = {pol(r1['Vn'][1])} (formula V1/4 = {V1/4}); Zin seen at Input1 = Ro||2Ro = {Ro*2*Ro/(3*Ro):.3f}")
print(f" V2 only: U2'' = {pol(r2['Vn'][2])} (formula V2/4 = {V2/4}); U1'' = {pol(r2['Vn'][1])} (formula -V2/4 = {-V2/4})")
print(f" sum U1 = {pol(r1['Vn'][1] + r2['Vn'][1])}")
