"""Checks for 03b (S of simple networks, reciprocal / lossless) and chua-de HK231-C2."""
import itertools
import numpy as np
from snet import *

d = np.deg2rad
Z0 = 50.0

print("=== Bang S co ban: so cong thuc voi giai mach ===")
for Z in (30 + 40j, 100, -25j):
    z = Z / Z0
    S = smatrix([("Z", 1, 2, Z)], [1, 2])
    ok = np.allclose(S, [[z / (z + 2), 2 / (z + 2)], [2 / (z + 2), z / (z + 2)]])
    print(f" series Z={Z}: S11={pol(S[0,0])} S21={pol(S[1,0])} formula ok={ok}  S12=1-S11? {np.isclose(S[0,1],1-S[0,0])}")
for Y in (0.01 + 0.02j, 0.02, -0.01j):
    y = Y * Z0
    S = smatrix([("Z", 1, 0, 1 / Y), ("Z", 1, 2, 1e-9)], [1, 2])
    ok = np.allclose(S, [[-y / (y + 2), 2 / (y + 2)], [2 / (y + 2), -y / (y + 2)]], atol=1e-7)
    print(f" shunt Y={Y}: S11={pol(S[0,0])} S21={pol(S[1,0])} formula ok={ok}  S12=1+S11? {np.isclose(S[0,1],1+S[0,0],atol=1e-7)}")
for th in (np.pi / 2, np.pi, d(54)):
    S = smatrix([("TL", 1, 2, Z0, th)], [1, 2])
    print(f" line theta={np.degrees(th):.0f} deg: S11={abs(S[0,0]):.1e}  S21={pol(S[1,0])}")
print()

print("=== Ex3.1 (Review tr. 4): T attenuator 3 dB, Z0 = 50 ===")
for name, k in (("|S21|^2 = 1/2", 1 / np.sqrt(2)), ("exact 3.00 dB", 10 ** (-3 / 20))):
    R = Z0 * (1 - k) / (1 + k)
    R3 = (Z0 ** 2 - R ** 2) / (2 * R)
    R3b = 2 * Z0 * k / (1 - k ** 2)
    S = smatrix([("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R)], [1, 2])
    print(f" {name}: k={k:.5f}  R1=R2={R:.4f}  R3={R3:.4f} (other formula {R3b:.4f})")
    print(mat(S))
    print(f"   reciprocal={is_reciprocal(S)} lossless={is_lossless(S)} col power={col_power(S)}")
k = 1 / np.sqrt(2); R = Z0 * (1 - k) / (1 + k); R3 = (Z0 ** 2 - R ** 2) / (2 * R)
r = solve([("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R)], [1, 2], Z0, Vs=[2, 0])
V1, V2, Vm = r["V"][0], r["V"][1], r["Vn"][3]
I1 = r["I"][0]; I3 = Vm / R3; I2 = -r["I"][1]
print(f" Vs=2 V: V1={pol(V1)} Vm={pol(Vm)} V2={pol(V2)}  I1={abs(I1)*1e3:.3f} mA I3={abs(I3)*1e3:.3f} mA I2={abs(I2)*1e3:.3f} mA")
PR1 = 0.5 * abs(I1) ** 2 * R; PR3 = 0.5 * abs(I3) ** 2 * R3; PR2 = 0.5 * abs(I2) ** 2 * R; PL = 0.5 * abs(V2) ** 2 / Z0
print(f" P_R1={PR1*1e3:.3f} P_R3={PR3*1e3:.3f} P_R2={PR2*1e3:.3f} P_load={PL*1e3:.3f} sum={(PR1+PR3+PR2+PL)*1e3:.3f} mW; P_inc={abs(r['a'][0])**2/2*1e3:.3f} mW")
S = smatrix([("Z", 1, 3, 8.56), ("Z", 3, 0, 141.8), ("Z", 3, 2, 8.56)], [1, 2])
print(f" slide chung Ex3 / Pozar Ex4.4 (8.56, 141.8): S11={abs(S[0,0]):.4f} S21={pol(S[1,0])} = {db(S[1,0]):.3f} dB")
print()

print("=== Example 1 (slide chung tr. 15): S=[[0.1, j0.8],[j0.8, 0.2]] ===")
S = np.array([[0.1, 0.8j], [0.8j, 0.2]])
print(" reciprocal", is_reciprocal(S), " col power", col_power(S), " lossless", is_lossless(S))
print("=== Example 4(a) (slide chung tr. 17) ===")
S = np.array([[0.15, 0.85 * np.exp(-1j * d(45))], [0.85 * np.exp(1j * d(45)), 0.2]])
print(" reciprocal", is_reciprocal(S), " col power", col_power(S), " lossless", is_lossless(S))
print()

print("=== Exercise 2 (slide chung tr. 25): lossless reciprocal real 3-port ===")
sols = []
for s12, s22, s23 in itertools.product([0.5, -0.5], [0.5, -0.5], [1 / np.sqrt(2), -1 / np.sqrt(2)]):
    S = np.array([[0.5, s12, 1 / np.sqrt(2)], [s12, s22, s23], [1 / np.sqrt(2), s23, 0]])
    if is_lossless(S):
        sols.append(S)
        print(" solution: S12=S21=%+.4f S22=%+.4f S23=S32=%+.4f" % (s12, s22, s23))
# make sure magnitudes are forced: |S12|^2 = 1-1/4-1/2, |S23|^2 = 1-1/2, |S22|^2 = 1-|S12|^2-|S23|^2
print(" forced magnitudes:", np.sqrt(1 - 0.25 - 0.5), np.sqrt(1 - 0.5), np.sqrt(1 - 0.25 - 0.5))
print()

print("=== HK222 C2: 6 dB Pi attenuator, Z0 = 50 ===")
for name, k in (("6.00 dB", 10 ** (-6 / 20)), ("|S21| = 0.5", 0.5)):
    Rsh = Z0 * (1 + k) / (1 - k)
    Rse = Z0 * (1 - k ** 2) / (2 * k)
    S = smatrix([("Z", 1, 0, Rsh), ("Z", 1, 2, Rse), ("Z", 2, 0, Rsh)], [1, 2])
    print(f" {name}: k={k:.5f} R_shunt={Rsh:.3f} R_series={Rse:.3f}  S11={abs(S[0,0]):.1e} S21={pol(S[1,0])} ({db(S[1,0]):.3f} dB)")
print()

print("=== HK221 C2(a,b): 3 dB T, R0 = 75 ===")
Z75 = 75.0
k = 1 / np.sqrt(2); R = Z75 * (1 - k) / (1 + k); R3 = (Z75 ** 2 - R ** 2) / (2 * R)
S = smatrix([("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R)], [1, 2], Z75)
print(f" R1=R2={R:.3f} R3={R3:.3f}"); print(mat(S))
k = 10 ** (-3 / 20); R = Z75 * (1 - k) / (1 + k); R3 = 2 * Z75 * k / (1 - k ** 2)
print(f" exact 3.00 dB: R1=R2={R:.3f} R3={R3:.3f}")
print()

print("=== HK231 C2 / Pozar Problem 11.6: unilateral FET model ===")
def fet(f, Ri, Cgs, gm, Rds, Cds, Cgd=0.0):
    w = 2 * np.pi * f
    els = [("Z", 1, 4, Ri), ("Z", 4, 0, 1 / (1j * w * Cgs)), ("G", 2, 0, 4, 0, gm),
           ("Z", 2, 0, Rds), ("Z", 2, 0, 1 / (1j * w * Cds))]
    if Cgd:
        els.append(("Z", 1, 2, 1 / (1j * w * Cgd)))
    return smatrix(els, [1, 2])
pz = dict(Ri=7.0, Cgs=0.3e-12, gm=40e-3, Rds=400.0, Cds=0.12e-12)
for f in (2e9, 4e9):
    w = 2 * np.pi * f
    Z11 = pz["Ri"] - 1j / (w * pz["Cgs"])
    Z22 = 1 / (1 / pz["Rds"] + 1j * w * pz["Cds"])
    S = fet(f, **pz)
    S11f = (Z11 - Z0) / (Z11 + Z0); S22f = (Z22 - Z0) / (Z22 + Z0)
    S21_ok = 2j * Z0 * Z22 * pz["gm"] / (w * pz["Cgs"] * (Z11 + Z0) * (Z22 + Z0))
    S21_exam = 2j * Z0 * pz["gm"] / (w * pz["Cgs"]) / ((Z11 + Z0) * (Z22 + Z0))
    print(f" f={f/1e9:.0f} GHz: Z11={cfmt(Z11,2)} Z22={cfmt(Z22,2)}")
    print(f"   circuit : S11={pol(S[0,0])} S12={abs(S[0,1]):.1e} S21={pol(S[1,0])} S22={pol(S[1,1])}")
    print(f"   formula : S11={pol(S11f)} S21 (with Z22)={pol(S21_ok)} S22={pol(S22f)}")
    print(f"   exam/Pozar text S21 without Z22 = {pol(S21_exam)}  (unit 1/ohm -> wrong)")
    Sg = fet(f, **pz, Cgd=0.01e-12)
    print(f"   with Cgd=0.01 pF: S12={pol(Sg[0,1])} S21={pol(Sg[1,0])}  -> nearly unilateral")
    print(f"   reciprocal={is_reciprocal(S)}  col power={col_power(S)}")
# symbolic-style check with random values
rng = np.random.default_rng(1)
for _ in range(3):
    f = rng.uniform(1e9, 10e9); Ri = rng.uniform(2, 20); Cgs = rng.uniform(0.1e-12, 1e-12)
    gm = rng.uniform(0.01, 0.1); Rds = rng.uniform(100, 600); Cds = rng.uniform(0.05e-12, 0.5e-12)
    w = 2 * np.pi * f
    Z11 = Ri - 1j / (w * Cgs); Z22 = 1 / (1 / Rds + 1j * w * Cds)
    S = fet(f, Ri, Cgs, gm, Rds, Cds)
    S21_ok = 2j * Z0 * Z22 * gm / (w * Cgs * (Z11 + Z0) * (Z22 + Z0))
    print(f" random check: circuit S21={pol(S[1,0])} formula={pol(S21_ok)} match={np.isclose(S[1,0], S21_ok)}")
print()

print("=== HK243 C3(a) (bien the): transistor model ri=10, Ci=-j20, gm=0.5 S, ro=80, Lo=j20 ===")
els = [("Z", 1, 3, 10), ("Z", 3, 0, -20j), ("G", 4, 0, 3, 0, 0.5), ("Z", 4, 0, 80), ("Z", 4, 2, 20j)]
S = smatrix(els, [1, 2])
print(mat(S))
Z11 = 10 - 20j; Z22 = 80 + 20j
S11f = (Z11 - Z0) / (Z11 + Z0); S22f = (Z22 - Z0) / (Z22 + Z0)
# S21 = 2 V2 / Vs: Vs at port 1 (Z0), V_pi = Vs*(-j20)/(Z11+Z0); node4: -gm*Vpi = V4*(1/80 + 1/(50+j20)); V2 = V4*50/(50+j20)
Vs = 1.0
Vpi = Vs * (-20j) / (Z11 + Z0)
V4 = -0.5 * Vpi / (1 / 80 + 1 / (50 + 20j))
V2 = V4 * 50 / (50 + 20j)
print(" hand: S11=", pol(S11f), " S22=", pol(S22f), " S21=2V2/Vs=", pol(2 * V2 / Vs))
print(f" |S21| = {abs(S[1,0]):.3f} = {db(S[1,0]):.2f} dB")
print()

print("=== chua-de HK231-C2: second route via Z-parameters (Pozar Table 4.2, Z12 = 0) ===")
f = 2e9; w = 2 * np.pi * f
Z11 = pz["Ri"] - 1j / (w * pz["Cgs"]); Z22 = 1 / (1 / pz["Rds"] + 1j * w * pz["Cds"])
Z21 = 1j * pz["gm"] * Z22 / (w * pz["Cgs"])          # V2/I1 with port 2 open
S21z = 2 * Z21 * Z0 / ((Z11 + Z0) * (Z22 + Z0))
Zm = np.array([[Z11, 0], [Z21, Z22]])
Sz = (Zm - Z0 * np.eye(2)) @ np.linalg.inv(Zm + Z0 * np.eye(2))
print(f" Z21 = {cfmt(Z21, 2)} ohm; S21 = 2 Z21 Z0 / ((Z11+Z0)(Z22+Z0)) = {pol(S21z)}; circuit {pol(fet(f, **pz)[1, 0])}")
print(" full Z -> S equals circuit:", np.allclose(Sz, fet(f, **pz)))
