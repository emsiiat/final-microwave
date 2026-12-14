"""Check every number of 04d (matching networks) and the Smith-chart tables of chua-de/HK241-C3,
HK242-C3, HK231-C3, HK243-C3. Every design is verified forward: the reflection the transistor sees through
the designed network must equal the target, and GT with both networks must equal the maximum."""
from amp import *
from smith import single_stub, open_stub_len, short_stub_len, wtg, loc, zin
from snet import smatrix


def pt(label, v, reading="z"):
    """Coordinate-table row: label value (z or y), |Gamma| and WTG of its paper location."""
    g = loc(v)
    print(f"    {label:34s} {reading} = {cf(v)}  |G| = {abs(g):.4f}  WTG = {wtg(g):.4f}")


def stub_design(S, Gt, name, kind="open", Z0=50):
    """Conjugate method: virtual load Gt* (Gt = GMS or GML) matched to the centre with line + shunt stub.
    The line touches the transistor, the stub sits at the 50-ohm end."""
    Gv = np.conj(Gt)
    zv, yv = zn(Gv), yn(Gv)
    print(f"  [{name}] target the transistor must see: {pol(Gt)} ; virtual load = target* = {pol(Gv)}")
    pt("1. virtual load z", zv)
    pt("2. virtual load y", yv, "y")
    sols = single_stub(yv)
    for k, s in enumerate(sols, 1):
        L = open_stub_len(s["bs"]) if kind == "open" else short_stub_len(s["bs"])
        Gseen = gamma_seen_stub(s["bs"], s["d"])
        print(f"    sol{k}: d = {s['d']:.4f} lambda -> y = {cf(s['yd'])} (WTG {wtg(s['loc']):.4f}) ; b_stub = {s['bs']:+.4f} "
              f"(stub target WTG {wtg(loc(1j*s['bs'])):.4f}) ; {kind} stub = {L:.4f} lambda ; "
              f"forward check: transistor sees {pol(Gseen)} {'OK' if abs(Gseen-Gt) < 1e-6 else 'FAIL'}")
        s["L"] = L
    return sols


def amp_design(S, name, f=None, pick=(None, None)):
    GMS, GML, _ = scm(S)
    print(f"\n=== {name} ===")
    print(f"  GMS = {pol(GMS)} ; GML = {pol(GML)} ; GTmax = {dB(gtmax(S)):.3f} dB")
    si = stub_design(S, GMS, "Net_G (input)")
    so = stub_design(S, GML, "Net_D (output)")
    for ki in range(2):
        for ko in range(2):
            GS = gamma_seen_stub(si[ki]["bs"], si[ki]["d"])
            GL = gamma_seen_stub(so[ko]["bs"], so[ko]["d"])
            if (ki, ko) == (1, 1) or pick == (ki, ko):
                print(f"    GT with input sol{ki+1}, output sol{ko+1} = {dB(GT(S, GS, GL)):.3f} dB")
    return si, so


# ================================================================ bai mau: Review Question 3 (c)
print("=== Review Q3 (c): Net_G lumped (3 GHz), Net_D line + open stub ===")
Sq3 = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
GMS, GML, _ = scm(Sq3)
f = 3e9
zv = zn(np.conj(GMS))
print(f"  Net_G virtual load = GMS* = {pol(np.conj(GMS))}")
pt("1. virtual load z (transistor input)", zv)
pt("   same point read as y", 1 / zv, "y")
print(f"    r = {zv.real:.4f} (<1) ; g = {(1/zv).real:.4f} (>1) -> only the Gamma type: series next to the gate, shunt at the source")
for s in lnet(zv):
    if s["kind"] != "Gamma":
        continue
    ser = lc(x=s["x1"], f=f)
    sh = lc(b=s["b2"], f=f)
    Gs = gamma_seen_lnet(s)
    print(f"    X = {s['X']:+.4f}: series x1 = X - x = {s['x1']:+.4f} ({s['x1']*50:+.2f} ohm -> {lc_str(ser)}) ;"
          f" shunt b2 = X/r = {s['b2']:+.4f} ({s['b2']/50*1e3:+.3f} mS -> {lc_str(sh)})")
    pt("    2. after series element", s["mid"])
    pt("       same point read as y", 1 / s["mid"], "y")
    print(f"       forward check: gate sees {pol(Gs)} ({'OK' if abs(Gs-GMS) < 1e-9 else 'FAIL'})")
so = stub_design(Sq3, GML, "Net_D (output)")
print("  forward view of Net_D sol2 (start at the 50-ohm load, stub, then line toward the drain):")
s2 = so[1]
pt("    a. 50-ohm load", 1 + 0j, "y")
pt("    b. after stub", 1 + 1j * s2["bs"], "y")
yend = zin(1 + 1j * s2["bs"], s2["d"])
pt("    c. after line d (= GML read as y)", yend, "y")
print(f"       GML read as y = {cf(yn(GML))} ; check {'OK' if abs(yend-yn(GML)) < 1e-9 else 'FAIL'}")
# GT of the complete design: lumped sol A + stub sol2
sA = [s for s in lnet(zv) if s["kind"] == "Gamma"][0]
GSd = gamma_seen_lnet(sA)
GLd = gamma_seen_stub(s2["bs"], s2["d"])
print(f"  complete amplifier (Net_G sol A + Net_D sol2): GT = {dB(GT(Sq3, GSd, GLd)):.3f} dB (GTmax {dB(gtmax(Sq3)):.3f} dB)")
print("  extra: Net_G with line + open stub instead of L, C:")
stub_design(Sq3, GMS, "Net_G stub version")
print("  extra: Net_D with L, C instead of stub:")
zo = zn(np.conj(GML))
for s in lnet(zo):
    if s["kind"] == "Gamma":
        print(f"    Gamma type: series {lc_str(lc(x=s['x1'], f=f))} next to the drain, shunt {lc_str(lc(b=s['b2'], f=f))} at the load")
    else:
        print(f"    reversed type: shunt {lc_str(lc(b=s['b2'], f=f))} next to the drain, series {lc_str(lc(x=s['x1'], f=f))} at the load")

# ================================================================ exams: HK241, HK242, HK221 (part c)
amp_design((P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3)), "HK241 C3 (c), 3 GHz", pick=(0, 1))
amp_design((P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)), "HK242 C3 (c), 5 GHz", pick=(0, 1))
amp_design((P(0.425, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6)), "HK221 C3, 4 GHz", pick=(0, 1))

# ================================================================ HK243 C3 (d): short stubs, unilateral
print("\n=== HK243 C3 (d): short-circuited stubs ===")
els = [("Z", 1, 3, 10), ("Z", 3, 0, -20j), ("G", 4, 0, 3, 0, 0.5), ("Z", 4, 0, 80), ("Z", 4, 2, 20j)]
Sm = smatrix(els, [1, 2])
S = (Sm[0, 0], Sm[0, 1], Sm[1, 0], Sm[1, 1])
si = []
for name, Gt in (("input: transistor must see S11*", np.conj(S[0])), ("output: transistor must see S22*", np.conj(S[3]))):
    sols = stub_design(S, Gt, name, kind="short")
    si.append(sols)
GS = gamma_seen_stub(si[0][0]["bs"], si[0][0]["d"])
GL = gamma_seen_stub(si[1][0]["bs"], si[1][0]["d"])
print(f"  GT with input sol1 + output sol1 = {dB(GT(S, GS, GL)):.3f} dB (GTUmax {dB(gtumax(S)):.3f} dB)")
print(f"  note: input virtual load y = {cf(yn(S[0]))} already on g = 1 -> stub right at the gate (d = 0)")

# ================================================================ HK231 C3 (b): general (forward) method
print("\n=== HK231 C3 (b): 25-ohm source -> GS = 0.25/-120 ; ZL = 25 + j25 -> GL = Gout* ===")
S = (P(0.72, -116), P(0.03, 57), P(2.6, 76), P(0.73, -54))
GS = P(0.25, -120)
GL = np.conj(gout(S, GS))
yS_t = 2 + 0j                       # 25 ohm source, normalized to 50
yL_t = 1 / ((25 + 25j) / 50)        # 1 - j1
print(f"  targets: GS = {pol(GS)} -> yS = {cf(yn(GS))} (WTG {wtg(loc(yn(GS))):.4f}) ; GL = {pol(GL)} -> yL = {cf(yn(GL))} (WTG {wtg(loc(yn(GL))):.4f})")
print(f"  terminations: 25-ohm source y = 2 (|G| = {abs(loc(2)):.4f}) ; load y = {cf(yL_t)} (|G| = {abs(loc(yL_t)):.4f}, WTG {wtg(loc(yL_t)):.4f})")
print(f"  INPUT, stub at the source then line: {len(stub_then_line(yS_t, GS))} solutions (|GS| = 0.25 < 1/3: impossible)")
ins = line_then_stub(yS_t, GS)
print(f"  INPUT, line at the source then stub at the gate: {len(ins)} solutions")
for k, s in enumerate(ins, 1):
    yfin = s["y1"] + 1j * s["b_stub"]
    print(f"    sol{k}: line d = {s['d']:.4f} -> y1 = {cf(s['y1'])} (WTG {wtg(loc(s['y1'])):.4f}) ; stub b = {s['b_stub']:+.4f}"
          f" open {open_stub_len(s['b_stub']):.4f} (short {short_stub_len(s['b_stub']):.4f}) ; end y = {cf(yfin)}"
          f" {'OK' if abs(yfin-yn(GS)) < 1e-6 else 'FAIL'}")
outs = stub_then_line(yL_t, GL)
print(f"  OUTPUT, stub at the load then line: {len(outs)} solutions")
for k, s in enumerate(outs, 1):
    print(f"    sol{k}: stub b = {s['b_stub']:+.4f} open {open_stub_len(s['b_stub']):.4f} -> y1 = {cf(s['y1'])} (WTG {wtg(loc(s['y1'])):.4f})"
          f" ; line d = {s['d']:.4f} -> y = {cf(s['check'])} {'OK' if abs(s['check']-yn(GL)) < 1e-6 else 'FAIL'}")
print(f"  OUTPUT, line at the load then stub at the drain: {len(line_then_stub(yL_t, GL))} solutions"
      f" (g target {yn(GL).real:.4f}; g on |G| = {abs(loc(yL_t)):.4f} circle ranges {(1-abs(loc(yL_t)))/(1+abs(loc(yL_t))):.4f}..{(1+abs(loc(yL_t)))/(1-abs(loc(yL_t))):.4f})")
s_in, s_out = ins[0], outs[0]
yS_end = zin(yS_t, s_in["d"]) + 1j * s_in["b_stub"]
yL_end = zin(yL_t + 1j * s_out["b_stub"], s_out["d"])
GSd, GLd = (1 - yS_end) / (1 + yS_end), (1 - yL_end) / (1 + yL_end)
print(f"  complete amplifier (input sol1, output sol1): transistor sees GS = {pol(GSd)}, GL = {pol(GLd)} -> GT = {dB(GT(S, GSd, GLd)):.3f} dB")

# ================================================================ Pozar 12.3 (thay Hieu Example 1, slide chung Example 4)
S = (P(0.72, -116), P(0.03, 57), P(2.60, 76), P(0.73, -54))
amp_design(S, "Pozar Ex 12.3 (4 GHz): stubs [Pozar: input 0.120 line + 0.206 stub ; output 0.206 + 0.206]", pick=(1, 1))
GMS, GML, _ = scm(S)
print("  lumped Gamma type at 4 GHz [slide chung tr. PDF 38: 1.63 nH, 2.54 pF ; 4.19 nH, 1.32 pF]:")
for nm, Gt in (("input", GMS), ("output", GML)):
    s = [q for q in lnet(zn(np.conj(Gt))) if q["kind"] == "Gamma"][0]
    print(f"    {nm}: series {lc_str(lc(x=s['x1'], f=4e9))} next to the transistor, shunt {lc_str(lc(b=s['b2'], f=4e9))} at the 50-ohm end")
print("  same with the slide's rounded |G| = 0.87 (slide chung tr. PDF 38 writes 0.87/-123 and 0.87/-61):")
for nm, Gt in (("input", P(0.87, 123)), ("output", P(0.87, 61))):
    s = [q for q in lnet(zn(np.conj(Gt))) if q["kind"] == "Gamma"][0]
    print(f"    {nm}: series {lc_str(lc(x=s['x1'], f=4e9))}, shunt {lc_str(lc(b=s['b2'], f=4e9))}")

# ================================================================ HK211 C3 (c): antenna 50 + j50 ohm, Net_G with L, C ; Net_D line + short stub
print("\n=== HK211 C3 (c), 5.5 GHz: antenna ZAnt = 50 + j50 ohm -> Net_G (L, C) ; Ro = 50 ohm -> Net_D (line + short stub) ===")
S = (P(0.424, -154.2), P(0.112, 25.2), P(3.910, 28.2), P(0.239, -91.6))
GMS, GML, _ = scm(S)
f = 5.5e9
zA = (50 + 50j) / 50
zMS = zn(GMS)
yMS = 1 / zMS
print(f"  GMS = {pol(GMS)} -> zMS = {cf(zMS)} (gate must see) ; yMS = {cf(yMS)} ; GML = {pol(GML)}")
pt("1. antenna z", zA)
pt("   same point read as y", 1 / zA, "y")
ya = 1 / zA
ga, ba = ya.real, ya.imag
# topology T2 (series at the antenna, shunt at the gate) needs Re(1/(1 + jX)) = gMS > 1: impossible
print(f"  series at antenna + shunt at gate: needs g = {yMS.real:.4f} on the circle of 1/(1 + jX), whose g <= 1 -> impossible")
print("  shunt at antenna + series at gate (move on g = 0.5, then on r = rMS):")
for sg in (+1, -1):
    B = sg * np.sqrt(ga / zMS.real - ga ** 2)
    b1 = B - ba
    y1 = ga + 1j * B
    z1 = 1 / y1
    x2 = zMS.imag - z1.imag
    zg = z1 + 1j * x2
    Gseen = (zg - 1) / (zg + 1)
    print(f"    B = {B:+.4f}: shunt b1 = {b1:+.4f} ({lc_str(lc(b=b1, f=f))}) at the antenna ; series x2 = {x2:+.4f} ({x2*50:+.2f} ohm, {lc_str(lc(x=x2, f=f))}) at the gate")
    pt("      2. after shunt (y)", y1, "y")
    pt("         same point read as z", z1)
    pt("      3. after series = zMS", zg)
    print(f"      forward check: gate sees {pol(Gseen)} {'OK' if abs(Gseen - GMS) < 1e-9 else 'FAIL'}")
so = stub_design(S, GML, "Net_D (output, short stub)", kind="short")
for k, s in enumerate(so, 1):
    GLd = gamma_seen_stub(s["bs"], s["d"])
    print(f"    GT with the lumped Net_G and Net_D sol{k} = {dB(GT(S, GMS, GLd)):.3f} dB (GTmax {dB(gtmax(S)):.3f} dB)")
