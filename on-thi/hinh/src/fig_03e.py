"""Figure for 03e: ABCD cascade, T network as a product of three ABCD matrices (Ex3.1), parallel connection (Y adds)."""
from sdraw import *


def two_port(ax, x0, y0, w, h, text, fs=12):
    box(ax, x0, y0, w, h, text, fs=fs)


fig = plt.figure(figsize=(13.5, 10.6))
gs = fig.add_gridspec(2, 2, height_ratios=[0.85, 1.15], width_ratios=[1.45, 1.0], hspace=0.10, wspace=0.05)

# ------------------------------------------------------------------ (a) cascade
ax = panel(fig.add_subplot(gs[0, :]), (0, 26), (-2.2, 6.0),
           "(a) Nối xâu chuỗi (cascade): ma trận ABCD nhân với nhau theo đúng thứ tự")
yt, yb = 4.0, 1.4
for x in (1.2, 9.0, 16.8):
    terminal(ax, (x, yt)); terminal(ax, (x, yb))
wire(ax, (1.2, yt), (3.4, yt)); wire(ax, (1.2, yb), (3.4, yb))
two_port(ax, 3.4, 0.8, 3.4, 3.8, r"$[ABCD]_A$")
wire(ax, (6.8, yt), (11.2, yt)); wire(ax, (6.8, yb), (11.2, yb))
two_port(ax, 11.2, 0.8, 3.4, 3.8, r"$[ABCD]_B$")
wire(ax, (14.6, yt), (16.8, yt)); wire(ax, (14.6, yb), (16.8, yb))
for x, v in ((1.2, r"$V_1$"), (9.0, r"$V_2$"), (16.8, r"$V_3$")):
    T(ax, x + 0.3, (yt + yb) / 2, v, fs=12.5, ha="left")
    T(ax, x, yt + 0.25, "+", fs=11, va="bottom"); T(ax, x, yb - 0.25, "−", fs=11, va="top")
arrow(ax, (1.7, yt + 0.55), (3.0, yt + 0.55), INK, lw=1.5, ms=12); T(ax, 2.35, yt + 0.8, r"$I_1$", fs=12, va="bottom")
arrow(ax, (7.3, yt + 0.55), (8.7, yt + 0.55), INK, lw=1.5, ms=12); T(ax, 8.0, yt + 0.8, r"$I_2$", fs=12, va="bottom")
arrow(ax, (15.1, yt + 0.55), (16.5, yt + 0.55), INK, lw=1.5, ms=12); T(ax, 15.8, yt + 0.8, r"$I_3$", fs=12, va="bottom")
matrix(ax, 18.6, 3.5, [[r"$V_1$"], [r"$I_1$"]], fs=12, cw=0.9, rh=0.6,
       suffix=r"$=[ABCD]_A\,[ABCD]_B$")
matrix(ax, 24.0, 3.5, [[r"$V_3$"], [r"$I_3$"]], fs=12, cw=0.9, rh=0.6)
T(ax, 18.3, 2.0, "Dòng I quy ước chảy ra khỏi cổng 2,", fs=10.5, ha="left", color=INK2)
T(ax, 18.3, 1.4, "nên I₂ ra khỏi A cũng là I₂ vào B.", fs=10.5, ha="left", color=INK2)
T(ax, 0.2, -0.45, r"Vì sao cần ABCD: S của hai tầng nối nhau không phải tích $S_A S_B$ (sóng dội qua lại giữa hai tầng). "
  "Với ABCD chỉ cần nhân, rồi đổi sang S.", fs=10.5, ha="left")
T(ax, 0.2, -1.55, r"Đổi ABCD → S (hai cổng cùng $Z_0$):  $S_{21}=\dfrac{2}{A+B/Z_0+CZ_0+D}$,  "
  r"$S_{11}=\dfrac{A+B/Z_0-CZ_0-D}{A+B/Z_0+CZ_0+D}$", fs=11, ha="left")

# ------------------------------------------------------------------ (b) T network as three factors
ax = panel(fig.add_subplot(gs[1, 0]), (0, 17.4), (-3.6, 7.6), "(b) Mạng T của Ex3.1 = nối tiếp · song song · nối tiếp")
ax.set_anchor("N")
yt, yb = 6.0, 3.6
wire(ax, (0.6, yt), (13.4, yt)); wire(ax, (0.6, yb), (13.4, yb))
for x in (0.6, 13.4):
    terminal(ax, (x, yt)); terminal(ax, (x, yb))
resistor(ax, (2.9, yt), L=1.2); T(ax, 2.9, yt + 0.3, r"$R_1$", fs=12, va="bottom")
dot(ax, (7.0, yt)); dot(ax, (7.0, yb)); wire(ax, (7.0, yt), (7.0, yb))
resistor(ax, (7.0, (yt + yb) / 2), vertical=True, L=1.2); T(ax, 7.35, (yt + yb) / 2, r"$R_3$", fs=12, ha="left")
resistor(ax, (11.1, yt), L=1.2); T(ax, 11.1, yt + 0.3, r"$R_2$", fs=12, va="bottom")
for (xa, xb) in ((1.4, 4.4), (5.6, 8.6), (9.6, 12.6)):
    ax.add_patch(FancyBboxPatch((xa, yb - 0.45), xb - xa, yt - yb + 1.25, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc="none", ec=AUX, lw=1.3, ls=(0, (4, 3)), zorder=2))
xm = [2.9, 7.0, 11.1]
y_m = 1.75
matrix(ax, xm[0] - 0.95, y_m, [["1", r"$R_1$"], ["0", "1"]], fs=11.5, cw=0.8, rh=0.6)
matrix(ax, xm[1] - 1.05, y_m, [["1", "0"], [r"$\frac{1}{R_3}$", "1"]], fs=11.5, cw=0.9, rh=0.6)
matrix(ax, xm[2] - 0.95, y_m, [["1", r"$R_2$"], ["0", "1"]], fs=11.5, cw=0.8, rh=0.6)
T(ax, 4.95, y_m, r"$\times$", fs=13); T(ax, 9.05, y_m, r"$\times$", fs=13)
T(ax, 0.3, 0.3, r"$A=1+\dfrac{R_1}{R_3}$,   $B=R_1+R_2+\dfrac{R_1R_2}{R_3}$,   $C=\dfrac{1}{R_3}$,   $D=1+\dfrac{R_2}{R_3}$",
  fs=11.5, ha="left")
T(ax, 0.3, -0.95, r"Ex3.1 (R₁ = R₂ = 8,58 Ω, R₃ = 141,4 Ω):  A = D = 1,0607,  B = 17,68 Ω,  C = 0,00707 S", fs=10.5, ha="left")
T(ax, 0.3, -2.1, r"$\Rightarrow S_{21}=\dfrac{2}{1{,}0607+0{,}3536+0{,}3536+1{,}0607}=0{,}7071$,  $S_{11}=0$.  Kiểm: $AD-BC=1$.",
  fs=11, ha="left")
T(ax, 0.3, -3.15, "Mỗi khung đứt là một mạng cơ bản; nhân theo thứ tự từ cổng 1 sang cổng 2.", fs=10, ha="left", color=INK2)

# ------------------------------------------------------------------ (c) parallel connection
ax = panel(fig.add_subplot(gs[1, 1]), (0, 12.0), (-3.6, 7.6), "(c) Nối song song: ma trận Y cộng lại")
ax.set_anchor("N")
ytA, ybA = 6.3, 4.5
ytB, ybB = 2.9, 1.1
two_port(ax, 4.2, 4.1, 3.6, 2.6, "A", fs=13)
two_port(ax, 4.2, 0.7, 3.6, 2.6, "B", fs=13)
wire(ax, (1.0, ytA), (4.2, ytA)); wire(ax, (1.0, ybB), (4.2, ybB))
wire(ax, (2.2, ytA), (2.2, ytB), (4.2, ytB)); wire(ax, (2.8, ybB), (2.8, ybA), (4.2, ybA))
wire(ax, (7.8, ytA), (11.0, ytA)); wire(ax, (7.8, ybB), (11.0, ybB))
wire(ax, (9.8, ytA), (9.8, ytB), (7.8, ytB)); wire(ax, (9.2, ybB), (9.2, ybA), (7.8, ybA))
for p in ((2.2, ytA), (2.8, ybB), (9.8, ytA), (9.2, ybB)):
    dot(ax, p)
for p in ((1.0, ytA), (1.0, ybB), (11.0, ytA), (11.0, ybB)):
    terminal(ax, p)
T(ax, 1.0, ytA + 0.35, "cổng 1", fs=10, va="bottom"); T(ax, 11.0, ytA + 0.35, "cổng 2", fs=10, va="bottom")
T(ax, 6.0, -0.35, r"Cùng điện áp ở mỗi cổng, dòng cộng lại:", fs=10.5)
T(ax, 6.0, -1.25, r"$[Y]=[Y]_A+[Y]_B$", fs=13.5)
T(ax, 6.0, -2.15, r"rồi đổi Y → S:  $S=(E-Z_0Y)(E+Z_0Y)^{-1}$", fs=10.5)
T(ax, 6.0, -2.95, "(HK221 C2(c): hai bộ suy hao T mắc song song)", fs=10, color=INK2)
save(fig, "s-4-abcd.png")
