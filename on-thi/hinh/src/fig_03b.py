"""Figures for 03b: how to compute S of a circuit, Ex3.1 with numbers, FET models (HK231, HK243)."""
from sdraw import *

# ====================================================================== s-1-cach-tinh
fig = plt.figure(figsize=(13.5, 9.0))
gs = fig.add_gridspec(2, 3, height_ratios=[1.15, 1.0], hspace=0.18, wspace=0.08)

ax = panel(fig.add_subplot(gs[0, :]), (0, 26), (-1.2, 6.2),
           "(a) Cách tính S của một mạch: nguồn $V_s$ nội trở $Z_0$ ở cổng 1, tải $Z_0$ ở cổng 2, rồi giải mạch thường")
yt, yb = 4.4, 1.6
source(ax, (1.4, 3.0), r=0.45)
T(ax, 0.8, 3.0, r"$V_s$", fs=12, ha="right")
wire(ax, (1.4, 3.45), (1.4, yt), (8.0, yt)); wire(ax, (1.4, 2.55), (1.4, yb), (8.0, yb))
resistor(ax, (3.0, yt)); T(ax, 3.0, yt + 0.3, r"$Z_0$", fs=11.5, va="bottom")
terminal(ax, (5.2, yt)); terminal(ax, (5.2, yb))
T(ax, 5.2, yb - 0.3, "cổng 1", fs=10.5, va="top")
arrow(ax, (5.55, 3.0), (7.6, 3.0), INK, lw=1.6, ms=12)
T(ax, 6.55, 3.3, r"$Z_{in}$", fs=12, va="bottom")
T(ax, 4.7, 3.0, r"$V_1$", fs=12, ha="right")
box(ax, 8.0, 1.0, 4.6, 4.0, "mạch cần tính S\n(R, L, C, dây,\nnguồn phụ thuộc…)", fs=11, bold=False)
wire(ax, (12.6, yt), (16.4, yt), (16.4, yb), (12.6, yb))
terminal(ax, (14.2, yt)); terminal(ax, (14.2, yb))
T(ax, 14.2, yb - 0.3, "cổng 2", fs=10.5, va="top")
T(ax, 13.75, 3.0, r"$V_2$", fs=12, ha="right")
resistor(ax, (16.4, 3.0), vertical=True); T(ax, 16.75, 3.0, r"$Z_0$", fs=11.5, ha="left")
T(ax, 17.6, 4.85, "① Nhìn vào cổng 1 (cổng 2 đã gắn $Z_0$):", fs=11, ha="left")
T(ax, 18.1, 3.95, r"$S_{11}=\dfrac{Z_{in}-Z_0}{Z_{in}+Z_0}$", fs=13, ha="left")
T(ax, 17.6, 2.75, "② Giải mạch tìm $V_2$:", fs=11, ha="left")
T(ax, 18.1, 1.85, r"$S_{21}=\dfrac{2V_2}{V_s}$", fs=13, ha="left")
T(ax, 0.2, -0.2, r"Vì sao: nguồn nội trở $Z_0$ cho sóng tới $V_1^+=V_s/2$; cổng 2 phối hợp nên điện áp ở đó chỉ gồm sóng ra: $V_2=V_2^-$. "
  r"Vậy $S_{21}=V_2^-/V_1^+=2V_2/V_s$.", fs=10.5, ha="left")
T(ax, 0.2, -0.85, r"Đổi vai hai cổng để có $S_{22}$, $S_{12}$. Mạch thụ động thì $S_{12}=S_{21}$; mạch đối xứng thì $S_{22}=S_{11}$.",
  fs=10.5, ha="left")


def two_port_frame(ax, yt=3.2, yb=0.8, xl=0.6, xr=7.4):
    terminal(ax, (xl, yt)); terminal(ax, (xl, yb)); terminal(ax, (xr, yt)); terminal(ax, (xr, yb))
    T(ax, xl, yb - 0.3, "cổng 1", fs=10, va="top"); T(ax, xr, yb - 0.3, "cổng 2", fs=10, va="top")


ax = panel(fig.add_subplot(gs[1, 0]), (0, 8), (-3.4, 4.0), "(b) Phần tử nối tiếp Z")
two_port_frame(ax)
wire(ax, (0.6, 3.2), (7.4, 3.2)); wire(ax, (0.6, 0.8), (7.4, 0.8))
resistor(ax, (4.0, 3.2), L=1.3, W=0.5); T(ax, 4.0, 3.2, "Z", fs=12, bold=True, z=9)
T(ax, 4.0, -1.0, r"$S_{11}=S_{22}=\dfrac{z}{z+2}$", fs=12)
T(ax, 4.0, -2.2, r"$S_{21}=S_{12}=\dfrac{2}{z+2}=1-S_{11}$", fs=12)
T(ax, 4.0, -3.15, r"$z=Z/Z_0$", fs=10.5, color=INK2)

ax = panel(fig.add_subplot(gs[1, 1]), (0, 8), (-3.4, 4.0), "(c) Phần tử song song Y")
two_port_frame(ax)
wire(ax, (0.6, 3.2), (7.4, 3.2)); wire(ax, (0.6, 0.8), (7.4, 0.8))
wire(ax, (4.0, 3.2), (4.0, 0.8)); dot(ax, (4.0, 3.2)); dot(ax, (4.0, 0.8))
resistor(ax, (4.0, 2.0), L=1.2, W=0.55, vertical=True); T(ax, 4.0, 2.0, "Y", fs=12, bold=True, z=9)
T(ax, 4.0, -1.0, r"$S_{11}=S_{22}=\dfrac{-y}{y+2}$", fs=12)
T(ax, 4.0, -2.2, r"$S_{21}=S_{12}=\dfrac{2}{y+2}=1+S_{11}$", fs=12)
T(ax, 4.0, -3.15, r"$y=Y\cdot Z_0$", fs=10.5, color=INK2)

ax = panel(fig.add_subplot(gs[1, 2]), (0, 8), (-3.4, 4.0), r"(d) Đoạn dây $Z_0$, dài $l$")
two_port_frame(ax)
wire(ax, (0.6, 3.2), (7.4, 3.2)); wire(ax, (0.6, 0.8), (7.4, 0.8))
tline(ax, 1.6, 6.4, 3.2); tline(ax, 1.6, 6.4, 0.8)
T(ax, 4.0, 2.0, r"$Z_0$,  $\theta=\beta l$", fs=11.5)
T(ax, 4.0, -1.0, r"$S_{11}=S_{22}=0$", fs=12)
T(ax, 4.0, -2.2, r"$S_{21}=S_{12}=e^{-j\theta}$", fs=12)
T(ax, 4.0, -3.15, r"$\lambda/4$: $-j$  ·  $\lambda/2$: $-1$", fs=10.5, color=INK2)
save(fig, "s-1-cach-tinh.png")

# ====================================================================== s-1-ex31
fig, ax = plt.subplots(figsize=(13.0, 5.6))
panel(ax, (0, 26), (-2.6, 7.6), "Ex3.1 với nguồn tự đặt $V_s=2$ V (đỉnh): R₁ = R₂ = 8,58 Ω, R₃ = 141,4 Ω, $Z_0$ = 50 Ω")
yt, yb = 5.0, 1.0
source(ax, (1.4, 3.0), r=0.5)
T(ax, 0.75, 3.0, "2 V", fs=11.5, ha="right")
wire(ax, (1.4, 3.5), (1.4, yt), (21.5, yt), (21.5, yb), (1.4, yb), (1.4, 2.5))
resistor(ax, (3.6, yt)); T(ax, 3.6, yt + 0.3, "50 Ω (nguồn)", fs=10.5, va="bottom")
terminal(ax, (6.0, yt)); terminal(ax, (6.0, yb))
T(ax, 6.0, yb - 0.3, "cổng 1", fs=10.5, va="top")
resistor(ax, (9.0, yt), L=1.3); T(ax, 9.0, yt + 0.3, "R₁ = 8,58 Ω", fs=10.5, va="bottom")
dot(ax, (11.5, yt)); dot(ax, (11.5, yb)); wire(ax, (11.5, yt), (11.5, yb))
resistor(ax, (11.5, 3.0), vertical=True, L=1.3); T(ax, 11.9, 3.0, "R₃ = 141,4 Ω", fs=10.5, ha="left")
resistor(ax, (14.0, yt), L=1.3); T(ax, 14.0, yt + 0.3, "R₂ = 8,58 Ω", fs=10.5, va="bottom")
terminal(ax, (17.0, yt)); terminal(ax, (17.0, yb))
T(ax, 17.0, yb - 0.3, "cổng 2", fs=10.5, va="top")
resistor(ax, (21.5, 3.0), vertical=True); T(ax, 21.85, 3.0, "50 Ω (tải)", fs=10.5, ha="left")
T(ax, 6.0, 6.45, r"$V_1$ = 1,000 V", fs=11, color=BLUE, bold=True)
T(ax, 11.5, 6.45, r"$V_m$ = 0,828 V", fs=11, color=INK, bold=True)
T(ax, 17.0, 6.45, r"$V_2$ = 0,707 V", fs=11, color=ORANGE, bold=True)
arrow(ax, (7.2, 4.55), (8.2, 4.55), INK, lw=1.4, ms=11); T(ax, 7.7, 4.2, "20,0 mA", fs=9.5, va="top")
arrow(ax, (11.15, 2.1), (11.15, 1.4), INK, lw=1.4, ms=11); T(ax, 10.9, 1.75, "5,86 mA", fs=9.5, ha="right")
arrow(ax, (15.2, 4.55), (16.2, 4.55), INK, lw=1.4, ms=11); T(ax, 15.7, 4.2, "14,14 mA", fs=9.5, va="top")
arrow(ax, (6.4, 2.4), (8.4, 2.4), INK, lw=1.5, ms=12); T(ax, 7.4, 2.15, r"$Z_{in}$ = 50 Ω", fs=10.5, va="top")
T(ax, 0.3, -0.55, r"$Z_{in}=50$ Ω nên $V_1=V_1^+=V_s/2=1$ V và $S_{11}=0$.   "
  r"$S_{21}=V_2^-/V_1^+=0{,}707/1=1/\sqrt{2}$, tức $-3$ dB.", fs=11, ha="left")
T(ax, 0.3, -1.45, "Công suất (½|I|²R):  R₁ 1,72 mW · R₃ 2,43 mW · R₂ 0,86 mW · tải 5,00 mW.  "
  "Tổng 10,00 mW = công suất tới $|V_1^+|^2/(2Z_0)$.", fs=11, ha="left")
T(ax, 0.3, -2.3, "Không có phản xạ: một nửa công suất tới ra tải, nửa kia nóng lên trong ba điện trở.", fs=11, ha="left",
  color=INK2)
save(fig, "s-1-ex31.png")

# ====================================================================== s-1-fet
fig = plt.figure(figsize=(13.5, 10.4))
gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 0.92], hspace=0.16)

ax = panel(fig.add_subplot(gs[0]), (0, 27), (-1.6, 8.4),
           "(a) HK231 C2: mô hình FET, cổng 1 = gate, cổng 2 = drain (source nối đất chung)")
yt, yb = 6.0, 1.0
source(ax, (1.2, 3.5), r=0.5); T(ax, 0.55, 3.5, r"$V_s$", fs=12, ha="right")
wire(ax, (1.2, 4.0), (1.2, yt), (4.0, yt)); wire(ax, (1.2, 3.0), (1.2, yb), (24.5, yb))
resistor(ax, (2.6, yt)); T(ax, 2.6, yt + 0.3, r"$Z_0$", fs=11.5, va="bottom")
terminal(ax, (4.0, yt)); T(ax, 4.0, yt + 0.35, "Gate", fs=11, va="bottom", bold=True)
wire(ax, (4.0, yt), (7.0, yt))
dot(ax, (7.0, yt))
wire(ax, (7.0, yt), (7.0, yb)); dot(ax, (7.0, yb))
resistor(ax, (7.0, 4.6), vertical=True, L=1.2); T(ax, 7.35, 4.6, r"$R_i$", fs=12, ha="left")
cap(ax, (7.0, 2.4), vertical=True); T(ax, 7.4, 2.4, r"$C_{gs}$", fs=12, ha="left")
T(ax, 6.55, 2.75, "+", fs=11, ha="right"); T(ax, 6.55, 2.05, "−", fs=11, ha="right")
T(ax, 6.25, 2.4, r"$V_c$", fs=12, ha="right")
wire(ax, (7.0, yt), (13.0, yt), color=AUX, ls=(0, (4, 3)), lw=1.6)
cap(ax, (10.0, yt), vertical=False)
T(ax, 10.0, yt + 0.4, r"$C_{gd}$: bỏ (đơn hướng)", fs=10.5, va="bottom", color=INK2)
dot(ax, (13.0, yt))
wire(ax, (13.0, yt), (19.5, yt)); wire(ax, (13.0, yt), (13.0, yb)); dot(ax, (13.0, yb))
csource(ax, (13.0, 3.5), r=0.5); T(ax, 12.35, 3.5, r"$g_mV_c$", fs=12, ha="right")
wire(ax, (15.5, yt), (15.5, yb)); dot(ax, (15.5, yt)); dot(ax, (15.5, yb))
resistor(ax, (15.5, 3.5), vertical=True, L=1.3); T(ax, 15.85, 3.5, r"$R_{ds}$", fs=12, ha="left")
wire(ax, (17.8, yt), (17.8, yb)); dot(ax, (17.8, yt)); dot(ax, (17.8, yb))
cap(ax, (17.8, 3.5), vertical=True); T(ax, 18.2, 3.5, r"$C_{ds}$", fs=12, ha="left")
terminal(ax, (19.5, yt)); T(ax, 19.5, yt + 0.35, "Drain", fs=11, va="bottom", bold=True)
wire(ax, (19.5, yt), (24.5, yt), (24.5, yb))
resistor(ax, (24.5, 3.5), vertical=True); T(ax, 24.85, 3.5, r"$Z_0$", fs=11.5, ha="left")
T(ax, 21.9, 3.5, r"$V_2$", fs=12)
T(ax, 4.0, 3.5, r"$V_1$", fs=12)
terminal(ax, (4.0, yb)); terminal(ax, (19.5, yb))
T(ax, 4.0, yb - 0.3, "Source", fs=10.5, va="top"); T(ax, 19.5, yb - 0.3, "Source", fs=10.5, va="top")
T(ax, 7.0, 7.55, r"$Z_{11}=R_i-\dfrac{j}{\omega C_{gs}}$", fs=12, color=BLUE)
T(ax, 16.6, 7.55, r"$Z_{22}=R_{ds}\parallel C_{ds}=\dfrac{1}{1/R_{ds}+j\omega C_{ds}}$", fs=12, color=ORANGE)
T(ax, 0.3, -0.85, r"Không có $C_{gd}$ thì không đường nào đưa tín hiệu từ drain về gate: $S_{12}=0$. "
  r"Dòng $g_mV_c$ chạy xuống đất, kéo áp drain âm: $V_2=-g_mV_c\,(Z_{22}\parallel Z_0)$.", fs=10.5, ha="left")

ax = panel(fig.add_subplot(gs[1]), (0, 27), (-1.0, 7.6),
           "(b) Biến thể HK243 C3(a): cùng cách làm, số cho sẵn (đo ở một tần số, $Z_0$ = 50 Ω)")
yt, yb = 5.6, 1.0
terminal(ax, (2.0, yt)); terminal(ax, (2.0, yb)); T(ax, 1.6, 3.3, "cổng 1", fs=11, ha="right")
wire(ax, (2.0, yt), (6.6, yt)); wire(ax, (2.0, yb), (22.0, yb))
resistor(ax, (4.3, yt), L=1.2); T(ax, 4.3, yt + 0.3, r"$r_i$ = 10 Ω", fs=11, va="bottom")
dot(ax, (6.6, yt)); wire(ax, (6.6, yt), (6.6, yb)); dot(ax, (6.6, yb))
cap(ax, (6.6, 3.3), vertical=True); T(ax, 7.0, 3.3, r"$C_i$: −j20 Ω", fs=11, ha="left")
T(ax, 6.15, 3.65, "+", fs=11, ha="right"); T(ax, 6.15, 2.95, "−", fs=11, ha="right"); T(ax, 5.85, 3.3, r"$V_\pi$", fs=12, ha="right")
wire(ax, (12.0, yt), (12.0, yb)); dot(ax, (12.0, yb))
csource(ax, (12.0, 3.3), r=0.5); T(ax, 11.35, 3.3, r"$g_mV_\pi$", fs=12, ha="right")
T(ax, 11.35, 2.45, r"$g_m$ = 0,5 S", fs=10.5, ha="right")
wire(ax, (12.0, yt), (18.0, yt)); dot(ax, (15.0, yt)); dot(ax, (15.0, yb))
wire(ax, (15.0, yt), (15.0, yb))
resistor(ax, (15.0, 3.3), vertical=True, L=1.3); T(ax, 15.35, 3.3, r"$r_o$ = 80 Ω", fs=11, ha="left")
inductor(ax, (18.6, yt), L=1.2); wire(ax, (19.2, yt), (22.0, yt))
T(ax, 18.6, yt + 0.45, r"$L_o$: j20 Ω", fs=11, va="bottom")
terminal(ax, (22.0, yt)); terminal(ax, (22.0, yb)); T(ax, 22.4, 3.3, "cổng 2", fs=11, ha="left")
T(ax, 0.3, -0.4, r"Đáp số: $S_{11}=0{,}707\angle{-135^\circ}$, $S_{12}=0$, $S_{21}=9{,}62\angle99{,}7^\circ$, "
  r"$S_{22}=0{,}274\angle24{,}9^\circ$ (kiểm bằng giải mạch).", fs=10.5, ha="left")
save(fig, "s-1-fet.png")
