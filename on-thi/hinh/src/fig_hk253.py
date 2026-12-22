"""Figures for chua-de/HK253.md."""
import sys
from PIL import Image
from sdraw import *

# hinh de cat tu test/HK253_de.pdf (render 220 dpi, truyen duong dan qua argv[1])
if len(sys.argv) > 1:
    im = Image.open(sys.argv[1])
    w, h = im.size
    im.crop((int(.26 * w), int(.12 * h), int(.75 * w), int(.332 * h))).save(OUT + "hk253-c1-de.png")
# cau 2: anh trang 2 cua de o argv[2]
if len(sys.argv) > 2:
    im = Image.open(sys.argv[2])
    w, h = im.size
    im.crop((int(.24 * w), int(.196 * h), int(.76 * w), int(.365 * h))).save(OUT + "hk253-c2-de-a.png")
    im.crop((int(.17 * w), int(.498 * h), int(.83 * w), int(.695 * h))).save(OUT + "hk253-c2-de-c.png")

fig, ax = plt.subplots(figsize=(11, 5.6))
panel(ax, (-1.6, 14.4), (-1.9, 5.6))
yt, yb = 4.0, 0.6
terminal(ax, (0, 2.3)); wire(ax, (0.09, 2.3), (1.6, 2.3)); wire(ax, (1.6, yb), (1.6, yt)); dot(ax, (1.6, 2.3))
T(ax, 0, 2.85, "Port1", bold=True); T(ax, 0, 1.75, "$V_1=2∠0°$ V", fs=11)
for y, n in ((yt, 1), (yb, 2)):
    wire(ax, (1.6, y), (3.6, y)); tline(ax, 3.6, 7.4, y, h=0.24); wire(ax, (7.4, y), (11.6, y), (11.6, y - .15))
    resistor(ax, (11.6, y - .62), vertical=True); ground(ax, (11.6, y - 1.1))
    T(ax, 12.0, y - .62, f"$R_{{L{n}}}=50$ Ω", ha="left", fs=11)
    T(ax, 5.5, y + .42, f"Line {n}:  λ/4,  70,71 Ω", fs=11)
    arrow(ax, (3.0, y - .45), (3.75, y - .45), color=BLUE)
    T(ax, 3.9, y - .5, f"$Z_{{in{n}}}=70{{,}}71^2/50=100$ Ω", ha="left", fs=11, color=BLUE)
    T(ax, 10.5, y + .42, f"$V_{{L{n}}}=1{{,}}414∠{{-}}90°$ V", fs=11, color="#b33c00")
# R1 bo di
x = 8.6
dot(ax, (x, yt)); dot(ax, (x, yb))
wire(ax, (x, yt), (x, 2.95), color=AUX, ls=(0, (3, 3))); wire(ax, (x, yb), (x, 1.65), color=AUX, ls=(0, (3, 3)))
resistor(ax, (x, 2.3), L=1.3, vertical=True, ec=AUX)
T(ax, x + .35, 2.3, "$R_1$: hai đầu\ncùng điện áp,\n$I_{R1}=0$, bỏ đi", ha="left", va="center", fs=10, color=INK2)
wire(ax, (-.9, 2.3), (-.5, 2.3), color=AUX, ls="-.", lw=1.3); wire(ax, (1.9, 2.3), (8.3, 2.3), color=AUX, ls="-.", lw=1.3)
T(ax, 5.2, 2.55, "trục đối xứng", fs=9.5, color=INK2)
arrow(ax, (11.4, 5.2), (3.0, 5.2), color=BLUE, lw=1.6); T(ax, 7.2, 5.45, "ý (a): từ tải về nguồn, tìm $Z_{in}$", color=BLUE)
arrow(ax, (3.0, -1.2), (11.0, -1.2), color=ORANGE, lw=1.6); T(ax, 7.0, -1.5, "ý (b): từ $V_1$ đi ra tải, tìm $V_L$", color="#b33c00")
save(fig, "hk253-c1.png")
