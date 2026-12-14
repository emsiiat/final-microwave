"""Figure for 04c: where GMS, GML sit compared with S11*, S22* and Gopt (Review Question 3), kd-2-scm.png."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from smithplot import *
from amp import P, scm, zof, gtmax, GA, noise_F, dB

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
S = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
GMS, GML, _ = scm(S)
Gopt = P(0.380, 122.0)
s11c, s22c = np.conj(S[0]), np.conj(S[3])
print("GMS", GMS, "GML", GML)


def mark(ax, g, text, color, u, off=0.07, marker="o", bold=False):
    ax.plot([g.real], [g.imag], marker=marker, ms=8.5, color=color, mec="white", mew=1.3, zorder=8)
    u = complex(u) / abs(complex(u))
    p = g + off * u
    ax.text(p.real, p.imag, text, fontsize=9.3, ha="left" if u.real >= 0 else "right",
            va="bottom" if u.imag >= 0 else "top", fontweight="bold" if bold else "normal",
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.9), zorder=9)


fig, axs = plt.subplots(1, 2, figsize=(13.0, 6.7))
ax = axs[0]
base(ax, wtg_ring=False, title="(a) Mặt phẳng ΓS (nhìn từ cực G về nguồn)")
mark(ax, GMS, f"ΓMS = 0,763∠155,4°\nZS = 7,05 + j10,69 Ω\nGT = 14,19 dB, NF = 1,19 dB", ORANGE, -1 + 0.45j, bold=True)
mark(ax, s11c, "S11* = 0,46∠142°\n(xấp xỉ đơn hướng)", AUX, -0.2 - 1j, off=0.05, marker="s")
mark(ax, Gopt, "Γopt = 0,38∠122°\nNF = 0,58 dB (thấp nhất)\nGT = 13,02 dB", AQUA, 0.3 + 1j, marker="D")
mark(ax, 0j, "nguồn 50 Ω nối thẳng:\nΓS = 0, GT = 11,71 dB", INK, 0.3 - 1j)
ax.plot([GMS.real, Gopt.real], [GMS.imag, Gopt.imag], color=INK2, lw=1.0, ls=":", zorder=4)
ax = axs[1]
base(ax, wtg_ring=False, title="(b) Mặt phẳng ΓL (nhìn từ cực D về tải)")
mark(ax, GML, "ΓML = 0,681∠120,4°\nZL = 12,46 + j27,31 Ω", ORANGE, 0.5 + 1j, off=0.05, bold=True)
mark(ax, s22c, "S22* = 0,275∠86,5°\n(xấp xỉ đơn hướng)", AUX, 1 + 0.5j, marker="s")
mark(ax, 0j, "tải 50 Ω nối thẳng: ΓL = 0", INK, 0.3 - 1j)
for k, a in enumerate(axs):
    h = [Line2D([0], [0], marker="o", color="w", mfc=ORANGE, ms=9, label="phối hợp liên hợp đồng thời (lợi lớn nhất)"),
         Line2D([0], [0], marker="s", color="w", mfc=AUX, ms=9, label="bỏ qua S12 (đơn hướng): lệch khỏi đích")]
    if k == 0:
        h.append(Line2D([0], [0], marker="D", color="w", mfc=AQUA, ms=9, label="nhiễu thấp nhất (04e)"))
    a.legend(handles=h, loc="lower left", bbox_to_anchor=(-0.03, -0.12), fontsize=9, frameon=False)
fig.suptitle("Review Question 3 (3 GHz): S12 ≠ 0 nên ΓMS ≠ S11*, ΓML ≠ S22*", fontsize=12.5, fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, OUT + "kd-2-scm.png")
print(f"check: GT(GMS,GML) {dB(gtmax(S)):.2f} dB ; GA(Gopt) {dB(GA(S, Gopt)):.2f} dB ; NF(GMS) {dB(noise_F(0.58, 0.055, Gopt, GMS)):.2f} dB")
