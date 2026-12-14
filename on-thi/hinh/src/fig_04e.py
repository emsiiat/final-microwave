"""Figure for 04e: noise circles of Review Question 3 and the gain/noise trade-off (kd-4-nhieu.png)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
from smithplot import *
from amp import P, scm, noise_circle, noise_F, GA, dB

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
S = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
GMS, GML, _ = scm(S)
Gopt, Fmin, rn = P(0.380, 122.0), 0.58, 0.055
NOISE = "#8e44ad"

fig, ax = plt.subplots(figsize=(8.6, 8.4))
base(ax, wtg_ring=False, title="Review Question 3: vòng nhiễu trong mặt phẳng ΓS (3 GHz)")
for Fdb, a in ((0.7, 0.33), (0.8, 0.0), (1.0, 0.0), (1.2, 0.0)):
    N, CF, RF = noise_circle(Fmin, rn, Gopt, Fdb)
    ax.add_patch(Circle((CF.real, CF.imag), RF, fill=False, ec=NOISE, lw=1.4, zorder=3))
    top = CF + 1j * RF
    print(f"F = {Fdb} dB: CF = {abs(CF):.4f}/{np.degrees(np.angle(CF)):.2f} RF = {RF:.4f}")
    lab_pt = CF + RF * np.exp(1j * np.radians(70))
    ax.text(lab_pt.real, lab_pt.imag, f"{vn(Fdb, 1)} dB", fontsize=9, color=NOISE, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.95), zorder=7)
# trade-off segment
ts = np.linspace(0, 1, 5)
pts = GMS + ts * (Gopt - GMS)
ax.plot(pts.real, pts.imag, color=INK2, lw=1.2, ls=":", zorder=4)
for t, g in zip(ts[1:-1], pts[1:-1]):
    ax.plot([g.real], [g.imag], marker="o", ms=4.5, color=INK2, zorder=6)
    print(f"t = {t}: NF {dB(noise_F(Fmin, rn, Gopt, g)):.3f} dB, GT {dB(GA(S, g)):.3f} dB")


def mark(g, text, color, u, off=0.06, marker="o", bold=False):
    ax.plot([g.real], [g.imag], marker=marker, ms=9, color=color, mec="white", mew=1.3, zorder=8)
    u = complex(u) / abs(complex(u))
    p = g + off * u
    ax.text(p.real, p.imag, text, fontsize=9.3, ha="left" if u.real >= 0 else "right",
            va="bottom" if u.imag >= 0 else "top", fontweight="bold" if bold else "normal",
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.9), zorder=9)


mark(Gopt, "Γopt: NF = 0,58 dB\nGT = 13,02 dB", AQUA, 0.6 + 1j, marker="D", bold=True)
mark(GMS, "ΓMS: NF = 1,19 dB\nGT = 14,19 dB", ORANGE, -0.2 - 1j, bold=True)
mark(np.conj(S[0]), "S11*: 0,62 dB", AUX, 1 - 0.6j, marker="s")
mark(0j, "ΓS = 0 (50 Ω): NF = 0,74 dB", INK, 0.3 - 1j)
ax.legend(handles=[Line2D([0], [0], color=NOISE, lw=1.4, label="vòng nhiễu: mọi ΓS trên vòng cho cùng NF"),
                   Line2D([0], [0], color=INK2, lw=1.2, ls=":", marker="o", ms=4,
                          label="đi từ ΓMS về Γopt: NF giảm, GT giảm (bảng ở 04e)")],
          loc="lower left", bbox_to_anchor=(-0.02, -0.08), fontsize=9.3, frameon=False)
fig.tight_layout()
save(fig, OUT + "kd-4-nhieu.png")
