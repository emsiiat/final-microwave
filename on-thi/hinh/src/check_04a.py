"""Check every number of 04a (gains, Gin/Gout, powers) and the gain parts of chua-de/HK24x-C3."""
from amp import *
from snet import smatrix

# ---------------------------------------------------------------- bai mau: Review Question 5 (b), (c)
print("=== Review Q5 (b), (c): 4 GHz FET, ZS = 50, ZL = 100 + j50 ===")
S = (P(0.60, -130), P(0.08, 30), P(3.20, 45), P(0.45, -75))
s11, s12, s21, s22 = S
print(" ", row(S))
ZL = 100 + 50j
GL = gamma(ZL)
print(f"  (b) GL = (ZL-50)/(ZL+50) = {cf(GL)} = {pol(GL)}")
num = s12 * s21 * GL
den = 1 - s22 * GL
print(f"      S12*S21 = {pol(s12*s21)}; S12*S21*GL = {pol(num)}")
print(f"      S22*GL = {pol(s22*GL)} = {cf(s22*GL)}; 1 - S22*GL = {cf(den)} = {pol(den)}")
print(f"      ratio = {pol(num/den)} = {cf(num/den)}; S11 = {cf(s11)}")
Gi = gin(S, GL)
print(f"      Gin = {cf(Gi)} = {pol(Gi)}  -> Zin = {cf(zof(Gi), 2)} ohm (S11 alone: {pol(s11)})")
gt = GT(S, 0, GL)
gtu = GTU(S, 0, GL)
Gs_, G0_, Gl_ = gain_parts(S, 0, GL)
print(f"  (c) GS-factor = {Gs_:.4f} ; G0 = |S21|^2 = {G0_:.4f} ({dB(G0_):.3f} dB) ; "
      f"GL-factor = (1-|GL|^2)/|1-S22 GL|^2 = {1-abs(GL)**2:.4f}/{abs(den)**2:.4f} = {Gl_:.4f} ({dB(Gl_):.3f} dB)")
print(f"      GT = {gt:.4f} = {dB(gt):.3f} dB ; GTU (same GS, GL) = {gtu:.4f} = {dB(gtu):.3f} dB")
print(f"      GP = {GP(S, GL):.4f} = {dB(GP(S, GL)):.3f} dB ; 1-|Gin|^2 = {1-abs(Gi)**2:.4f}")
print(f"      compare: GL = S22* -> GT = {dB(GT(S, 0, np.conj(s22))):.3f} dB ; GTUmax = {dB(gtumax(S)):.3f} dB ; GTmax = {dB(gtmax(S)):.3f} dB")
print("  bien the ZS = 25 ohm (same ZL):")
GS = gamma(25)
print(f"      GS = {GS:.4f}; |1-GS*Gin|^2 = {abs(1-GS*Gi)**2:.4f} ; |1-GS*S11|^2 = {abs(1-GS*s11)**2:.4f} ; 1-|GS|^2 = {1-abs(GS)**2:.4f}")
print(f"      GT = {GT(S, GS, GL):.4f} = {dB(GT(S, GS, GL)):.3f} dB ; GTU = {GTU(S, GS, GL):.4f} = {dB(GTU(S, GS, GL)):.3f} dB ;"
      f" diff {dB(GT(S, GS, GL)) - dB(GTU(S, GS, GL)):+.3f} dB")
print(f"      GS-factor exact = {(1-abs(GS)**2)/abs(1-GS*Gi)**2:.4f} ; unilateral = {(1-abs(GS)**2)/abs(1-GS*s11)**2:.4f}")

# ---------------------------------------------------------------- HK241 / HK242 / HK221 part (b): GT with 50/50
print("\n=== GT with 50-ohm source and load = |S21|^2 ===")
rows = {"HK241 row 3 (3 GHz)": P(3.736, 22.7), "HK242 row 1 (5 GHz)": P(3.998, 33.9),
        "HK221 row 2 (4 GHz)": P(3.910, 28.2), "Review Q3 (3 GHz)": P(3.850, 31.5)}
for k, v in rows.items():
    print(f"  {k}: |S21| = {abs(v):.3f} -> GT = {abs(v)**2:.4f} = {dB(abs(v)**2):.3f} dB")

# ---------------------------------------------------------------- HK243 C3 (b): S from the small-signal model
print("\n=== HK243 C3 (b): model ri 10, Ci -j20, gm 0.5 S, ro 80, Lo j20 ===")
els = [("Z", 1, 3, 10), ("Z", 3, 0, -20j), ("G", 4, 0, 3, 0, 0.5), ("Z", 4, 0, 80), ("Z", 4, 2, 20j)]
Sm = smatrix(els, [1, 2])
S = (Sm[0, 0], Sm[0, 1], Sm[1, 0], Sm[1, 1])
print(" ", row(S), f"(|S12| = {abs(S[1]):.1e})")
G0 = abs(S[2]) ** 2
pa = pavs(1.0, 50)
print(f"  GT(50/50) = |S21|^2 = {G0:.4f} = {dB(G0):.3f} dB")
print(f"  Pavs (1 V peak, 50 ohm) = {pa*1e3:.3f} mW ({dBm(pa):.3f} dBm) ; PL = {G0*pa*1e3:.2f} mW ({dBm(G0*pa):.3f} dBm)")
print(f"  Pin = Pavs(1-|S11|^2) = {pa*(1-abs(S[0])**2)*1e3:.4f} mW")

# ---------------------------------------------------------------- Pozar Ex 12.1 = slide chung Example 1 (tr. 21)
print("\n=== Pozar Ex 12.1 / slide chung Example 1: ZS = 25, ZL = 40 ===")
S = (P(0.38, -158), P(0.11, 54), P(3.5, 80), P(0.4, -43))
GS, GL = gamma(25), gamma(40)
print(f"  GS = {GS:.4f}, GL = {GL:.4f}; Gin = {pol(gin(S, GL))}; Gout = {pol(gout(S, GS))}")
print(f"  G = GP = {GP(S, GL):.3f} ({dB(GP(S, GL)):.2f} dB) ; GA = {GA(S, GS):.3f} ({dB(GA(S, GS)):.2f} dB) ; "
      f"GT = {GT(S, GS, GL):.3f} ({dB(GT(S, GS, GL)):.2f} dB)   [Pozar 13.1, 19.8, 12.6 ; slide in 6.53, 27.52, 12.36]")

# ---------------------------------------------------------------- HK2 2020-2021 C3 (a)
print("\n=== HK2 2020-2021 C3 (a): GaN 10 GHz, 50-ohm source 10 mV peak, ZL = 20 - j30 ===")
S = (P(0.6, 150), P(0.05, 50), P(4.5, 60), P(0.4, 60))
GL = gamma(20 - 30j)
gt = GT(S, 0, GL)
pa = pavs(0.01, 50)
print(f"  GL = {pol(GL)} ; Gin = {pol(gin(S, GL))} ; GT = {gt:.4f} = {dB(gt):.3f} dB")
print(f"  Pavs = {pa*1e9:.1f} nW ({dBm(pa):.2f} dBm) ; PL = {gt*pa*1e6:.3f} uW ({dBm(gt*pa):.2f} dBm)")

# ---------------------------------------------------------------- HK191 C3 (a)
print("\n=== HK191 C3 (a): SiGe 6 GHz, 4 V peak, 50/50 ===")
S = (P(0.7, -72), P(0.08, 54), P(4, 130), P(0.75, -45))
pa = pavs(4, 50)
pin = pa * (1 - abs(S[0]) ** 2)
pl = abs(S[2]) ** 2 * pa
print(f"  Pavs = {pa*1e3:.1f} mW ({dBm(pa):.2f} dBm) ; Pin = {pin*1e3:.1f} mW ({dBm(pin):.2f} dBm) ; PL = {pl*1e3:.0f} mW ({dBm(pl):.2f} dBm)")

# ---------------------------------------------------------------- Pozar Problems 12.1-12.3 (slide chung tr. PDF 39 "Exercise: Pozar 12.1-12.4")
print("\n=== Pozar Problem 12.1: 50-ohm source, matched 3 dB attenuator, 50-ohm load ===")
a = 10 ** (-3 / 20)                    # matched 3 dB attenuator: S11 = S22 = 0, S21 = S12 = 10^(-3/20)
S = (0j, a + 0j, a + 0j, 0j)
for name, ZS, ZL in (("(a) ZS = ZL = 50", 50, 50), ("(b) ZL = 25", 50, 25), ("(c) ZS = 25 (ZL back to 50)", 25, 50),
                     ("(b)+(c) ZS = ZL = 25", 25, 25)):
    GS_, GL_ = gamma(ZS), gamma(ZL)
    print(f"  {name}: GS = {GS_:+.4f} GL = {GL_:+.4f} ; Gin = {cf(gin(S, GL_))} Gout = {cf(gout(S, GS_))} ;"
          f" G(P) = {GP(S, GL_):.4f} ({dB(GP(S, GL_)):.2f} dB) ; GA = {GA(S, GS_):.4f} ({dB(GA(S, GS_)):.2f} dB) ;"
          f" GT = {GT(S, GS_, GL_):.4f} ({dB(GT(S, GS_, GL_)):.2f} dB)")

print("\n=== Pozar Problem 12.2: BFP640F SiGe HBT, 1 GHz ===")
S = (P(0.91, -44), P(0.06, 68), P(3.92, 149), P(0.93, -17))
s11, s12, s21, s22 = S
print(f"  (a) ZS = ZL = 50: G(P) = |S21|^2/(1-|S11|^2) = {GP(S, 0):.2f} ({dB(GP(S, 0)):.2f} dB) ;"
      f" GA = |S21|^2/(1-|S22|^2) = {GA(S, 0):.2f} ({dB(GA(S, 0)):.2f} dB) ; GT = |S21|^2 = {GT(S, 0, 0):.2f} ({dB(GT(S, 0, 0)):.2f} dB)")
gm = gtumax(S)
print(f"  (b) unilateral: GP max at GL = S22* (any GS), GA max at GS = S11* (any GL), GT max at both:"
      f" all equal |S21|^2/((1-|S11|^2)(1-|S22|^2)) = {gm:.1f} ({dB(gm):.2f} dB)")
print(f"      ZS = {cf(zof(np.conj(s11)), 2)} ohm ; ZL = {cf(zof(np.conj(s22)), 2)} ohm")
print(f"      reality check with S12: K = {kfac(S):.4f}, |Delta| = {abs(delta(S)):.4f} ; Gin(GL = S22*) = {pol(gin(S, np.conj(s22)))} ;"
      f" Gout(GS = S11*) = {pol(gout(S, np.conj(s11)))} ; U = {unilateral_U(S):.3f}")

print("\n=== Pozar Problem 12.3: GaAs HBT, Vs = 2 V peak, ZS = 25, ZL = 100 ===")
S = (P(0.61, -170), P(0.06, 70), P(2.3, 80), P(0.72, -25))
GS_, GL_ = gamma(25), gamma(100)
gi, go = gin(S, GL_), gout(S, GS_)
print(f"  GS = {GS_:+.4f} ; GL = {GL_:+.4f} ; Gin = {pol(gin(S, GL_))} ; Gout = {pol(gout(S, GS_))} ; K = {kfac(S):.4f} |Delta| = {abs(delta(S)):.4f}")
print(f"  G(P) = {GP(S, GL_):.4f} ({dB(GP(S, GL_)):.2f} dB) ; GA = {GA(S, GS_):.4f} ({dB(GA(S, GS_)):.2f} dB) ;"
      f" GT = {GT(S, GS_, GL_):.4f} ({dB(GT(S, GS_, GL_)):.2f} dB) ; GTU = {GTU(S, GS_, GL_):.4f} ({dB(GTU(S, GS_, GL_)):.2f} dB)")
pa = pavs(2, 25)
print(f"  Pavs = 2^2/(8*25) = {pa*1e3:.1f} mW ({dBm(pa):.2f} dBm) ; PL = GT*Pavs = {GT(S, GS_, GL_)*pa*1e3:.2f} mW ({dBm(GT(S, GS_, GL_)*pa):.2f} dBm)")
print(f"  pieces: 1-|GS|^2 = {1-abs(GS_)**2:.4f} ; 1-|GL|^2 = {1-abs(GL_)**2:.4f} ; |1-GS Gin|^2 = {abs(1-GS_*gi)**2:.4f} ;"
      f" |1-S22 GL|^2 = {abs(1-S[3]*GL_)**2:.4f} ; 1-|Gin|^2 = {1-abs(gi)**2:.4f} ; |1-S11 GS|^2 = {abs(1-S[0]*GS_)**2:.4f} ; 1-|Gout|^2 = {1-abs(go)**2:.4f}")
