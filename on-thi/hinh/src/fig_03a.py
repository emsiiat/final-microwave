"""Figure for 03a: waves a/b at the ports, how S11/S21 are measured, power bookkeeping."""
from sdraw import *

fig = plt.figure(figsize=(13.5, 9.2))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.15], width_ratios=[1.6, 1.0], hspace=0.12, wspace=0.05)

# ------------------------------------------------------------------ (a)
ax = panel(fig.add_subplot(gs[0, :]), (0, 26), (0.2, 6.6),
           "(a) Mạng 2 cửa: ở mỗi cổng có sóng vào a và sóng ra b, đo tại mặt phẳng tham chiếu")
yt, yb = 3.7, 1.9
box(ax, 10, 1.1, 6, 4.1, None)
T(ax, 13, 4.45, "[S]", fs=16, bold=True)
T(ax, 13, 3.35, r"$b_1 = S_{11}a_1 + S_{12}a_2$", fs=12)
T(ax, 13, 2.45, r"$b_2 = S_{21}a_1 + S_{22}a_2$", fs=12)
T(ax, 13, 1.55, "(b = S·a)", fs=10.5, color=INK2)
port_line(ax, 1.2, 10, yt, yb, bar=(0.15, 0.85))
port_line(ax, 24.8, 16, yt, yb, bar=(0.15, 0.85))
T(ax, 1.2, 1.35, "cổng 1", fs=10.5, va="top")
T(ax, 24.8, 1.35, "cổng 2", fs=10.5, va="top")
T(ax, 5.6, 2.8, r"dây $Z_0$", fs=10.5, color=INK2)
T(ax, 20.4, 2.8, r"dây $Z_0$", fs=10.5, color=INK2)
plane(ax, 9.2, 1.2, 4.75)
plane(ax, 16.8, 1.2, 4.75)
T(ax, 9.2, 6.0, "mặt phẳng\ntham chiếu 1", fs=9.5, color=INK2)
T(ax, 16.8, 6.0, "mặt phẳng\ntham chiếu 2", fs=9.5, color=INK2)
arrow(ax, (3.0, 5.05), (8.2, 5.05), BLUE)
arrow(ax, (8.2, 4.45), (3.0, 4.45), ORANGE)
T(ax, 2.75, 5.05, r"$a_1$", fs=13, ha="right", color=BLUE)
T(ax, 2.75, 4.45, r"$b_1$", fs=13, ha="right", color=ORANGE)
arrow(ax, (23.0, 5.05), (17.8, 5.05), BLUE)
arrow(ax, (17.8, 4.45), (23.0, 4.45), ORANGE)
T(ax, 23.25, 5.05, r"$a_2$", fs=13, ha="left", color=BLUE)
T(ax, 23.25, 4.45, r"$b_2$", fs=13, ha="left", color=ORANGE)
T(ax, 13, 0.55, r"xanh: sóng vào $a=V^+/\sqrt{Z_0}$   ·   cam: sóng ra $b=V^-/\sqrt{Z_0}$   ·   "
      r"$V^+, V^-$ chính là sóng tới, sóng phản xạ của file 01", fs=10.5, color=INK2)

# ------------------------------------------------------------------ (b)
ax = panel(fig.add_subplot(gs[1, 0]), (0, 16.2), (-0.6, 7.0),
           r"(b) Đo $S_{11}$, $S_{21}$: cổng 1 gắn nguồn, cổng 2 gắn tải phối hợp $Z_0$")
yt, yb = 4.3, 1.7
source(ax, (1.3, 3.0), r=0.45)
wire(ax, (1.3, 3.45), (1.3, yt), (7.0, yt))
wire(ax, (1.3, 2.55), (1.3, yb), (7.0, yb))
resistor(ax, (2.5, yt))
T(ax, 2.5, yt - 0.3, r"$Z_0$", fs=11, va="top")
T(ax, 0.72, 3.0, r"$V_s$", fs=11.5, ha="right")
tline(ax, 3.5, 6.2, yt); tline(ax, 3.5, 6.2, yb)
box(ax, 7.0, 1.2, 3.0, 3.6, "[S]", fs=14)
wire(ax, (10.0, yt), (13.6, yt), (13.6, yb), (10.0, yb))
tline(ax, 10.6, 12.8, yt); tline(ax, 10.6, 12.8, yb)
resistor(ax, (13.6, 3.0), vertical=True)
T(ax, 13.95, 3.0, r"$Z_0$", fs=11, ha="left")
T(ax, 13.95, 2.45, "tải phối hợp", fs=9.5, ha="left", color=INK2, va="top")
plane(ax, 6.6, 1.2, 4.75); plane(ax, 10.4, 1.2, 4.75)
arrow(ax, (3.4, 6.0), (6.4, 6.0), BLUE)
arrow(ax, (6.4, 5.35), (3.4, 5.35), ORANGE)
T(ax, 3.2, 6.0, r"$a_1$", fs=12.5, ha="right", color=BLUE)
T(ax, 3.2, 5.35, r"$b_1=S_{11}a_1$", fs=12, ha="right", color=ORANGE)
arrow(ax, (10.6, 6.0), (13.4, 6.0), ORANGE)
T(ax, 13.6, 6.0, r"$b_2=S_{21}a_1$", fs=12, ha="left", color=ORANGE)
arrow(ax, (13.4, 5.35), (10.6, 5.35), AUX, lw=1.6, ls=(0, (3, 2)))
T(ax, 13.6, 5.35, r"$a_2=0$", fs=12, ha="left", color=AUX)
T(ax, 0.1, 0.55, r"Nguồn nội trở $Z_0$ nên sóng tới luôn là $V_1^+=V_s/2$ (như file 01).", fs=10, ha="left")
T(ax, 0.1, -0.15, r"Tải $Z_0$ nuốt hết $b_2$, không gửi gì ngược lại: $a_2=0$. Đổi đầu nguồn/tải để đo $S_{22}$, $S_{12}$.",
  fs=10, ha="left")

# ------------------------------------------------------------------ (c)
ax = panel(fig.add_subplot(gs[1, 1]), (0, 10.4), (-0.6, 7.0),
           "(c) Công suất tới cổng 1 đi đâu?")
x0, W = 0.4, 9.6
ax.add_patch(Rectangle((x0, 4.7), W, 0.8, fc=BLUE, ec="none"))
T(ax, x0 + W / 2, 5.1, "tới cổng 1:  100 %", fs=11, color="white", bold=True)
fr = [0.0225, 0.7225, 0.255]
cols = [ORANGE, AQUA, "#bdbdbd"]
xs = x0
mids = []
for f, c in zip(fr, cols):
    ax.add_patch(Rectangle((xs, 2.7), W * f, 0.8, fc=c, ec="white", lw=1.0))
    mids.append(xs + W * f / 2)
    xs += W * f
T(ax, mids[1], 3.1, "ra tải 72,25 %", fs=10.5, color="white", bold=True)
T(ax, mids[2], 3.1, "25,5 %", fs=10, color=INK, bold=True)
T(ax, mids[1], 2.45, r"$|S_{21}|^2$", fs=11, va="top", color="#008f73")
T(ax, mids[2] - 0.2, 2.45, "mất trong mạng\n" + r"$1-|S_{11}|^2-|S_{21}|^2$", fs=9.5, va="top", color=INK2)
wire(ax, (mids[0], 2.7), (mids[0], 1.15), color=ORANGE, lw=1.4)
T(ax, mids[0], 1.05, r"phản xạ về nguồn: $|S_{11}|^2$ = 2,25 %", fs=10, ha="left", va="top", color=ORANGE)
T(ax, x0, 6.35, "Số của Example 4 (slide chung tr. 17):", fs=10, ha="left", color=INK2)
T(ax, x0, 5.9, r"$S_{11}=0{,}15$, $|S_{21}|=0{,}85$", fs=10, ha="left", color=INK2)
T(ax, x0, -0.15, "Mạng thụ động: tổng các phần ≤ 100 %.", fs=10, ha="left")

save(fig, "s-0-song-ab.png")
