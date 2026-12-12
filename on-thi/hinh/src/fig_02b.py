"""Figures for 02b (L networks). All values recomputed here and printed."""
import numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import Circle
from smithplot import *

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"


def mirror_circle(ax, label=None, lab_xy=None):
    """Circle through centre tangent at the left end: y-points whose z lies on r=1
    (or z-points whose y lies on g=1)."""
    circle_aux(ax, (-0.5, 0), 0.5, label, lab_xy)


def inv_gamma(zL):
    """Shunt next to load, series toward source. Returns list of (b2, yt, zt, x1)."""
    yL = 1 / zL
    g, bL = yL.real, yL.imag
    out = []
    for s in (+1, -1):
        B = s * np.sqrt(g * (1 - g))
        yt = g + 1j * B
        out.append((B - bL, yt, 1 / yt, B / g))
    return out


def gamma(zL):
    """Series next to load, shunt toward source. Returns list of (x1, zt, yt, b2)."""
    r, xL = zL.real, zL.imag
    out = []
    for s in (+1, -1):
        X = s * np.sqrt(r * (1 - r))
        zt = r + 1j * X
        out.append((X - xL, zt, 1 / zt, X / r))
    return out


# ---------------------------------------------------------------- figure 0: rules
fig, axs = plt.subplots(1, 3, figsize=(15.6, 5.6))
ax = axs[0]
base(ax, wtg_ring=False, title="(a) Nối tiếp: cộng jx vào z\n→ đi trên vòng r (đọc nhãn z)")
z0 = 0.5 + 0.3j
arc_re(ax, 0.5, 0.3, 1.3, color=AQUA)
arc_re(ax, 0.5, 0.3, -0.7, color=AQUA)
pt(ax, loc(z0), "z = 0,5 + j0,3", dx=-0.05, dy=0.0, ha="right", va="center")
pt(ax, loc(0.5 + 1.3j), "thêm L nối tiếp:\nx tăng, chiều kim đồng hồ", dx=-0.13, dy=0.05, ha="right")
pt(ax, loc(0.5 - 0.7j), "thêm C nối tiếp:\nx giảm, ngược chiều", dx=-0.13, dy=-0.05, ha="right", va="top")

ax = axs[1]
base(ax, wtg_ring=False, title="(b) Song song: cộng jb vào y\n→ đi trên vòng g (đọc nhãn y)")
arc_re(ax, 0.5, 0.3, 1.3, color=ORANGE)
arc_re(ax, 0.5, 0.3, -0.7, color=ORANGE)
pt(ax, loc(z0), "y = 0,5 + j0,3", dx=-0.05, dy=0.0, ha="right", va="center")
pt(ax, loc(0.5 + 1.3j), "thêm C song song:\nb tăng, chiều kim đồng hồ", dx=-0.13, dy=0.05, ha="right")
pt(ax, loc(0.5 - 0.7j), "thêm L song song:\nb giảm, ngược chiều", dx=-0.13, dy=-0.05, ha="right", va="top")
ax.text(0, -1.17, "Đọc nhãn y thì nửa trên là b > 0 (dung)", ha="center", fontsize=9, color=INK2)

ax = axs[2]
base(ax, wtg_ring=False, labels=False, title="(c) Tải nằm đâu thì dùng kiểu nào\n(điểm z của tải)")
ax.add_patch(Circle((0.5, 0), 0.5, fc="#ececec", ec=INK2, lw=1.0, hatch="////", zorder=1.5))
ax.add_patch(Circle((-0.5, 0), 0.5, fc="#ececec", ec=INK2, lw=1.0, hatch="\\\\\\\\", zorder=1.5))
box = dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.95)
ax.text(0.5, 0.2, "r > 1\nchỉ dùng ⅂\n(song song sát tải)", ha="center", va="center", fontsize=9, bbox=box, zorder=9)
ax.text(-0.5, 0.2, "g > 1\nchỉ dùng Γ\n(nối tiếp sát tải)", ha="center", va="center", fontsize=9, bbox=box, zorder=9)
ax.text(0, 0.8, "ngoài hai vòng:\ndùng được cả hai kiểu", ha="center", va="center", fontsize=9, bbox=box, zorder=9)
pt(ax, loc(1.5 + 0j), "75 Ω (Bài 3)", dx=0.0, dy=-0.07, ha="center", va="top")
pt(ax, loc(0.2 - 0.8j), "10 − j40 Ω\n(bài mẫu)", dx=0.05, dy=-0.02, ha="left", va="top")
fig.tight_layout()
save(fig, OUT + "mangL-0-quy-tac.png")

# ---------------------------------------------------------------- figure 1: worked example
print("\n=== Bai mau: ZL = 10 - j40, Z0 = 50, w = 1e9, shunt at load (inverted Gamma) ===")
zL = 0.2 - 0.8j
yL = 1 / zL
w, Z0 = 1e9, 50
sols = inv_gamma(zL)
print("zL", zL, "yL", yL)
fig, axs = plt.subplots(1, 2, figsize=(12.4, 6.4))
for k, (ax, (b2, yt, zt, x1)) in enumerate(zip(axs, sols)):
    e2 = f"C {b2 / Z0 / w * 1e12:.1f} pF" if b2 > 0 else f"L {1 / (w * abs(b2) / Z0) * 1e9:.1f} nH"
    e1 = f"L {x1 * Z0 / w * 1e9:.1f} nH" if x1 > 0 else f"C {1 / (w * abs(x1) * Z0) * 1e12:.1f} pF"
    print(f" sol{k+1}: b2={b2:+.4f} ({e2}) yt={yt:.4f} zt={zt:.4f} x1={x1:+.4f} ({e1})")
    base(ax, wtg_ring=False, title=f"Nghiệm {k+1}: song song {e2.split()[0]}, nối tiếp {e1.split()[0]}")
    mirror_circle(ax)
    gL, gy = loc(zL), loc(yL)
    jump(ax, gL, gy)
    arc_re(ax, yL.real, yL.imag, yt.imag, color=ORANGE)
    jump(ax, loc(yt), loc(zt))
    arc_re(ax, 1.0, zt.imag, 0.0, color=AQUA)
    pt(ax, gL, "① zL = 0,2 − j0,8", dx=0.05, dy=-0.03, va="top")
    pt(ax, gy, "② yL = " + cvn(yL, 3), dx=0.05, dy=0.02)
    if k == 0:
        pt(ax, loc(yt), "③ yt = " + cvn(yt, 3), dx=-0.04, dy=0.05, ha="right")
        pt(ax, loc(zt), "④ zt = " + cvn(zt, 3), dx=0.05, dy=-0.02, va="top")
    else:
        pt(ax, loc(yt), "③ yt = " + cvn(yt, 3), dx=-0.04, dy=-0.05, ha="right", va="top")
        pt(ax, loc(zt), "④ zt = " + cvn(zt, 3), dx=0.05, dy=0.03)
    pt(ax, 0j, "⑤ tâm", dx=0.04, dy=-0.05, va="top")
    legend(ax, [("shunt", f"song song: $b_2$ = {vn(b2, 3)} → {e2.replace('.', ',')}"),
                ("series", f"nối tiếp: $x_1$ = {vn(x1, 3)} → {e1.replace('.', ',')}"),
                ("jump", "z ↔ y: đối xứng qua tâm"), ("aux", "vòng ảnh của r = 1")],
           loc="lower left", bbox=(-0.03, -0.13), fs=9)
    zin = 1 / (yL + 1j * b2) + 1j * x1
    print("   check zin =", np.round(zin, 6))
fig.tight_layout()
save(fig, OUT + "mangL-1-bai-mau.png")

# ---------------------------------------------------------------- figure 2: exercises 1, 2 (Gamma type)
fig, axs = plt.subplots(1, 2, figsize=(12.4, 6.4))
for ax, (zL, Rname, ttl) in zip(axs, [(0.2 - 0.8j, "10 − j40", "Bài 1: kiểu Γ, ZL = 10 − j40 Ω"),
                                      (0.8 + 0.8j, "40 + j40", "Bài 2: kiểu Γ, ZL = 40 + j40 Ω")]):
    print(f"\n=== {ttl} ===")
    base(ax, wtg_ring=False, title=ttl)
    mirror_circle(ax)
    gL = loc(zL)
    sols = sorted(gamma(zL), key=lambda s: abs(s[0]))
    for tag, (x1, zt, yt, b2) in zip("ab", sols):
        print(f" sol{tag}: x1={x1:+.4f} zt={zt:.4f} yt={yt:.4f} b2={b2:+.4f}")
        zin = 1 / (1 / (zL + 1j * x1) + 1j * b2)
        print("   check zin =", np.round(zin, 6))
    # draw the longer series arc first so both arrowheads stay visible
    order = sorted(zip("ab", sols), key=lambda s: -abs(s[1][0]))
    for tag, (x1, zt, yt, b2) in order:
        arc_re(ax, zL.real, zL.imag, zt.imag, color=AQUA)
    for tag, (x1, zt, yt, b2) in zip("ab", sols):
        jump(ax, loc(zt), loc(yt))
        arc_re(ax, 1.0, yt.imag, 0.0, color=ORANGE)
    pt(ax, gL, f"① zL = {cvn(zL, 1)}", dx=0.05, dy=-0.03 if zL.imag < 0 else 0.03,
       va="top" if zL.imag < 0 else "bottom")
    for tag, (x1, zt, yt, b2) in zip("ab", sols):
        up_z = zt.imag > 0
        pt(ax, loc(zt), f"②{tag} zt = {cvn(zt, 1)}", dx=-0.04, dy=0.04 if up_z else -0.04,
           ha="right", va="bottom" if up_z else "top")
        up_y = yt.imag > 0
        pt(ax, loc(yt), f"③{tag} yt = {cvn(yt, 1)}", dx=0.04, dy=0.04 if up_y else -0.04,
           va="bottom" if up_y else "top")
    pt(ax, 0j, "④ tâm", dx=0.04, dy=-0.04, va="top")
    legend(ax, [("series", "nối tiếp: đi trên vòng r của tải"), ("shunt", "song song: đi trên vòng g = 1"),
                ("jump", "z ↔ y: đối xứng qua tâm"), ("aux", "vòng ảnh (các z có g = 1)")],
           loc="lower left", bbox=(-0.03, -0.13), fs=9)
fig.tight_layout()
save(fig, OUT + "mangL-2-tl-12.png")

# ---------------------------------------------------------------- figure 3: exercises 3, 4
fig, axs = plt.subplots(1, 2, figsize=(12.4, 6.4))
ax = axs[0]
print("\n=== Bai 3: ZA = 75, Z0 = 50, 3 GHz, shunt at load ===")
zL = 1.5 + 0j; yL = 1 / zL; w = 2 * np.pi * 3e9; Z0 = 50
base(ax, wtg_ring=False, title="Bài 3: ZA = 75 Ω, Z0 = 50 Ω (song song sát tải)")
mirror_circle(ax)
jump(ax, loc(zL), loc(yL))
pt(ax, loc(zL), "① zA = 1,5", dx=0.03, dy=-0.04, va="top")
pt(ax, loc(yL), "② yA = 0,667", dx=-0.04, dy=-0.04, ha="right", va="top")
for tag, (b2, yt, zt, x1) in zip("ab", inv_gamma(zL)):
    e2 = f"C {b2 / Z0 / w * 1e12:.3f} pF" if b2 > 0 else f"L {1 / (w * abs(b2) / Z0) * 1e9:.3f} nH"
    e1 = f"L {x1 * Z0 / w * 1e9:.3f} nH" if x1 > 0 else f"C {1 / (w * abs(x1) * Z0) * 1e12:.3f} pF"
    print(f" sol{tag}: b2={b2:+.4f} ({e2}) yt={yt:.4f} zt={zt:.4f} x1={x1:+.4f} ({e1})")
    print("   check zin =", np.round(1 / (yL + 1j * b2) + 1j * x1, 6))
    arc_re(ax, yL.real, 0.0, yt.imag, color=ORANGE)
    jump(ax, loc(yt), loc(zt))
    arc_re(ax, 1.0, zt.imag, 0.0, color=AQUA)
    up = yt.imag > 0
    pt(ax, loc(yt), f"③{tag} yt = {cvn(yt, 3)}", dx=-0.04, dy=0.05 if up else -0.05, ha="right",
       va="bottom" if up else "top")
    pt(ax, loc(zt), f"④{tag} zt = {cvn(zt, 3)}", dx=0.05, dy=-0.04 if not up else 0.04,
       va="top" if up else "bottom")
pt(ax, 0j, "⑤ tâm", dx=0.03, dy=0.05)
legend(ax, [("shunt", "song song sát tải: vòng g = 0,667"), ("series", "nối tiếp: vòng r = 1"),
            ("jump", "z ↔ y: đối xứng qua tâm"), ("aux", "vòng ảnh của r = 1")],
       loc="lower left", bbox=(-0.03, -0.13), fs=9)

ax = axs[1]
print("\n=== Bai 4: Zs = 15 + j30, line 75 matched, 2.4 GHz: source must see Zs* ===")
w = 2 * np.pi * 2.4e9; Z0 = 75
zs = (15 + 30j) / Z0; tgt = np.conj(zs)
base(ax, wtg_ring=False, title="Bài 4: từ phía dây (z = 1) tới đích zs* = 0,2 − j0,4")
# solution A: shunt C at the source terminals
yA = 1 + 2j
arc_re(ax, 1.0, 0.0, yA.imag, color=ORANGE)
jump(ax, loc(yA), loc(1 / yA))
# solution B: shunt L at the line side, then series C toward the source
yB = 1 - 2j
arc_re(ax, 1.0, 0.0, yB.imag, color=ORANGE)
jump(ax, loc(yB), loc(1 / yB))
arc_re(ax, 0.2, 0.4, -0.4, color=AQUA)
print(" A: shunt b=+2 -> y", yA, "-> z", 1 / yA, " C =", 2 / Z0 / w * 1e12, "pF")
print(" B: shunt b=-2 -> y", yB, "-> z", 1 / yB, " L =", 1 / (w * 2 / Z0) * 1e9, "nH; series x=-0.8 C =",
      1 / (w * 0.8 * Z0) * 1e12, "pF ->", 1 / yB - 0.8j)
pt(ax, 0j, "① dây: z = y = 1", dx=0.04, dy=-0.04, va="top")
pt(ax, loc(yA), "②A y = 1 + j2", dx=0.04, dy=0.04)
pt(ax, loc(yB), "②B y = 1 − j2", dx=0.04, dy=-0.04, va="top")
pt(ax, loc(1 / yB), "③B z = 0,2 + j0,4 (= zs)", dx=-0.04, dy=0.05, ha="right")
pt(ax, loc(tgt), "đích zs* = 0,2 − j0,4\n(③A, ④B)", dx=-0.04, dy=-0.05, ha="right", va="top", bold=True)
legend(ax, [("shunt", "song song: vòng g = 1"), ("series", "nối tiếp: vòng r = 0,2"),
            ("jump", "z ↔ y: đối xứng qua tâm")], loc="lower left", bbox=(-0.03, -0.11), fs=9)
fig.tight_layout()
save(fig, OUT + "mangL-3-tl-34.png")

# power numbers for Bai 4
Vs, Zs = 5.0, 15 + 30j
P0 = 0.5 * abs(Vs / (Zs + 75)) ** 2 * 75
Pm = Vs ** 2 / (8 * Zs.real)
print(f" P no match = {P0:.5f} W = {10 * np.log10(P0 / 1e-3):.2f} dBm; Pmax = {Pm:.5f} W = {10 * np.log10(Pm / 1e-3):.2f} dBm")
