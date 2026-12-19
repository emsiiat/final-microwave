"""Figure for 03d section 1f: Ex3.1 resistive T attenuator vs lossless T-junction divider (Pozar 7.2, Ex 7.1).
Numbers checked in check_03d.py (T-junction block)."""
from sdraw import *

GREEN = "#008f73"
RED = "#b03a00"


def gnd_load(ax, p, lab, L=0.9, drop=0.3, fs=10.5):
    x, y = p
    wire(ax, (x, y), (x, y - drop))
    resistor(ax, (x, y - drop - L / 2), vertical=True, L=L)
    wire(ax, (x, y - drop - L), (x, y - drop - L - 0.12))
    ground(ax, (x, y - drop - L - 0.12), s=0.2)
    if lab:
        T(ax, x + 0.3, y - drop - L / 2, lab, fs=fs, ha="left")


fig = plt.figure(figsize=(13.5, 11.2))
gs = fig.add_gridspec(2, 2, height_ratios=[0.8, 1.0], hspace=0.16, wspace=0.08)

# (a) Ex3.1 attenuator
ax = panel(fig.add_subplot(gs[0, 0]), (0, 12), (-2.2, 5.6), "(a) Ex3.1: bộ suy hao chữ T (2 cửa, điện trở)")
ax.set_anchor("N")
yt, yb = 3.6, 0.8
terminal(ax, (1.0, yt)); terminal(ax, (1.0, yb)); terminal(ax, (11.0, yt)); terminal(ax, (11.0, yb))
wire(ax, (1.0, yt), (11.0, yt)); wire(ax, (1.0, yb), (11.0, yb))
resistor(ax, (3.6, yt)); resistor(ax, (8.4, yt))
T(ax, 3.6, yt + 0.35, r"$R_1$", fs=11.5, va="bottom"); T(ax, 8.4, yt + 0.35, r"$R_2$", fs=11.5, va="bottom")
dot(ax, (6.0, yt)); dot(ax, (6.0, yb))
ax.add_patch(Rectangle((6.0 - 0.16, (yt + yb) / 2 - 0.48), 0.32, 0.96, fc="white", ec=INK, lw=1.8, zorder=5))
wire(ax, (6.0, yt), (6.0, (yt + yb) / 2 + 0.48)); wire(ax, (6.0, yb), (6.0, (yt + yb) / 2 - 0.48))
T(ax, 6.35, (yt + yb) / 2, r"$R_3$", fs=11.5, ha="left")
T(ax, 1.0, yt + 0.45, "cổng 1", fs=10.5, va="bottom"); T(ax, 11.0, yt + 0.45, "cổng 2", fs=10.5, va="bottom")
T(ax, 0.2, -0.4, "Chữ T là hình dạng của 3 điện trở. Có 2 cổng.", fs=10.5, ha="left")
T(ax, 0.2, -1.1, "Cố ý đốt công suất: ra chỉ còn một nửa (−3 dB).", fs=10.5, ha="left", color=RED)
T(ax, 0.2, -1.8, r"Phối hợp cả 2 cổng: $S_{11}=S_{22}=0$.", fs=10.5, ha="left")

# (b) T-junction concept
ax = panel(fig.add_subplot(gs[0, 1]), (0, 12), (-2.2, 5.6), "(b) T-junction: ngã ba của 3 đoạn dây (3 cửa)")
ax.set_anchor("N")
yc = 2.2
strip(ax, 0.8, 6.0, yc)
vstrip(ax, yc - 2.0, yc + 2.0, 6.0)
strip(ax, 6.0, 11.0, yc + 2.0); strip(ax, 6.0, 11.0, yc - 2.0)
terminal(ax, (0.8, yc)); terminal(ax, (11.0, yc + 2.0)); terminal(ax, (11.0, yc - 2.0))
T(ax, 0.8, yc + 0.4, "cổng 1", fs=10.5, va="bottom")
T(ax, 11.0, yc + 2.4, "cổng 2", fs=10.5, va="bottom", ha="right")
T(ax, 11.0, yc - 2.4, "cổng 3", fs=10.5, va="top", ha="right")
T(ax, 3.4, yc + 0.35, r"$Z_0$", fs=11.5, va="bottom")
T(ax, 8.5, yc + 2.35, r"$Z_1$", fs=11.5, va="bottom")
T(ax, 8.5, yc - 2.35, r"$Z_2$", fs=11.5, va="top")
dot(ax, (6.0, yc), r=0.12)
T(ax, 6.35, yc, r"$V_0$", fs=12, ha="left", color=BLUE)
T(ax, 6.35, yc - 0.6, "chung cho\nmọi dây", fs=9.5, ha="left", va="top", color=INK2)
T(ax, 0.2, -1.1, "Không có điện trở: không tổn hao.", fs=10.5, ha="left", color=GREEN)
T(ax, 0.2, -1.8, "Không thể phối hợp cả 3 cổng (định lý mạng 3 cửa).", fs=10.5, ha="left")

# (c) Pozar Ex 7.1 with numbers
ax = panel(fig.add_subplot(gs[1, :]), (0, 26), (-2.6, 7.6),
           "(c) Pozar Ex 7.1: chia 1 : 2, sóng tới 3 mW. Chọn $1/Z_1+1/Z_2=1/Z_0$ để ngõ vào phối hợp")
ax.set_anchor("N")
yc = 3.0
source(ax, (0.9, yc - 1.0), r=0.4); ground(ax, (0.9, yc - 1.4))
wire(ax, (0.9, yc - 0.6), (0.9, yc), (1.4, yc))
resistor(ax, (2.1, yc)); T(ax, 2.1, yc - 0.35, "50 Ω", fs=10, va="top")
wire(ax, (2.6, yc), (3.0, yc))
strip(ax, 3.0, 8.0, yc)
vstrip(ax, yc - 2.2, yc + 2.2, 8.0)
strip(ax, 8.0, 14.0, yc + 2.2); strip(ax, 8.0, 14.0, yc - 2.2)
T(ax, 5.5, yc + 0.35, r"$Z_0$ = 50 Ω", fs=11, va="bottom")
T(ax, 11.0, yc + 2.55, r"$Z_1$ = 150 Ω", fs=11, va="bottom")
T(ax, 11.0, yc - 2.55, r"$Z_2$ = 75 Ω", fs=11, va="top")
dot(ax, (8.0, yc), r=0.12)
T(ax, 8.35, yc + 0.25, r"$V_0$ = 0,548 V", fs=10.5, ha="left", color=BLUE)
T(ax, 8.35, yc - 0.45, "150 ∥ 75 = 50 Ω", fs=10.5, ha="left", color=GREEN)
wire(ax, (14.0, yc + 2.2), (14.6, yc + 2.2)); gnd_load(ax, (14.6, yc + 2.2), "150 Ω")
wire(ax, (14.0, yc - 2.2), (14.6, yc - 2.2)); gnd_load(ax, (14.6, yc - 2.2), "75 Ω", drop=0.25, L=0.8)
arrow(ax, (3.4, yc - 0.6), (7.0, yc - 0.6), BLUE, lw=2.0, ms=13)
T(ax, 5.2, yc - 0.95, "tới 3 mW", fs=10.5, color=BLUE, va="top")
arrow(ax, (9.0, yc + 1.6), (13.0, yc + 1.6), ORANGE, lw=2.0, ms=13)
T(ax, 11.0, yc + 1.25, r"1 mW = $V_0^2/(2\cdot150)$", fs=10.5, color=ORANGE, va="top")
arrow(ax, (9.0, yc - 1.6), (13.0, yc - 1.6), ORANGE, lw=2.0, ms=13)
T(ax, 11.0, yc - 1.25, r"2 mW = $V_0^2/(2\cdot75)$", fs=10.5, color=ORANGE, va="bottom")

xr = 17.0
T(ax, xr, 7.0, "Vì sao chia 1 : 2?", fs=11, ha="left", bold=True)
T(ax, xr + 0.2, 6.3, r"cùng $V_0$, nên $P\propto 1/Z$:", fs=10.5, ha="left")
T(ax, xr + 0.2, 5.6, "dây 75 Ω lấy gấp đôi dây 150 Ω", fs=10.5, ha="left")
T(ax, xr, 4.6, "Nhìn ngược từ ngõ ra:", fs=11, ha="left", bold=True)
T(ax, xr + 0.2, 3.9, "cổng 2 thấy 50 ∥ 75 = 30 Ω", fs=10.5, ha="left")
T(ax, xr + 0.2, 3.2, r"$\Gamma_2=\frac{30-150}{30+150}=-0{,}667$", fs=11, ha="left", color=RED)
T(ax, xr + 0.2, 2.4, "cổng 3 thấy 50 ∥ 150 = 37,5 Ω", fs=10.5, ha="left")
T(ax, xr + 0.2, 1.7, r"$\Gamma_3=\frac{37{,}5-75}{37{,}5+75}=-0{,}333$", fs=11, ha="left", color=RED)
T(ax, xr, 0.6, "Muốn tải 50 Ω: thêm biến áp λ/4", fs=11, ha="left", bold=True)
T(ax, xr + 0.2, -0.1, r"$\sqrt{150\cdot50}$ = 86,6 Ω;  $\sqrt{75\cdot50}$ = 61,2 Ω", fs=10.5, ha="left")
T(ax, 0.3, -2.1, "Ngõ vào phối hợp, nhưng hai ngõ ra không phối hợp và không cách ly. "
  "Wilkinson = T chia đều + hai dây λ/4 + điện trở 2Z₀ để sửa đúng hai lỗi này.", fs=10.5, ha="left")
save(fig, "s-3-chu-T.png")
