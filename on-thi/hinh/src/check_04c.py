"""Check every number of 04c (maximum gain: simultaneous conjugate match, unilateral case, GS fixed)."""
from amp import *
from snet import smatrix


def scm_report(S, name, detail=False):
    s11, s12, s21, s22 = S
    print(f"\n=== {name} ===")
    print(" ", row(S))
    K, D = stab_report(S)
    GMS, GML, d = scm(S)
    if detail:
        print(f"  D*S22^* = {cf(d['D']*np.conj(s22))} ; C1 = S11 - D S22^* = {cf(d['C1'])} = {pol(d['C1'])}")
        print(f"  D*S11^* = {cf(d['D']*np.conj(s11))} ; C2 = S22 - D S11^* = {cf(d['C2'])} = {pol(d['C2'])}")
        print(f"  B1 = 1 + |S11|^2 - |S22|^2 - |D|^2 = {d['B1']:.4f} ; B1^2 - 4|C1|^2 = {d['disc1']:.4f} ; sqrt = {np.sqrt(d['disc1']):.4f}")
        print(f"  B2 = 1 + |S22|^2 - |S11|^2 - |D|^2 = {d['B2']:.4f} ; B2^2 - 4|C2|^2 = {d['disc2']:.4f} ; sqrt = {np.sqrt(d['disc2']):.4f}")
        print(f"  |GMS| = (B1 - sqrt)/(2|C1|) = {(d['B1']-np.sqrt(d['disc1']))/(2*abs(d['C1'])):.4f} ; angle = -angle(C1) = {-np.degrees(np.angle(d['C1'])):.2f}")
        print(f"  |GML| = (B2 - sqrt)/(2|C2|) = {(d['B2']-np.sqrt(d['disc2']))/(2*abs(d['C2'])):.4f} ; angle = -angle(C2) = {-np.degrees(np.angle(d['C2'])):.2f}")
    else:
        print(f"  B1 = {d['B1']:.4f} C1 = {pol(d['C1'])} ; B2 = {d['B2']:.4f} C2 = {pol(d['C2'])}")
    print(f"  GMS = {pol(GMS)} = {cf(GMS)} -> ZS = {cf(zof(GMS), 2)} ohm")
    print(f"  GML = {pol(GML)} = {cf(GML)} -> ZL = {cf(zof(GML), 2)} ohm")
    print(f"  check Gin(GML) = {pol(gin(S, GML))} vs GMS* = {pol(np.conj(GMS))} ; Gout(GMS) = {pol(gout(S, GMS))} vs GML* = {pol(np.conj(GML))}")
    print(f"  transistor Zin = ZS* = {cf(np.conj(zof(GMS)), 2)} ; Zout = ZL* = {cf(np.conj(zof(GML)), 2)}")
    Gs = 1 / (1 - abs(GMS) ** 2)
    G0 = abs(s21) ** 2
    Gl = (1 - abs(GML) ** 2) / abs(1 - s22 * GML) ** 2
    print(f"  GS = 1/(1-|GMS|^2) = {Gs:.4f} ({dB(Gs):.3f} dB) ; G0 = {G0:.4f} ({dB(G0):.3f} dB) ; "
          f"GL = (1-|GML|^2)/|1-S22 GML|^2 = {Gl:.4f} ({dB(Gl):.3f} dB)")
    print(f"  GTmax = {Gs*G0*Gl:.4f} = {dB(Gs*G0*Gl):.3f} dB ; formula |S21|/|S12|(K - sqrt(K^2-1)) = {gtmax(S):.4f} = {dB(gtmax(S)):.3f} dB")
    print(f"  GMSG = |S21|/|S12| = {gmsg(S):.3f} = {dB(gmsg(S)):.3f} dB ; GT(50/50) = {dB(G0):.3f} dB ; gain from matching = {dB(gtmax(S))-dB(G0):.3f} dB")
    U = unilateral_U(S)
    print(f"  U = {U:.4f} -> GT/GTU in [{dB(1/(1+U)**2):+.3f}, {dB(1/(1-U)**2):+.3f}] dB ; GTUmax = {dB(gtumax(S)):.3f} dB ;"
          f" true GT with S11*, S22* = {dB(GT(S, np.conj(s11), np.conj(s22))):.3f} dB")
    return GMS, GML


# ---------------------------------------------------------------- bai mau: Review Question 3 (b)
Sq3 = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
scm_report(Sq3, "Review Q3 (b): 3 GHz MOSFET", detail=True)

# ---------------------------------------------------------------- exam rows (part c, first half)
scm_report((P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3)), "HK241 C3 (c) row 3", detail=True)
scm_report((P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)), "HK242 C3 (c) row 1", detail=True)
scm_report((P(0.425, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)), "HK221 C3 row 2")

# ---------------------------------------------------------------- Pozar 12.3 / thay Hieu Example 1
scm_report((P(0.72, -116), P(0.03, 57), P(2.60, 76), P(0.73, -54)),
           "Pozar Ex 12.3 / thay Hieu Example 1 (4 GHz) [GMS 0.872/123.4, GML 0.876/61.0, 6.20+8.30+2.22 = 16.7 dB]")

# ---------------------------------------------------------------- HK211 official answer
scm_report((P(0.424, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)),
           "HK211 (5.5 GHz) [dap an: GMS 0.7351/165.6558, GML 0.6545/121.0881]")

# ---------------------------------------------------------------- bien the: Review Q5 data
scm_report((P(0.60, -130), P(0.08, 30), P(3.20, 45), P(0.45, -75)), "bien the: Review Q5 data")

# ---------------------------------------------------------------- GS fixed: HK231 C3 (a)
print("\n=== HK231 C3 (a): GS fixed = 0.25/-120, source 25 ohm 100 mV peak ===")
S = (P(0.72, -116), P(0.03, 57), P(2.6, 76), P(0.73, -54))
s11, s12, s21, s22 = S
GS = P(0.25, -120)
print(f"  GS = {cf(GS)} ; S11*GS = {pol(s11*GS)} = {cf(s11*GS)} ; 1 - S11 GS = {cf(1-s11*GS)} = {pol(1-s11*GS)}")
print(f"  S12 S21 GS = {pol(s12*s21*GS)} ; ratio = {pol(s12*s21*GS/(1-s11*GS))} = {cf(s12*s21*GS/(1-s11*GS))} ; S22 = {cf(s22)}")
Go = gout(S, GS)
GL = np.conj(Go)
print(f"  Gout = {cf(Go)} = {pol(Go)} -> GL = Gout* = {pol(GL)} -> ZL needed = {cf(zof(GL), 2)} ohm ; ZS seen = {cf(zof(GS), 2)} ohm")
ga = GA(S, GS)
print(f"  GT = GA(GS) = |S21|^2 (1-|GS|^2) / (|1-S11 GS|^2 (1-|Gout|^2)) = {abs(s21)**2:.2f}*{1-abs(GS)**2:.4f}/({abs(1-s11*GS)**2:.4f}*{1-abs(Go)**2:.4f})"
      f" = {ga:.4f} = {dB(ga):.3f} dB ; check GT() = {dB(GT(S, GS, GL)):.3f} dB")
pa = pavs(0.1, 25)
print(f"  Pavs = 0.1^2/(8*25) = {pa*1e6:.1f} uW ({dBm(pa):.2f} dBm) ; PL = {ga*pa*1e6:.1f} uW ({dBm(ga*pa):.2f} dBm)")
print(f"  compare SCM GTmax = {dB(gtmax(S)):.2f} dB ; no matching (25 ohm, 25+j25 direct): GT = {dB(GT(S, gamma(25), gamma(25+25j))):.3f} dB,"
      f" PL = {dBm(GT(S, gamma(25), gamma(25+25j))*pa):.2f} dBm")
print(f"  Gin with this GL = {pol(gin(S, GL))} (not GS*: input not conjugate matched, mismatch factor "
      f"{(1-abs(GS)**2)*(1-abs(gin(S, GL))**2)/abs(1-GS*gin(S, GL))**2:.4f})")

# ---------------------------------------------------------------- unilateral: HK243 C3 (c)
print("\n=== HK243 C3 (c): unilateral (S12 = 0) ===")
els = [("Z", 1, 3, 10), ("Z", 3, 0, -20j), ("G", 4, 0, 3, 0, 0.5), ("Z", 4, 0, 80), ("Z", 4, 2, 20j)]
Sm = smatrix(els, [1, 2])
S = (Sm[0, 0], Sm[0, 1], Sm[1, 0], Sm[1, 1])
s11, s12, s21, s22 = S
gsm = 1 / (1 - abs(s11) ** 2)
glm = 1 / (1 - abs(s22) ** 2)
print(f"  |S11|^2 = {abs(s11)**2:.4f} -> GS,max = {gsm:.4f} ({dB(gsm):.3f} dB) ; |S22|^2 = {abs(s22)**2:.4f} -> GL,max = {glm:.4f} ({dB(glm):.3f} dB)")
print(f"  G0 = {abs(s21)**2:.4f} ({dB(abs(s21)**2):.3f} dB) -> GTUmax = {gtumax(S):.4f} = {dB(gtumax(S)):.3f} dB")
pa = pavs(1.0, 50)
print(f"  PL max = {gtumax(S)*pa*1e3:.1f} mW ({dBm(gtumax(S)*pa):.2f} dBm)")
print(f"  GS = S11* = {pol(np.conj(s11))} -> ZS = {cf(zof(np.conj(s11)), 2)} ; GL = S22* = {pol(np.conj(s22))} -> ZL = {cf(zof(np.conj(s22)), 2)}")
print(f"  transistor Zin = {cf(zof(s11), 2)} (= 10 - j20 from the model) ; Zout = {cf(zof(s22), 2)} (= ro + j20 from the model)")
Iin = np.sqrt(2 * pa / 10)           # conj match: all of Pavs goes into ri = 10 ohm
Vpi = Iin * 20                        # |Vpi| = |I| * |-j20|
In = 0.5 * Vpi
print(f"  hand check PL max: |I_in| = sqrt(2 Pavs/10) = {Iin*1e3:.2f} mA ; |Vpi| = {Vpi:.4f} V ; |gm Vpi| = {In*1e3:.1f} mA ;"
      f" Norton available power |gm Vpi|^2 * 80/8 = {In**2*80/8*1e3:.1f} mW")

# ---------------------------------------------------------------- HK2 2020-2021 C3 (b), (c)
print("\n=== HK2 2020-2021 C3 (b), (c) ===")
S = (P(0.6, 150), P(0.05, 50), P(4.5, 60), P(0.4, 60))
s11, s12, s21, s22 = S
GS = P(0.5, -120)
Go = gout(S, GS)
GL = np.conj(Go)
print(f"  (b) Gout = {pol(Go)} -> GL = {pol(GL)} -> ZL = {cf(zof(GL), 2)} ohm ; GT = GA = {GA(S, GS):.3f} = {dB(GA(S, GS)):.3f} dB")
print(f"  (c) GS = S11* = {pol(np.conj(s11))} -> ZS = {cf(zof(np.conj(s11)), 2)} ; GL = S22* = {pol(np.conj(s22))} -> ZL = {cf(zof(np.conj(s22)), 2)} ;"
      f" GTUmax = {dB(gtumax(S)):.3f} dB (true GT {dB(GT(S, np.conj(s11), np.conj(s22))):.3f} dB, SCM {dB(gtmax(S)):.3f} dB)")
