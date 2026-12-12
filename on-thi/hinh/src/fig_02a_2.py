import numpy as np, matplotlib.pyplot as plt
from smithplot import *
from smith import wtg as WTG, val

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
fig, ax = plt.subplots(figsize=(8.2, 8.4))
base(ax, title="Bài mẫu 02a: ZL = 25 + j50 Ω, Z0 = 50 Ω, dây 3,3λ")
zL = 0.5+1j; gL = loc(zL); rho = abs(gL)
circle_swr(ax, rho)
ray(ax, gL)
gin = arc_rot(ax, gL, 0.3, color=BLUE)
ray(ax, gin)
gmax = rho+0j; gmin = -rho+0j
jump(ax, gin)
gy = -gin; ray(ax, gy)
pt(ax, gL, f"① zL = 0,5 + j1\nWTG {vn(WTG(gL),3)}", dx=0.04, dy=0.04)
pt(ax, gmax, f"② Vmax: z = {vn(1/(1-rho)*(1+rho),2)}\n= VSWR (WTG 0,25)", dx=0.03, dy=-0.05, va="top")
pt(ax, gmin, f"③ Vmin: z = {vn((1-rho)/(1+rho),2)}\n(WTG 0,5)", dx=-0.04, dy=0.04, ha="right")
pt(ax, gin, "④ zin = " + cvn(val(gin),2) + f"\nWTG {vn(WTG(gin),3)}", dx=-0.04, dy=-0.04, ha="right", va="top")
pt(ax, gy, "⑤ yin = " + cvn(1/val(gin),2) + f"\nWTG {vn(WTG(gy),3)}", dx=0.04, dy=0.03)
# arc annotations
a = np.radians(30); ax.text(0.73*np.cos(a)+0.02, 0.73*np.sin(a), "dmax =\n0,115λ", fontsize=8.5, color=INK, ha="left")
a = np.radians(-60); ax.text(0.71*np.cos(a)+0.03, 0.71*np.sin(a)-0.02, "quay 216°\n(3,3λ ≡ 0,3λ)", fontsize=8.5, color=INK, ha="left", va="top")
legend(ax, [("rot", "đi 0,3λ về nguồn (theo chiều kim đồng hồ)"), ("swr", "vòng SWR: |Γ| = 0,62"),
            ("jump", "đối xứng qua tâm: zin → yin")], loc="lower left", bbox=(-0.04, -0.08))
fig.tight_layout()
save(fig, OUT + "smith-1-bai-mau.png")
