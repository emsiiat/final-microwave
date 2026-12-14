"""Check every number of 04b (stability: K-Delta, mu, stability circles)."""
from amp import *


def full(S, name):
    s11, s12, s21, s22 = S
    D = delta(S)
    K = kfac(S)
    print(f"  {name}: |S11|^2={abs(s11)**2:.4f} |S22|^2={abs(s22)**2:.4f} |S12S21|={abs(s12*s21):.4f}"
          f" Delta={cf(D)} |Delta|={abs(D):.4f} |Delta|^2={abs(D)**2:.4f} K={K:.4f} mu={mu(S):.4f} mu'={mu2(S):.4f}"
          f" -> {'on dinh vo dieu kien' if (K > 1 and abs(D) < 1) else 'co the mat on dinh'}")
    return K, D


# ---------------------------------------------------------------- bai mau: Review Question 5 (a)
print("=== Review Q5 (a) ===")
S = (P(0.60, -130), P(0.08, 30), P(3.20, 45), P(0.45, -75))
s11, s12, s21, s22 = S
print(f"  S11*S22 = {pol(s11*s22)} = {cf(s11*s22)} ; S12*S21 = {pol(s12*s21)} = {cf(s12*s21)}")
K, D = full(S, "Q5")
print(f"  K numerator 1 - 0.36 - 0.2025 + |D|^2 = {1-abs(s11)**2-abs(s22)**2+abs(D)**2:.4f} ; denominator 2|S12S21| = {2*abs(s12*s21):.4f}")
CL, RL, CS, RS = stab_circles(S)
print(f"  load circle CL = {pol(CL)} RL = {RL:.4f} (|CL|-RL = {abs(CL)-RL:.4f}) ; source circle CS = {pol(CS)} RS = {RS:.4f} (|CS|-RS = {abs(CS)-RS:.4f})")
print(f"  mu numerator 1-|S11|^2 = {1-abs(s11)**2:.4f}; |S22 - D S11*| = {abs(s22-D*np.conj(s11)):.4f}")

# ---------------------------------------------------------------- exam rows
print("\n=== exam rows ===")
data = {"Review Q3 3 GHz": (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5)),
        "HK241 row3": (P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3)),
        "HK242 row1": (P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)),
        "HK221 row2": (P(0.425, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)),
        "HK231 (Pozar 4 GHz)": (P(0.72, -116), P(0.03, 57), P(2.6, 76), P(0.73, -54)),
        "HK2 2020-21 GaN": (P(0.6, 150), P(0.05, 50), P(4.5, 60), P(0.4, 60))}
for k, S in data.items():
    full(S, k)

# ---------------------------------------------------------------- Pozar 12.3 = thay Hieu Example 1 (tr. 69)
print("\n=== Pozar Ex 12.3 / thay Hieu Example 1: 3, 4, 5 GHz ===")
for f, S in {3: (P(0.80, -89), P(0.03, 56), P(2.86, 99), P(0.76, -41)),
             4: (P(0.72, -116), P(0.03, 57), P(2.60, 76), P(0.73, -54)),
             5: (P(0.66, -142), P(0.03, 62), P(2.39, 54), P(0.72, -68))}.items():
    full(S, f"{f} GHz")

# ---------------------------------------------------------------- Pozar 12.2 = slide chung Example 2 (tr. 29-30)
print("\n=== Pozar Ex 12.2 / slide chung Example 2 (GaN HEMT 1.9 GHz) ===")
S = (P(0.869, -159), P(0.031, -9), P(4.250, 61), P(0.507, -117))
full(S, "Ex 12.2")
CL, RL, CS, RS = stab_circles(S)
print(f"  CL = {pol(CL)} RL = {RL:.4f} ; CS = {pol(CS)} RS = {RS:.4f}   [Pozar 1.59/132, 0.915 ; 1.09/162, 0.205]")
print(f"  |CL| - RL = {abs(CL)-RL:.4f} (circle cuts the chart) ; |CS| - RS = {abs(CS)-RS:.4f}")
print(f"  centre of chart (GL=0) is {'inside' if abs(CL) < RL else 'outside'} the load circle; |S11| < 1 so GL = 0 is stable")

# ---------------------------------------------------------------- thay Hieu Example 3.0 BFG505W (tr. 38-39)
print("\n=== thay Hieu Example 3.0 BFG505W (table: K 0.41/0.60/0.81/1.02, |D| 0.69/0.56/0.45/0.37) ===")
for f, S in {500: (P(0.70, -57), P(0.04, 47), P(10.5, 136), P(0.79, -33)),
             750: (P(0.56, -78), P(0.05, 33), P(8.6, 122), P(0.66, -42)),
             1000: (P(0.46, -97), P(0.06, 22), P(7.1, 112), P(0.57, -48)),
             1250: (P(0.38, -115), P(0.06, 14), P(6.0, 104), P(0.50, -52))}.items():
    K = kfac(S); D = delta(S)
    print(f"  {f} MHz: K = {K:.3f} |Delta| = {abs(D):.3f} ; |S11|^2 - |D|^2 = {abs(S[0])**2-abs(D)**2:+.4f} (small -> circles very sensitive)")

# ---------------------------------------------------------------- bien the: HK191 C3 (b)
print("\n=== HK191 C3 (SiGe 6 GHz) ===")
S = (P(0.7, -72), P(0.08, 54), P(4, 130), P(0.75, -45))
full(S, "HK191")
CL, RL, CS, RS = stab_circles(S)
print(f"  CL = {pol(CL)} RL = {RL:.4f} ; CS = {pol(CS)} RS = {RS:.4f}")
GS = P(0.65, 60)
Go = gout(S, GS)
GL = np.conj(Go)
Gi = gin(S, GL)
print(f"  (b) GS = {pol(GS)} ; Gout = {pol(Go)} ; GL = Gout* = {pol(GL)} ; Gin(GL) = {pol(Gi)}  (|Gin| > 1 ?) {abs(Gi) > 1}")
print(f"      |GL - CL| = {abs(GL-CL):.4f} vs RL = {RL:.4f} ; centre GL=0: |0 - CL| = {abs(CL):.4f} -> centre {'inside' if abs(CL) < RL else 'outside'}")
print(f"      |GS - CS| = {abs(GS-CS):.4f} vs RS = {RS:.4f}  (GS stable? |Gout| = {abs(Go):.4f})")
ZS = zof(GS); Zi = zof(Gi)
print(f"      ZS = {cf(ZS, 2)} ; Zin = {cf(Zi, 2)} ; ZS + Zin = {cf(ZS+Zi, 2)} ; |GS*Gin| = {abs(GS*Gi):.4f}")
ga = GA(S, GS)
pa = pavs(4, 50)
print(f"      naive GA(GS) = {ga:.3f} = {dB(ga):.2f} dB ; PL = {ga*pa:.3f} W = {dB(ga*pa):.2f} dBW ; GT(fn) = {dB(GT(S, GS, GL)):.2f} dB")
for gl in (0.5 * GL / abs(GL), 0.0):
    print(f"      try GL = {pol(gl)}: Gin = {pol(gin(S, gl))} ; GT = {dB(GT(S, GS, gl)):.2f} dB")

# ---------------------------------------------------------------- bounce picture numbers (figure kd-1)
print("\n=== bounce picture: amplitude after n round trips ===")
for loop in (0.8, 1.25):
    print(f"  |GS*Gin| = {loop}: " + ", ".join(f"{loop**n:.2f}" for n in range(6)))

# ---------------------------------------------------------------- Pozar Problem 12.4 (slide chung tr. PDF 39 exercise)
print("\n=== Pozar Problem 12.4: SiGe HBT 2 GHz ===")
S = (P(0.880, -115), P(0.029, 31), P(9.40, 110), P(0.328, -67))
full(S, "P12.4")
CL, RL, CS, RS = stab_circles(S)
print(f"  load (GL plane) circle CL = {pol(CL)} RL = {RL:.4f} ; |CL| - RL = {abs(CL)-RL:.4f} ; centre {'inside' if abs(CL) < RL else 'outside'}")
print(f"  source (GS plane) circle CS = {pol(CS)} RS = {RS:.4f} ; |CS| - RS = {abs(CS)-RS:.4f} ; centre {'inside' if abs(CS) < RS else 'outside'}")
print(f"  |S11|^2 - |D|^2 = {abs(S[0])**2-abs(delta(S))**2:+.4f} ; |S22|^2 - |D|^2 = {abs(S[3])**2-abs(delta(S))**2:+.4f}")
