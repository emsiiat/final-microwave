"""03c worked example (a), step 5: the two reflected waves arriving at P1, added as phasors.
Numbers from check_03c.py (block 'two return paths')."""
import numpy as np
from sdraw import *

RED = "#b03a00"
G2 = 1j * 25 / (100 + 25j); G3 = np.conj(G2)
S = -1j / np.sqrt(2)
p2 = S * G2 * S; p3 = S * G3 * S; tot = p2 + p3

fig, (ax, bx) = plt.subplots(1, 2, figsize=(13.0, 5.6), gridspec_kw={"width_ratios": [1.0, 1.0], "wspace": 0.25})
ax.set_aspect("equal"); ax.set_xlim(-0.16, 0.1); ax.set_ylim(-0.15, 0.15)
ax.axhline(0, color=AUX, lw=0.8); ax.axvline(0, color=AUX, lw=0.8)
ax.set_xlabel("phần thực"); ax.set_ylabel("phần ảo")
ax.set_title("(a) Hai sóng về P1 (lấy $a_1=1$): cộng như hai mũi tên", loc="left")
kw = dict(angles="xy", scale_units="xy", scale=1, width=0.012)
ax.quiver(0, 0, p2.real, p2.imag, color=BLUE, **kw)
ax.quiver(0, 0, p3.real, p3.imag, color=ORANGE, **kw)
ax.quiver(0, 0, tot.real, tot.imag, color=RED, **dict(kw, width=0.016))
ax.plot([p2.real, p2.real], [p2.imag, 0], ls="--", color=AUX, lw=1)
ax.plot([p3.real, p3.real], [p3.imag, 0], ls="--", color=AUX, lw=1)
ax.text(p2.real + 0.004, p2.imag, "đường qua P2\n0,1213∠−104°\n= −0,0294 − j0,1176", color=BLUE, fontsize=10, va="center")
ax.text(p3.real + 0.004, p3.imag, "đường qua P3\n0,1213∠+104°\n= −0,0294 + j0,1176", color=ORANGE, fontsize=10, va="center")
ax.text(tot.real, -0.018, "tổng = −0,0588\n= $\\Gamma_{in}$", color=RED, fontsize=10.5, ha="center", va="top", fontweight="bold")
ax.text(0.003, 0.003, "phần ảo triệt nhau,\nphần thực cộng lại", color=INK2, fontsize=9.5, ha="left", va="bottom")

bx.axis("off"); bx.set_xlim(0, 10); bx.set_ylim(0, 10)
bx.set_title("(b) Cộng công suất là sai", loc="left")
rows = [
    ("Mỗi đường đi một mình", "$0{,}1213^2\\times2$ mW = 0,0294 mW", INK),
    ("Cộng nhầm công suất", "0,0294 + 0,0294 = 0,0588 mW", INK2),
    ("Cộng biên độ (đúng)", "$0{,}0588^2\\times2$ mW = 6,92 µW", RED),
]
y = 8.6
for a, b, c in rows:
    bx.text(0.2, y, a, fontsize=11, fontweight="bold", color=c)
    bx.text(0.5, y - 0.75, b, fontsize=11, color=c)
    y -= 2.1
bx.text(0.2, 1.6, "Hai sóng cùng độ lớn nhưng lệch pha 152°,\nnên phần lớn triệt nhau. Công suất chỉ cộng\nđược khi các sóng không gặp nhau\n(đi ra hai cổng khác nhau).",
        fontsize=10.5, color=INK, va="center")
save(fig, "s-2-cong-bien-do.png")
