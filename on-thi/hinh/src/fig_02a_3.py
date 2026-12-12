import numpy as np, matplotlib.pyplot as plt
from smithplot import *
from smith import wtg as WTG, val, rot

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"

# ---------- figure A: Ex2.1 + HK243 C1(c)
fig, axs = plt.subplots(1, 2, figsize=(14.2, 7.6))
ax = axs[0]; base(ax, title="Ex2.1: chấm Γ, đọc z")
pts = [("a", 0.5+0j, (0.03, 0.04, "left", "bottom")),
       ("b", 0.5*np.exp(1j*np.radians(60)), (0.04, 0.02, "left", "bottom")),
       ("c", -1+0j, (0.04, 0.04, "left", "bottom")),
       ("d", 0.3*np.exp(-1j*np.radians(30)), (0.03, -0.04, "left", "top")),
       ("e", 0j, (-0.04, 0.04, "right", "bottom")),
       ("f", 1j, (0.04, -0.04, "left", "top"))]
labs = {"a": "3", "b": "1 + j1,15", "c": "0 (ngắn mạch)", "d": "1,60 − j0,53", "e": "1 (tâm)", "f": "+j1 (r = 0)"}
for name, g, (dx, dy, ha, va) in pts:
    pt(ax, g, f"({name}) z = {labs[name]}", dx=dx, dy=dy, ha=ha, va=va)
    if abs(g) > 1e-9: ray(ax, g)
ax = axs[1]; base(ax, title="HK243 C1(c): ZL = 25 Ω, dây 1,35λ")
gL = loc(0.5+0j); rho = abs(gL)
circle_swr(ax, rho)
gin = arc_rot(ax, gL, 0.35, color=BLUE)
pt(ax, gL, "tải: z = 0,5\n= nút (Vmin)\nWTG 0", dx=-0.04, dy=0.05, ha="right")
pt(ax, rho+0j, "bụng (Vmax)\nz = 2 = VSWR", dx=0.04, dy=0.04)
pt(ax, gin, "đầu vào\nWTG 0,35", dx=0.03, dy=-0.05, va="top")
ax.text(0, -1.17, "1,35λ = 2 vòng đủ (1λ) + 0,35λ (thêm 252°). Mỗi vòng qua 1 bụng và 1 nút.",
        fontsize=8.5, color=INK2, ha="center")
ax.text(0.0, 0.47, "bụng: d = 0,25λ; 0,75λ; 1,25λ\nnút: d = 0 (tải); 0,5λ; 1,0λ",
        fontsize=9, color=INK, ha="center", bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=GRID))
legend(ax, [("rot", "phần lẻ 0,35λ (sau 2 vòng đủ)"), ("swr", "vòng SWR: |Γ| = 1/3")],
       loc="upper left", bbox=(-0.05, 1.0))
fig.tight_layout(); save(fig, OUT + "smith-1-tl-ex21-hk243.png")

# ---------- figure B: Exercise 3 + Exercise 9
fig, axs = plt.subplots(1, 2, figsize=(14.2, 7.6))
ax = axs[0]; base(ax, title="Exercise 3: ZL = 150 + j75 Ω, Z0 = 75 Ω, d = 0,05λ")
zL = 2+1j; gL = loc(zL); circle_swr(ax, abs(gL)); ray(ax, gL)
gd = arc_rot(ax, gL, 0.05); ray(ax, gd)
pt(ax, gL, f"zL = 2 + j1\nWTG {vn(WTG(gL),3)}", dx=0.04, dy=0.03)
pt(ax, gd, "z(d) = " + cvn(val(gd),2) + f"\nWTG {vn(WTG(gd),3)}", dx=0.04, dy=-0.05, va="top")
pt(ax, -abs(gL)+0j, "Vmin (WTG 0,5)", dx=-0.04, dy=0.04, ha="right")
legend(ax, [("rot", "đi 0,05λ về nguồn (quay 36°)"), ("swr", "vòng SWR: |Γ| = 0,447")],
       loc="upper left", bbox=(-0.05, 1.0))
ax = axs[1]; base(ax, title="Exercise 9: biết Zin, đi NGƯỢC về tải")
zi = 1.5-0.7j; gi = loc(zi); circle_swr(ax, abs(gi)); ray(ax, gi)
dl = (15/(3e8/(220e6*np.sqrt(2.3)))) % 0.5
gl = arc_rot(ax, gi, dl, ccw=True); ray(ax, gl)
jump(ax, gl); ray(ax, -gl)
pt(ax, gi, f"zin = 1,5 − j0,7\nWTG {vn(WTG(gi),3)}", dx=0.04, dy=-0.04, va="top")
pt(ax, gl, "zL = " + cvn(val(gl),2) + f"\nWTG {vn(WTG(gl),3)}", dx=0.04, dy=0.03)
pt(ax, -gl, "yL = " + cvn(1/val(gl),2) + f"\nWTG {vn(WTG(-gl),3)}", dx=-0.04, dy=-0.04, ha="right", va="top")
legend(ax, [("rot", f"đi {vn(dl,3)}λ về TẢI (ngược chiều kim đồng hồ)"), ("swr", "vòng SWR: |Γ| = 0,331"),
            ("jump", "đối xứng qua tâm: zL → yL")], loc="upper left", bbox=(-0.05, 1.0))
fig.tight_layout(); save(fig, OUT + "smith-1-tl-ex3-ex9.png")

# ---------- figure C: Example 11 (shunt R at 0.3 lambda)
fig, ax = plt.subplots(figsize=(8.2, 8.4))
base(ax, title="Example 11: R = 30 Ω rẽ nhánh cách tải 0,3λ, tổng 0,6λ")
zL = 1+0.5j; gL = loc(zL); ray(ax, gL); circle_swr(ax, abs(gL))
gA = arc_rot(ax, gL, 0.3)
jump(ax, gA); gyA = -gA
yA = val(gyA); yB = yA + 50/30
gyB = arc_im(ax, yA.imag, yA.real, yB.real, color=ORANGE)
jump(ax, gyB); gzB = -gyB; circle_swr(ax, abs(gzB))
gin = arc_rot(ax, gzB, 0.3); ray(ax, gin)
pt(ax, gL, f"① zL = 1 + j0,5\nWTG {vn(WTG(gL),3)}", dx=-0.03, dy=0.04, ha="right")
pt(ax, gA, "② zA = " + cvn(val(gA),2) + f"\nWTG {vn(WTG(gA),3)}", dx=-0.04, dy=-0.03, ha="right", va="top")
pt(ax, gyA, "③ yA = " + cvn(yA,2), dx=0.03, dy=0.03)
pt(ax, gyB, "④ yB = yA + 1,67\n= " + cvn(yB,2), dx=0.03, dy=-0.03, va="top")
pt(ax, gzB, "⑤ zB = " + cvn(1/yB,2) + f"\nWTG {vn(WTG(gzB),3)}", dx=0.03, dy=0.05)
pt(ax, gin, "⑥ zin = " + cvn(val(gin),2) + f"\nWTG {vn(WTG(gin),3)}", dx=0.04, dy=-0.04, va="top")
legend(ax, [("rot", "đi 0,3λ về nguồn"), ("shunt", "cộng g = 50/30 = 1,67 (R song song)"),
            ("jump", "z ↔ y qua tâm"), ("swr", "vòng SWR trước/sau khi có R")],
       loc="lower left", bbox=(-0.04, -0.1))
fig.tight_layout(); save(fig, OUT + "smith-1-tl-ex11.png")
