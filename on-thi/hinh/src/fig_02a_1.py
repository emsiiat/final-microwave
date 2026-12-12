import numpy as np, matplotlib.pyplot as plt
from smithplot import *
from smith import wtg as WTG

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
fig, axs = plt.subplots(1, 2, figsize=(14.2, 7.6))

# (a) anatomy
ax = axs[0]
base(ax, wtg_ring=False, title="(a) Đọc giấy Smith: mỗi điểm là một Γ, cũng là một z")
# highlight r=1 circle and x=+1 arc
ax.add_patch(plt.Circle((0.5, 0), 0.5, fill=False, lw=1.8, ec=AQUA, zorder=4))
rr = np.concatenate([np.linspace(0, 1, 300), np.geomspace(1, 400, 400)])
v = rr + 1j*1; G = (v-1)/(v+1); ax.plot(G.real, G.imag, color=INK, lw=1.8, zorder=4)
ax.text(0.66, -0.6, "vòng r = 1\n(mọi z = 1 + jx)", color=INK, fontsize=9, ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=AQUA))
ax.text(0.25, 0.83, "cung x = +1\n(mọi z = r + j1)", color=INK, fontsize=9, ha="center",
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=INK))
p = loc(1+1j); pt(ax, p, "z = 1 + j1", dx=0.05, dy=0.02)
pt(ax, 0j, "tâm: z = 1, Γ = 0\n(phối hợp)", dx=-0.05, dy=-0.07, ha="right", va="top")
pt(ax, -1+0j, "z = 0\nΓ = −1\n(ngắn mạch)", dx=0.04, dy=0.05, ha="left")
pt(ax, 1+0j, "z = ∞\nΓ = +1\n(hở mạch)", dx=-0.04, dy=-0.06, ha="right", va="top")
pt(ax, 1j, "z = +j1 (Γ = j)", dx=-0.05, dy=-0.03, ha="right", va="top")
pt(ax, -1j, "z = −j1 (Γ = −j)", dx=0.0, dy=-0.07, ha="center", va="top")
ax.text(-0.62, 0.52, "nửa trên: x > 0\n(tính CẢM)", fontsize=10, color=INK, ha="center")
ax.text(-0.62, -0.58, "nửa dưới: x < 0\n(tính DUNG)", fontsize=10, color=INK, ha="center")
ax.text(0, -1.17, "Vòng r: tâm (r/(1+r); 0), bán kính 1/(1+r). Cung x: tâm (1; 1/x), bán kính 1/|x|.",
        fontsize=8.5, color=INK2, ha="center")

# (b) moving on the line
ax = axs[1]
base(ax, wtg_ring=True, title="(b) Đi dọc dây: quay quanh tâm, |Γ| không đổi")
zL = 1+1j; gL = loc(zL)
circle_swr(ax, abs(gL))
ray(ax, gL)
g8 = arc_rot(ax, gL, 0.125, color=BLUE)
g4 = arc_rot(ax, g8, 0.125, color=BLUE)
jump(ax, gL, g4)
pt(ax, gL, f"zL = 1 + j1\nWTG {vn(WTG(gL),3)}", dx=0.05, dy=0.03)
pt(ax, g8, "sau λ/8 (quay 90°):\nz = " + cvn((1+g8)/(1-g8), 2) + f"\nWTG {vn(WTG(g8),3)}", dx=0.06, dy=-0.02, va="top")
pt(ax, g4, "sau λ/4 (quay 180°):\nz = " + cvn((1+g4)/(1-g4), 2) + f"\nWTG {vn(WTG(g4),3)}" + "\n= 1/zL = yL", dx=-0.06, dy=-0.03, ha="right", va="top")
ray(ax, g8); ray(ax, g4)
ax.text(-0.02, -1.2, "Về nguồn = theo chiều kim đồng hồ, cộng d vào thang WTG. λ/2 = đúng 1 vòng (360°).",
        fontsize=8.5, color=INK2, ha="center")
legend(ax, [("rot", "đi dọc dây về nguồn"), ("swr", "vòng |Γ| = hằng (vòng SWR)"),
            ("jump", "đối xứng qua tâm: z ↔ y")], loc="upper left", bbox=(-0.05, 1.0))
fig.tight_layout()
save(fig, OUT + "smith-0-doc-giay.png")
print("gL", gL, "g8 z", (1+g8)/(1-g8), "g4 z", (1+g4)/(1-g4), "WTG", WTG(gL), WTG(g8), WTG(g4))
