"""Check every number of 04e (noise figure, noise circles, Friis) and part (d) of chua-de/HK24x-C3."""
from amp import *


def noise_detail(S, Fmin_dB, Gopt, rn, name):
    GMS, GML, _ = scm(S)
    Fmin = 10 ** (Fmin_dB / 10)
    a = abs(GMS - Gopt) ** 2
    b = 1 - abs(GMS) ** 2
    c = abs(1 + Gopt) ** 2
    F = Fmin + 4 * rn * a / (b * c)
    print(f"\n=== {name} ===")
    print(f"  Fmin = {Fmin_dB} dB = {Fmin:.4f} ; Gopt = {pol(Gopt)} = {cf(Gopt)} -> Zopt = {cf(zof(Gopt), 2)} ohm ;"
          f" rn = {rn} -> Rn = {rn*50:.2f} ohm")
    print(f"  GMS = {pol(GMS)} = {cf(GMS)} ; GMS - Gopt = {cf(GMS-Gopt)} ; |GMS - Gopt|^2 = {a:.4f} ; 1 - |GMS|^2 = {b:.4f} ;"
          f" 1 + Gopt = {cf(1+Gopt)} ; |1 + Gopt|^2 = {c:.4f}")
    print(f"  F(GMS) = {Fmin:.4f} + 4*{rn}*{a:.4f}/({b:.4f}*{c:.4f}) = {Fmin:.4f} + {4*rn*a/(b*c):.4f} = {F:.4f} -> NF = {dB(F):.4f} dB"
          f" (+{dB(F)-Fmin_dB:.3f} dB above NFmin) ; check fn {dB(noise_F(Fmin_dB, rn, Gopt, GMS)):.4f}")
    F0 = noise_F(Fmin_dB, rn, Gopt, 0)
    print(f"  no input matching (GS = 0): NF = {dB(F0):.4f} dB")
    Go = gout(S, Gopt)
    ga = GA(S, Gopt)
    Gi = gin(S, np.conj(Go))
    gm = abs((Gi - np.conj(Gopt)) / (1 - Gi * Gopt))
    print(f"  if GS = Gopt and GL = Gout* = {pol(np.conj(Go))}: GT = GA(Gopt) = {ga:.4f} = {dB(ga):.3f} dB (GTmax {dB(gtmax(S)):.3f} dB) ;"
          f" Gin = {pol(Gi)} ; input mismatch |G| = {gm:.4f} -> VSWR {(1+gm)/(1-gm):.3f}")
    return GMS


# ---------------------------------------------------------------- bai mau: Review Question 3 (d)
Sq3 = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
Gopt = P(0.380, 122.0)
GMS = noise_detail(Sq3, 0.58, Gopt, 0.055, "Review Q3 (d)")
print("  noise circles (figure kd-4):")
for Fdb in (0.7, 0.8, 1.0, 1.2):
    N, CF, RF = noise_circle(0.58, 0.055, Gopt, Fdb)
    print(f"    F = {Fdb} dB: N = {N:.4f} ; CF = Gopt/(N+1) = {pol(CF)} ; RF = {RF:.4f}")
print(f"    circle through GMS: F = {dB(noise_F(0.58, 0.055, Gopt, GMS)):.4f} dB")
print("  trade-off on the straight segment GMS -> Gopt (GL = Gout* each time):")
for t in (0, 0.25, 0.5, 0.75, 1.0):
    g = GMS + t * (Gopt - GMS)
    print(f"    t = {t:4.2f}: GS = {pol(g)} ; NF = {dB(noise_F(0.58, 0.055, Gopt, g)):.3f} dB ; GT = GA = {dB(GA(Sq3, g)):.3f} dB")

# ---------------------------------------------------------------- exams (d)
noise_detail((P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3)), 0.500, P(0.339, 143.3), 0.047, "HK241 C3 (d), 3 GHz")
noise_detail((P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)), 0.450, P(0.372, 124.5), 0.058, "HK242 C3 (d), 5 GHz")
noise_detail((P(0.425, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)), 0.490, P(0.356, 134.1), 0.052, "HK221 C3, 4 GHz")
noise_detail((P(0.424, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)), 0.480, P(0.356, 134.1), 0.052,
             "HK211 (5.5 GHz) [dap an chinh thuc: F tai GMS = 1.0565 dB]")

# ---------------------------------------------------------------- Pozar 12.5 = slide chung Example 6
print("\n=== Pozar Ex 12.5 / slide chung Example 6: 2 dB noise circle (Fmin 1.6 dB, Gopt 0.62/100, Rn 20 ohm) ===")
S = (P(0.6, -60), P(0.05, 26), P(1.9, 81), P(0.5, -60))
stab_report(S)
print(f"  U = {unilateral_U(S):.4f} -> error {dB(1/(1+unilateral_U(S))**2):+.2f} .. {dB(1/(1-unilateral_U(S))**2):+.2f} dB")
N, CF, RF = noise_circle(1.6, 20 / 50, P(0.62, 100), 2.0)
print(f"  N = {N:.4f} ; CF = {pol(CF)} ; RF = {RF:.4f}   [Pozar/slide: N = 0.0986 (F rounded 1.58, Fmin 1.445), CF 0.56/100, RF 0.24]")
Nr = (1.58 - 1.445) / (4 * 0.4) * abs(1 + P(0.62, 100)) ** 2
print(f"  with the rounded F = 1.58, Fmin = 1.445: N = {Nr:.4f}")

# ---------------------------------------------------------------- Friis
print("\n=== Friis: Review Q3 LNA followed by a second stage ===")
F_ms, G_ms = noise_F(0.58, 0.055, Gopt, GMS), gtmax(Sq3)
F_op, G_op = 10 ** 0.058, GA(Sq3, Gopt)
for F2db in (3, 8, 15):
    F2 = 10 ** (F2db / 10)
    a = friis([F_ms, F2], [G_ms])
    b = friis([F_op, F2], [G_op])
    print(f"  F2 = {F2db} dB: max-gain LNA ({dB(F_ms):.3f} dB, {dB(G_ms):.2f} dB) -> {a:.4f} = {dB(a):.3f} dB ;"
          f" min-noise LNA ({dB(F_op):.3f} dB, {dB(G_op):.2f} dB) -> {b:.4f} = {dB(b):.3f} dB")
F2 = 10 ** 0.8
print(f"  detail F2 = 8 dB = {F2:.4f}: (F2-1)/G1 = {(F2-1)/G_ms:.4f} (max gain) ; {(F2-1)/G_op:.4f} (min noise)")
bad = friis([F2, F_ms], [10 ** (-0.6)])
print(f"  wrong order (8 dB stage with G = -6 dB first, then the LNA at max gain): {bad:.3f} = {dB(bad):.2f} dB")
print("\n=== Friis: Pozar style example, lossy line before the LNA ===")
L = 10 ** 0.1   # 1 dB loss: F = L, G = 1/L at room temperature
c = friis([L, F_op], [1 / L])
print(f"  1 dB line (F = {L:.4f}, G = {1/L:.4f}) then LNA {dB(F_op):.2f} dB: F = {c:.4f} = {dB(c):.3f} dB (= 1 dB + 0.58 dB)")

# ---------------------------------------------------------------- extra checks quoted in 04e
print("\n=== 04e extras ===")
Gopt_q3 = P(0.38, 122)
N, CF, RF = noise_circle(0.58, 0.055, Gopt_q3, 1.0)
print(f"  Review Q3 1.0 dB circle: CF = {pol(CF)} = {cf(CF)}, RF = {RF:.4f} ; |GMS - CF| = {abs(GMS - CF):.4f} (outside) ;"
      f" |0 - CF| = {abs(CF):.4f} (inside)")
S = (P(0.6, -60), P(0.05, 26), P(1.9, 81), P(0.5, -60))
GSp = P(0.53, 75)
gs = (1 - abs(GSp) ** 2) / abs(1 - S[0] * GSp) ** 2
gl = 1 / (1 - abs(S[3]) ** 2)
print(f"  Pozar 12.5 final design GS = 0.53/75: NF = {dB(noise_F(1.6, 0.4, P(0.62, 100), GSp)):.3f} dB ; GS = {dB(gs):.3f} dB ;"
      f" GL = {dB(gl):.3f} dB ; G0 = {dB(abs(S[2])**2):.3f} dB ; GTU = {dB(gs*gl*abs(S[2])**2):.3f} dB [slide 1.7 + 5.58 + 1.25 = 8.53]")
