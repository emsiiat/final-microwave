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
