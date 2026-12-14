"""Figures for 04b (stability): wave bouncing between source and gate (kd-1-dao-dong.png),
stability circles of Pozar Ex 12.2 and Review Question 5 (kd-1-vong-on-dinh.png)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
import sdraw as sd
import smithplot as sp
from amp import P, stab_circles, gin

OUT = sd.OUT
RED = "#d64545"


# ---------------------------------------------------------------- bouncing waves
def ladder(ax, g_in, title, verdict):
    sd.panel(ax, (-2.6, 8.6), (-6.4, 1.7), title=title)
    xl, xr = 0.0, 6.0
    for x in (xl, xr):
        sd.wire(ax, (x, 0.9), (x, -5.4), color=sd.INK, lw=2.4)
    sd.T(ax, xl, 1.3, "phía nguồn\n" + r"$|\Gamma_S|=1$ (xấu nhất)", fs=10)
    sd.T(ax, xr, 1.3, "cực G\n" + rf"$|\Gamma_{{in}}|={g_in:.2f}$".replace(".", "{,}"), fs=10)
    a, y, dy = 1.0, 0.4, 0.95
    for k in range(6):
        right = (k % 2 == 0)
        x0, x1 = (xl, xr) if right else (xr, xl)
        col = sd.BLUE if right else sd.ORANGE
        sd.arrow(ax, (x0, y), (x1, y - dy), color=col, lw=0.8 + 2.6 * a, ms=10 + 5 * a)
        xm, ym = (x0 + x1) / 2, y - dy / 2
        sd.T(ax, xm, ym + 0.28, f"{a:.2f}".replace(".", ","), fs=10, box=True)
        if right:
            a *= g_in            # reflection at the gate
        y -= dy
    sd.T(ax, 3.0, -6.05, verdict, fs=10.5, bold=True)
    sd.T(ax, -1.5, -2.4, "thời gian\n↓", fs=9.5, color=sd.INK2)


fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.0))
ladder(axs[0], 0.8, "(a) Transistor có |Γin| < 1", "mỗi vòng đi–về nhân 0,8: sóng tắt dần")
ladder(axs[1], 1.25, "(b) Transistor có |Γin| > 1 (điện trở âm)", "mỗi vòng đi–về nhân 1,25: sóng lớn dần → dao động")
fig.tight_layout()
fig.savefig(OUT + "kd-1-dao-dong.png", dpi=130, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("saved kd-1-dao-dong.png")


# ---------------------------------------------------------------- stability circles
def shade(ax, C, R):
    unit = Circle((0, 0), 1, transform=ax.transData)
    c = Circle((C.real, C.imag), R, fc=RED, alpha=0.2, ec="none", zorder=1.6)
    ax.add_patch(c)
    c.set_clip_path(unit)
    ax.add_patch(Circle((C.real, C.imag), R, fill=False, ec=RED, lw=1.8, ls=(0, (5, 3)), zorder=4))


fig, axs = plt.subplots(1, 3, figsize=(17.4, 6.6))
# (a), (b) Pozar Ex 12.2
S = (P(0.869, -159), P(0.031, -9), P(4.250, 61), P(0.507, -117))
CL, RL, CS, RS = stab_circles(S)
ax = axs[0]
sp.base(ax, wtg_ring=False, title="(a) Pozar Ex 12.2, mặt phẳng ΓL\nvòng ổn định tải: |Γin| = 1")
shade(ax, CL, RL)
sp.pt(ax, 0j, "ΓL = 0: Γin = S11,\n|S11| = 0,869 < 1 → ổn định", dx=0.05, dy=-0.06, va="top")
ax.text(-0.55, 0.62, "vùng không ổn định\n|Γin| > 1", fontsize=9.5, color=RED, ha="center", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=9)
ax.text(0.97, -1.22, f"CL = 1,59∠132°, RL = 0,915", fontsize=9.5, ha="right", color=sp.INK2)
ax = axs[1]
sp.base(ax, wtg_ring=False, title="(b) Pozar Ex 12.2, mặt phẳng ΓS\nvòng ổn định nguồn: |Γout| = 1")
shade(ax, CS, RS)
sp.pt(ax, 0j, "ΓS = 0: Γout = S22,\n|S22| = 0,507 < 1 → ổn định", dx=0.05, dy=-0.06, va="top")
ax.annotate("vùng không ổn định\n|Γout| > 1", xy=(-0.88, 0.2), xytext=(-0.35, 0.62), fontsize=9.5, color=RED,
            ha="center", fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.2),
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=9)
ax.text(0.97, -1.22, f"CS = 1,09∠162°, RS = 0,205", fontsize=9.5, ha="right", color=sp.INK2)
# (c) Review Q5
S = (P(0.60, -130), P(0.08, 30), P(3.20, 45), P(0.45, -75))
CL, RL, CS, RS = stab_circles(S)
ax = axs[2]
sp.base(ax, wtg_ring=False, labels=False, title="(c) Review Question 5: K = 1,078, |Δ| = 0,338\nhai vòng nằm hẳn ngoài giấy Smith")
ax.set_xlim(-1.75, 1.45)
ax.set_ylim(-1.45, 1.75)
ax.add_patch(Circle((CL.real, CL.imag), RL, fill=False, ec=RED, lw=1.8, ls=(0, (5, 3)), zorder=4))
ax.add_patch(Circle((CS.real, CS.imag), RS, fill=False, ec="#8e44ad", lw=1.8, ls=(0, (2, 2)), zorder=4))
uL = CL / abs(CL)
uS = CS / abs(CS)
ax.annotate("", xy=(uL.real, uL.imag), xytext=((abs(CL) - RL) * uL.real, (abs(CL) - RL) * uL.imag),
            arrowprops=dict(arrowstyle="<->", color=sp.INK, lw=1.0))
ax.text(0.15, 1.3, "vòng tải (mặt phẳng ΓL)\nCL = 3,96∠100,7°, RL = 2,91\ncách mép giấy 0,058", fontsize=9.3, color=RED,
        ha="left", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9), zorder=9)
ax.text(-1.7, -0.55, "vòng nguồn (mặt phẳng ΓS)\nCS = 2,08∠142,8°, RS = 1,04\ncách mép giấy 0,039", fontsize=9.3,
        color="#8e44ad", ha="left", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9), zorder=9)
sp.pt(ax, 0j, "mọi Γ thụ động (|Γ| < 1)\nđều ổn định", dx=0.05, dy=-0.06, va="top")
fig.tight_layout()
fig.savefig(OUT + "kd-1-vong-on-dinh.png", dpi=120, bbox_inches="tight", facecolor="white")
plt.close(fig)
print("saved kd-1-vong-on-dinh.png")
