"""Net_G of the HK241 transistor (3 GHz row) built from L, C instead of line + stub.
Taught in chat (B7, 21/12) as the method for HK253 C3(c) without giving away HK253's own numbers.
Every number is recomputed here. Output: hinh/kd-5-netG-LC.png"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from smithplot import base, arc_re, jump, circle_aux, pt, save, loc, vn, AQUA, ORANGE, INK, INK2
from amp import P, scm, lnet, lc

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
F = 3e9
S = (P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3))  # s11, s12, s21, s22
GMS, GML, _ = scm(S)
zv = (1 + np.conj(GMS)) / (1 - np.conj(GMS))
sols = lnet(zv)
assert all(q["kind"] == "Gamma" for q in sols) and len(sols) == 2      # g_v > 1: only series-next-to-load works
A = [q for q in sols if q["X"] > 0][0]
B = [q for q in sols if q["X"] < 0][0]
for q in (A, B):                                                       # forward check from the 50-ohm source
    y = 1 + 1j * q["b2"]
    zG = 1 / y + 1j * q["x1"]
    assert abs((zG - 1) / (zG + 1) - GMS) < 1e-9
    q["ser"], q["sh"] = lc(x=q["x1"], f=F), lc(b=q["b2"], f=F)


def cz(c, n=3):
    c = complex(c)
    return f"{vn(c.real, n)} {'+' if c.imag >= 0 else '−'} j{vn(abs(c.imag), n)}"


def part(t):
    kind, v = t
    return f"{kind} = {vn(v * 1e9, 2)} nH" if kind == "L" else f"{kind} = {vn(v * 1e12, 2)} pF"


def note(ax, g, text, dx, dy, ha="left", va="center", color=INK):
    ax.text(g.real + dx, g.imag + dy, text, fontsize=9.2, color=color, ha=ha, va=va,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92), zorder=9)


fig, axs = plt.subplots(1, 2, figsize=(15.5, 7.6), gridspec_kw=dict(width_ratios=[1, 1.05]))
fig.suptitle("Net_G bằng L, C cho transistor HK241 ở 3 GHz (đích ΓMS = 0,758∠175,9°)", fontsize=13.5,
             fontweight="bold", y=0.995)

ax = axs[0]
base(ax, title="Quỹ đạo trên giấy Smith (cách tải ảo)")
circle_aux(ax, (-0.5, 0), 0.5, label="vòng ảnh của g = 1", lab_xy=(-0.5, 0.56))
gz, gm, gy = loc(zv), loc(A["mid"]), loc(1 / A["mid"])
arc_re(ax, zv.real, zv.imag, A["mid"].imag, color=AQUA)
jump(ax, gm, gy)
arc_re(ax, 1.0, (1 / A["mid"]).imag, 0.0, color=ORANGE)
pt(ax, gz)
note(ax, gz, f"① tải ảo z = {cz(zv)}\n(Γv = ΓMS*)", 0.05, -0.2)
pt(ax, gm)
note(ax, gm, f"② z = {cz(A['mid'])}\nx tăng {vn(A['x1'], 3)}: L nối tiếp", 0.06, 0.17)
pt(ax, gy)
note(ax, gy, f"③ y = {cz(1 / A['mid'])}", 0.05, -0.12)
pt(ax, 0j)
note(ax, 0j, f"④ tâm: b thêm +{vn(A['b2'], 3)} (C song song)", 0.04, 0.12)
gB = loc(B["mid"])
ax.plot([gB.real], [gB.imag], marker="o", ms=7, mfc="white", mec=INK2, mew=1.4, zorder=8)
note(ax, gB, f"nghiệm B: z = {cz(B['mid'])}", 0.05, -0.08, color=INK2)
ax.text(0, -1.32, "① chấm tải ảo (theo |Γ| và góc). ② đi trên vòng r = " + vn(zv.real, 3) +
        " (phần tử nối tiếp chỉ đổi x) tới vòng ảnh của g = 1.\n③ đối xứng qua tâm sang y: nằm trên vòng g = 1."
        " ④ đi trên vòng g = 1 về tâm (phần tử song song chỉ đổi b).",
        fontsize=9.2, ha="center", va="top", linespacing=1.4)

ax = axs[1]
ax.set_xlim(0, 12)
ax.set_ylim(0, 12)
ax.axis("off")
ax.set_title("Hai nghiệm, đổi ra linh kiện ở 3 GHz (ω = 2π·3·10⁹ rad/s)", pad=6)


def row(y0, q, label):
    ax.text(0.2, y0 + 1.75, label, fontsize=10.5, fontweight="bold", ha="left")
    ax.add_patch(Rectangle((0.2, y0 - 0.6), 1.5, 1.2, fc="white", ec=INK, lw=1.2))
    ax.text(0.95, y0, "Nguồn\n50 Ω", ha="center", va="center", fontsize=9.5)
    ax.plot([1.7, 9.9], [y0, y0], color=INK, lw=1.4)
    ax.plot([4.0, 4.0], [y0, y0 - 1.6], color=ORANGE, lw=4)
    ax.text(4.2, y0 - 1.0, f"song song\n{part(q['sh'])}\n(b = {vn(q['b2'], 3)})", fontsize=9.2, va="center")
    ax.plot([6.6, 8.4], [y0, y0], color=AQUA, lw=5)
    ax.text(7.5, y0 + 0.3, f"nối tiếp {part(q['ser'])}\n(x = {vn(q['x1'], 3)})", fontsize=9.2, ha="center",
            va="bottom")
    ax.add_patch(Rectangle((9.9, y0 - 0.6), 1.8, 1.2, fc="#f2f2f2", ec=INK, lw=1.2))
    ax.text(10.8, y0, "cực G", ha="center", va="center", fontsize=9.5)


row(8.6, A, "Nghiệm A (hình trái): C song song phía nguồn, L nối tiếp sát cực G")
row(3.6, B, "Nghiệm B: L song song phía nguồn, C nối tiếp sát cực G (kiêm tụ chặn DC)")
ax.text(6.0, 0.55, "Phần tử chạm tải ảo (nối tiếp) nằm sát transistor; phần tử song song ở phía 50 Ω.\n"
                   "Kiểu ngược lại (song song sát cực G) không dùng được vì g của tải ảo = "
                   + vn((1 / zv).real, 2) + " > 1.",
        fontsize=9.2, ha="center", va="center", linespacing=1.4)

fig.subplots_adjust(left=0.02, right=0.99, top=0.9, bottom=0.04, wspace=0.05)
save(fig, OUT + "kd-5-netG-LC.png")
for n, q in (("A", A), ("B", B)):
    print(n, "x1", q["x1"], "b2", q["b2"], q["ser"], q["sh"], "mid", q["mid"], "y", 1 / q["mid"])
