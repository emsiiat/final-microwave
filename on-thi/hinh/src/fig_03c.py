"""Figures for 03c: Gamma_in with a mismatched load (signal-flow graph), reference-plane shift,
worked example (review Wilkinson), exam figures HK241 C2 and HK242 C2."""
from sdraw import *


def node(ax, p, color, r=0.13):
    ax.add_patch(Circle(p, r, fc=color, ec=INK, lw=1.0, zorder=8))


def branch(ax, p0, p1, lab=None, lpos=None, color=INK, rad=0.0, shrink=0.28, fs=13, lcolor=None):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    u = (p1 - p0) / np.linalg.norm(p1 - p0)
    arrow(ax, tuple(p0 + shrink * u), tuple(p1 - shrink * u), color=color, lw=1.8, ms=15, rad=rad)
    if lab:
        T(ax, *lpos, lab, fs=fs, color=lcolor or color, box=True)


# ====================================================================== s-2-gamma-in
fig = plt.figure(figsize=(13.5, 10.4))
gs = fig.add_gridspec(2, 2, height_ratios=[0.95, 1.2], width_ratios=[1.0, 1.12], hspace=0.10, wspace=0.05)

ax = panel(fig.add_subplot(gs[0, :]), (0, 26), (-1.3, 7.0),
           r"(a) Cổng 2 gắn tải bất kỳ $Z_L$: tải gửi ngược một phần sóng, nên $a_2=\Gamma_L\,b_2\neq 0$")
yt, yb = 3.6, 1.2
source(ax, (1.3, 2.4), r=0.45); T(ax, 0.72, 2.4, r"$V_s$", fs=11.5, ha="right")
wire(ax, (1.3, 2.85), (1.3, yt), (9.0, yt)); wire(ax, (1.3, 1.95), (1.3, yb), (9.0, yb))
resistor(ax, (2.6, yt)); T(ax, 2.6, yt - 0.3, r"$Z_0$", fs=11, va="top")
tline(ax, 4.2, 8.0, yt); tline(ax, 4.2, 8.0, yb)
box(ax, 9.0, 0.5, 4.0, 3.8, "[S]", fs=15)
wire(ax, (13.0, yt), (18.6, yt), (18.6, yb), (13.0, yb))
tline(ax, 14.0, 17.6, yt); tline(ax, 14.0, 17.6, yb)
resistor(ax, (18.6, 2.4), vertical=True); T(ax, 18.95, 2.4, r"$Z_L$", fs=12, ha="left")
plane(ax, 8.6, 0.5, 4.4); plane(ax, 13.4, 0.5, 4.4)
T(ax, 8.6, 0.25, "cổng 1", fs=10, color=INK2, va="top"); T(ax, 13.4, 0.25, "cổng 2", fs=10, color=INK2, va="top")
arrow(ax, (4.4, 5.75), (8.2, 5.75), BLUE)
arrow(ax, (8.2, 4.95), (4.4, 4.95), ORANGE)
T(ax, 4.2, 5.75, r"$a_1$", fs=13, ha="right", color=BLUE)
T(ax, 4.2, 4.95, r"$b_1=\Gamma_{in}\,a_1$", fs=12.5, ha="right", color=ORANGE)
arrow(ax, (13.8, 5.75), (17.6, 5.75), ORANGE)
arrow(ax, (17.6, 4.95), (13.8, 4.95), BLUE)
T(ax, 17.8, 5.75, r"$b_2$", fs=13, ha="left", color=ORANGE)
T(ax, 17.8, 4.95, r"$a_2=\Gamma_L\,b_2$", fs=12.5, ha="left", color=BLUE)
T(ax, 20.6, 4.0, "Luật cho mọi cổng gắn tải:", fs=11, ha="left", bold=True)
T(ax, 20.9, 3.1, r"$a_k=\Gamma_k\,b_k$,   $\Gamma_k=\dfrac{Z_k-Z_0}{Z_k+Z_0}$", fs=12, ha="left")
T(ax, 20.6, 1.9, "Tải nhận:", fs=11, ha="left", bold=True)
T(ax, 20.9, 1.05, r"$P_k=\frac{1}{2}|b_k|^2\,(1-|\Gamma_k|^2)$", fs=12, ha="left")
T(ax, 0.2, -0.75, r"Vì sao $\Gamma_{in}\neq S_{11}$: $S_{11}$ chỉ đúng khi cổng 2 phối hợp ($a_2=0$). "
  r"Ở đây sóng $a_2$ dội từ tải đi ngược qua mạng ($S_{12}$) và cộng thêm vào $b_1$.", fs=10.5, ha="left")

# (b) signal-flow graph
ax = panel(fig.add_subplot(gs[1, 0]), (-0.6, 12.4), (-1.2, 8.6), "(b) Đồ thị dòng tín hiệu (signal flow graph)")
ax.set_anchor("N")
A1, B2, B1, A2 = (2.2, 6.2), (8.4, 6.2), (2.2, 1.6), (8.4, 1.6)
branch(ax, A1, B2, r"$S_{21}$", (5.3, 6.75))
branch(ax, A2, B1, r"$S_{12}$", (5.3, 1.05))
branch(ax, A1, B1, r"$S_{11}$", (1.45, 3.9))
branch(ax, A2, B2, r"$S_{22}$", (7.65, 3.9))
branch(ax, B2, A2, r"$\Gamma_L$", (10.15, 3.9), color=AQUA, rad=-0.55, lcolor="#008f73")
node(ax, A1, BLUE); node(ax, B1, ORANGE); node(ax, B2, ORANGE); node(ax, A2, BLUE)
T(ax, A1[0] - 0.25, A1[1] + 0.35, r"$a_1$", fs=14, color=BLUE, ha="right", va="bottom")
T(ax, B1[0] - 0.25, B1[1] - 0.35, r"$b_1$", fs=14, color=ORANGE, ha="right", va="top")
T(ax, B2[0] + 0.1, B2[1] + 0.4, r"$b_2$", fs=14, color=ORANGE, ha="left", va="bottom")
T(ax, A2[0] + 0.1, A2[1] - 0.4, r"$a_2$", fs=14, color=BLUE, ha="left", va="top")
arrow(ax, (-0.3, 6.2), (A1[0] - 0.3, 6.2), BLUE, lw=1.6, ms=13)
T(ax, -0.3, 6.55, "vào", fs=10, color=BLUE, ha="left", va="bottom")
arrow(ax, (B1[0] - 0.3, 1.6), (-0.3, 1.6), ORANGE, lw=1.6, ms=13)
T(ax, -0.3, 1.95, "ra", fs=10, color=ORANGE, ha="left", va="bottom")
T(ax, 5.3, -0.45, "Mỗi nút là một sóng; mũi tên ghi hệ số nhân khi sóng đi theo nhánh đó.", fs=10, color=INK2)
T(ax, 5.3, -1.0, r"Vòng kín $S_{22}\to\Gamma_L$: sóng dội qua lại giữa cổng 2 và tải.", fs=10, color=INK2)

# (c) sum of paths
ax = panel(fig.add_subplot(gs[1, 1]), (0, 13.4), (-1.2, 8.6), r"(c) Cộng mọi đường đi từ $a_1$ về $b_1$")
ax.set_anchor("N")
rows = [
    ("① phản xạ ngay ở cổng 1", r"$S_{11}$"),
    ("② qua mạng, dội ở tải, quay về", r"$S_{21}\,\Gamma_L\,S_{12}$"),
    ("③ như ② nhưng đi thêm 1 vòng", r"$S_{21}\,\Gamma_L\,(S_{22}\Gamma_L)\,S_{12}$"),
    ("④ thêm 2 vòng", r"$S_{21}\,\Gamma_L\,(S_{22}\Gamma_L)^2\,S_{12}$"),
]
y = 7.6
for a, b in rows:
    T(ax, 0.2, y, a, fs=11, ha="left")
    T(ax, 8.0, y, b, fs=12.5, ha="left")
    y -= 0.95
T(ax, 8.0, y + 0.1, "…", fs=13, ha="left")
T(ax, 0.2, y - 0.75, r"Chuỗi $1+x+x^2+\dots=\dfrac{1}{1-x}$ với $x=S_{22}\Gamma_L$, nên:", fs=11, ha="left")
ax.add_patch(FancyBboxPatch((0.4, y - 3.35), 12.6, 1.6, boxstyle="round,pad=0.02,rounding_size=0.2",
                            fc="#fff4ec", ec=ORANGE, lw=1.6, zorder=3))
T(ax, 6.7, y - 2.55, r"$\Gamma_{in}=\dfrac{b_1}{a_1}=S_{11}+\dfrac{S_{12}\,S_{21}\,\Gamma_L}{1-S_{22}\,\Gamma_L}$", fs=15)
T(ax, 0.2, y - 4.0, r"$\Gamma_L=0$ (tải phối hợp) hoặc $S_{12}=0$ (đơn hướng) $\Rightarrow$ $\Gamma_{in}=S_{11}$.", fs=11, ha="left")
T(ax, 0.2, y - 4.75, r"Nhìn từ cổng 2 (cổng 1 gắn $\Gamma_S$): $\Gamma_{out}=S_{22}+\dfrac{S_{12}S_{21}\Gamma_S}{1-S_{11}\Gamma_S}$",
  fs=11, ha="left")
save(fig, "s-2-gamma-in.png")

# ====================================================================== s-2-dich-mat-phang
fig = plt.figure(figsize=(13.5, 9.6))
gs = fig.add_gridspec(2, 1, height_ratios=[1.05, 0.95], hspace=0.10)
ax = panel(fig.add_subplot(gs[0]), (0, 26), (-2.7, 7.0),
           r"(a) Nối thêm dây $Z_0$ vào mỗi cổng: sóng đi qua dây chỉ bị trễ pha $e^{-j\theta}$, biên độ giữ nguyên")
yt, yb = 3.0, 0.8
box(ax, 10.6, 0.1, 4.8, 3.6, None); T(ax, 13.0, 1.9, "[S]", fs=15, bold=True)
for (xa, xb) in ((2.0, 10.6), (15.4, 24.0)):
    wire(ax, (xa, yt), (xb, yt)); wire(ax, (xa, yb), (xb, yb))
for (xa, xb) in ((2.8, 9.8), (16.2, 23.2)):
    tline(ax, xa, xb, yt); tline(ax, xa, xb, yb)
for x in (2.0, 24.0):
    terminal(ax, (x, yt)); terminal(ax, (x, yb))
T(ax, 6.3, 1.9, r"dây $Z_0$:  $\theta_1=\beta l_1$", fs=11.5)
T(ax, 19.7, 1.9, r"dây $Z_0$:  $\theta_2=\beta l_2$", fs=11.5)
plane(ax, 10.2, 0.0, 3.9); plane(ax, 15.8, 0.0, 3.9)
plane(ax, 1.6, 0.0, 3.9); plane(ax, 24.4, 0.0, 3.9)
T(ax, 10.2, -0.25, "mặt phẳng cũ 1", fs=9.5, color=INK2, va="top", ha="right")
T(ax, 15.8, -0.25, "mặt phẳng cũ 2", fs=9.5, color=INK2, va="top", ha="left")
T(ax, 1.6, -0.25, "mặt phẳng mới 1'", fs=9.5, color=INK2, va="top", ha="left")
T(ax, 24.4, -0.25, "mặt phẳng mới 2'", fs=9.5, color=INK2, va="top", ha="right")
# port 1 waves
arrow(ax, (2.4, 5.5), (9.8, 5.5), BLUE)
arrow(ax, (9.8, 4.45), (2.4, 4.45), ORANGE)
T(ax, 2.4, 5.85, r"$a_1'$", fs=13, color=BLUE, ha="left", va="bottom")
T(ax, 9.8, 5.85, r"$a_1=a_1'\,e^{-j\theta_1}$", fs=12.5, color=BLUE, ha="right", va="bottom")
T(ax, 9.8, 4.1, r"$b_1$", fs=13, color=ORANGE, ha="right", va="top")
T(ax, 2.4, 4.1, r"$b_1'=b_1\,e^{-j\theta_1}$", fs=12.5, color=ORANGE, ha="left", va="top")
# port 2 waves
arrow(ax, (16.2, 5.5), (23.6, 5.5), ORANGE)
T(ax, 16.2, 5.85, r"$b_2$", fs=13, color=ORANGE, ha="left", va="bottom")
T(ax, 23.6, 5.85, r"$b_2'=b_2\,e^{-j\theta_2}$", fs=12.5, color=ORANGE, ha="right", va="bottom")
T(ax, 13.0, 5.5, r"($a_2'=0$)", fs=10.5, color=INK2)
T(ax, 0.2, -1.75, r"$S'_{11}=\dfrac{b_1'}{a_1'}=S_{11}\,e^{-j2\theta_1}$   (vào rồi ra: qua dây 1 hai lần)", fs=12, ha="left")
T(ax, 13.6, -1.75, r"$S'_{21}=\dfrac{b_2'}{a_1'}=S_{21}\,e^{-j(\theta_1+\theta_2)}$   (qua dây 1 rồi dây 2)", fs=12, ha="left")

ax = panel(fig.add_subplot(gs[1]), (0, 26), (-1.0, 7.4),
           r"(b) Quy tắc cho mạng nhiều cổng: ô $(i,j)$ nhân với $e^{-j(\theta_i+\theta_j)}$ — chỉ quay pha, $|S'_{ij}|=|S_{ij}|$")
x0, y0, cw, ch = 2.2, 5.0, 3.3, 1.25
T(ax, x0 + 1.5 * cw, y0 + 1.25, r"hệ số nhân vào $S_{ij}$ (dây $\theta_1,\theta_2,\theta_3$ ở cổng 1, 2, 3)", fs=10.5, color=INK2)
for j in range(3):
    T(ax, x0 + (j + 0.5) * cw, y0 + 0.55, f"cột j = {j + 1}", fs=10, color=INK2)
for i in range(3):
    T(ax, x0 - 0.2, y0 - (i + 0.5) * ch, f"hàng {i + 1}", fs=10, color=INK2, ha="right")
    for j in range(3):
        xc, yc0 = x0 + j * cw, y0 - (i + 1) * ch
        fc = "#fff4ec" if i == j else "white"
        ax.add_patch(Rectangle((xc, yc0), cw, ch, fc=fc, ec=INK, lw=1.0, zorder=3))
        s = rf"$e^{{-j2\theta_{i + 1}}}$" if i == j else rf"$e^{{-j(\theta_{i + 1}+\theta_{j + 1})}}$"
        T(ax, xc + cw / 2, yc0 + ch / 2, s, fs=12.5)
T(ax, x0, y0 - 3 * ch - 0.45, r"Đường chéo (cam): vào và ra cùng một cổng nên qua dây đó 2 lần.", fs=10.5, ha="left", va="top")
T(ax, x0, y0 - 3 * ch - 1.1, r"Dạng ma trận: $S'=D\,S\,D$,  $D=\mathrm{diag}(e^{-j\theta_1},e^{-j\theta_2},e^{-j\theta_3})$.",
  fs=10.5, ha="left", va="top")
xr = 14.8
T(ax, xr, 6.5, "Mỗi lần sóng qua dây, nhân với:", fs=11, ha="left", bold=True)
cases = [(r"dây $\lambda/8$ ($\theta=45^\circ$):", r"$e^{-j45^\circ}$"),
         (r"dây $\lambda/4$ ($\theta=90^\circ$):", r"$e^{-j90^\circ}=-j$"),
         (r"dây $\lambda/2$ ($\theta=180^\circ$):", r"$e^{-j180^\circ}=-1$"),
         (r"cổng không thêm dây ($\theta=0$):", r"$1$")]
y = 5.65
for a, b in cases:
    T(ax, xr + 0.3, y, a, fs=11, ha="left"); T(ax, xr + 7.3, y, b, fs=12, ha="left")
    y -= 0.8
T(ax, xr, y - 0.15, r"Dịch mặt phẳng ra ngoài: $\theta>0$. Dịch vào trong: $\theta<0$.", fs=10.5, ha="left", color=INK2)
T(ax, xr, y - 0.8, r"$|S|$ không đổi: phối hợp vẫn phối hợp, cách ly vẫn cách ly.", fs=10.5, ha="left", color=INK2)
save(fig, "s-2-dich-mat-phang.png")

# ====================================================================== s-2-wilkinson-bai-mau
fig = plt.figure(figsize=(13.5, 11.4))
gs = fig.add_gridspec(2, 1, height_ratios=[1.3, 0.95], hspace=0.10)
ax = panel(fig.add_subplot(gs[0]), (0, 26), (-1.9, 8.9),
           r"(a) Bài mẫu (review tr. 8): Wilkinson $Z_0$ = 50 Ω, sóng tới P1 = 2 mW, hai tải không phối hợp")
yc = 3.6
source(ax, (1.0, yc - 1.15), r=0.4)
wire(ax, (1.0, yc - 0.75), (1.0, yc), (4.2, yc)); ground(ax, (1.0, yc - 1.55))
resistor(ax, (2.4, yc)); T(ax, 2.4, yc - 0.3, "50 Ω", fs=10, va="top")
T(ax, 1.55, yc - 1.75, "nguồn phối hợp", fs=9.5, color=INK2, ha="left", va="top")
# Wilkinson drawn as a black box: the problem gives only [S]
wire(ax, (4.2, yc), (5.6, yc)); terminal(ax, (4.2, yc))
T(ax, 4.2, yc + 0.38, "P1", fs=11.5, bold=True, va="bottom")
box(ax, 5.6, yc - 2.6, 5.4, 5.2, None)
T(ax, 8.3, yc + 0.9, "Wilkinson", fs=12, bold=True)
T(ax, 8.3, yc - 0.4, r"$[S]=\dfrac{-j}{\sqrt{2}}$(0 1 1; 1 0 0; 1 0 0)", fs=10)
T(ax, 8.3, yc - 1.4, "(đề cho sẵn)", fs=9.5, color=INK2)
k = {"p2": (12.4, yc + 1.9), "p3": (12.4, yc - 1.9)}
for q in (k["p2"], k["p3"]):
    wire(ax, (11.0, q[1]), q); terminal(ax, q)
T(ax, 12.4, yc + 1.9 + 0.38, "P2", fs=11.5, bold=True, va="bottom")
T(ax, 12.4, yc - 1.9 - 0.38, "P3", fs=11.5, bold=True, va="top")
# P1 waves
arrow(ax, (1.3, 4.45), (3.9, 4.45), BLUE)
T(ax, 2.6, 4.7, r"$a_1$: 2 mW", fs=11, color=BLUE, va="bottom")
arrow(ax, (3.9, 5.75), (1.3, 5.75), ORANGE)
T(ax, 2.6, 6.0, r"$b_1$ về P1: 6,92 µW", fs=11, color=ORANGE, va="bottom")
# loads
xL = 17.2
for (p, zl, g, sgn) in ((k["p2"], "50 + j25 Ω", r"$\Gamma_2$ = 0,243∠76,0°", 1), (k["p3"], "50 − j25 Ω", r"$\Gamma_3$ = 0,243∠−76,0°", -1)):
    wire(ax, p, (xL, p[1]), (xL, p[1] - 0.45))
    box(ax, xL - 0.45, p[1] - 1.45, 0.9, 1.0, None, fc="white")
    T(ax, xL, p[1] - 0.95, r"$Z_L$", fs=10.5, bold=False)
    wire(ax, (xL, p[1] - 1.45), (xL, p[1] - 1.6)); ground(ax, (xL, p[1] - 1.6))
    lab = "2" if sgn > 0 else "3"
    T(ax, xL + 0.7, p[1] - 0.25, rf"$Z_{{L{lab}}}$ = " + zl, fs=11, ha="left")
    T(ax, xL + 0.7, p[1] - 0.95, g, fs=11, ha="left")
p2, p3 = k["p2"], k["p3"]
arrow(ax, (p2[0] + 0.4, p2[1] + 0.95), (xL - 0.6, p2[1] + 0.95), ORANGE)
T(ax, (p2[0] + xL) / 2, p2[1] + 1.2, r"$b_2$: 1 mW", fs=11, color=ORANGE, va="bottom")
arrow(ax, (xL - 0.6, p2[1] + 2.2), (p2[0] + 0.4, p2[1] + 2.2), BLUE)
T(ax, (p2[0] + xL) / 2, p2[1] + 2.45, r"$a_2=\Gamma_2 b_2$", fs=11, color=BLUE, va="bottom")
arrow(ax, (p3[0] + 0.4, p3[1] - 0.95), (xL - 0.6, p3[1] - 0.95), ORANGE)
T(ax, (p3[0] + xL) / 2, p3[1] - 1.2, r"$b_3$: 1 mW", fs=11, color=ORANGE, va="top")
arrow(ax, (xL - 0.6, p3[1] - 2.2), (p3[0] + 0.4, p3[1] - 2.2), BLUE)
T(ax, (p3[0] + xL) / 2, p3[1] - 2.45, r"$a_3=\Gamma_3 b_3$", fs=11, color=BLUE, va="top")
T(ax, 0.2, -1.45, r"Hai sóng dội $a_2$, $a_3$ chỉ ra được P1 và cộng lại: $\Gamma_{in}=-0{,}0588$, công suất về P1 = 6,92 µW", fs=10.5, ha="left")

ax = panel(fig.add_subplot(gs[1]), (0, 26), (-1.0, 6.6),
           r"(b) Thêm dây $Z_0$ = 50 Ω dài $\lambda/2$ ở P1: mặt phẳng cổng 1 dời ra P1'")
yc = 3.0
terminal(ax, (1.0, yc)); T(ax, 1.0, yc + 0.38, "P1'", fs=11.5, bold=True, va="bottom")
strip(ax, 1.0, 5.6, yc, w=0.34)
T(ax, 3.3, yc + 0.4, r"dây $\lambda/2$, 50 Ω", fs=10.5, va="bottom")
T(ax, 3.3, yc - 0.4, r"$\theta_1=180^\circ$", fs=10.5, va="top")
plane(ax, 5.6, yc - 1.0, yc + 1.0)
T(ax, 5.6, yc - 1.1, "P1 cũ", fs=9.5, color=INK2, va="top")
box(ax, 5.6, yc - 2.2, 4.6, 4.4, None)
T(ax, 7.9, yc + 0.5, "Wilkinson", fs=12, bold=True)
T(ax, 7.9, yc - 0.5, "[S] cũ", fs=11)
for yy, nm, va in ((yc + 1.5, "P2", "bottom"), (yc - 1.5, "P3", "top")):
    wire(ax, (10.2, yy), (11.4, yy)); terminal(ax, (11.4, yy))
    T(ax, 11.4, yy + (0.38 if va == "bottom" else -0.38), nm, fs=11.5, bold=True, va=va)
xr = 14.6
T(ax, xr, 5.6, r"$S'_{ij}=S_{ij}\,e^{-j(\theta_i+\theta_j)}$ với $\theta_1=180^\circ$, $\theta_2=\theta_3=0$:", fs=11.5, ha="left")
T(ax, xr + 0.3, 4.6, r"$S'_{11}=S_{11}\,e^{-j360^\circ}=0$", fs=11.5, ha="left")
T(ax, xr + 0.3, 3.7, r"$S'_{21}=S'_{31}=S_{21}\,e^{-j180^\circ}=-S_{21}$", fs=11.5, ha="left")
T(ax, xr + 0.3, 2.8, r"$S'_{23}=S_{23}=0$  (dây không nằm trên đường P2–P3)", fs=11.5, ha="left")
matrix(ax, xr + 2.55, 1.45, [["0", "1", "1"], ["1", "0", "0"], ["1", "0", "0"]], prefix=r"$[S']=\dfrac{+j}{\sqrt{2}}$",
       suffix=r"$=-[S]$", fs=11.5, cw=0.7, rh=0.5)
T(ax, xr, 0.15, r"Cách ly P2–P3 không đổi: $|S'_{23}|=|S_{23}|=0$.", fs=11, ha="left", color="#008f73")
save(fig, "s-2-wilkinson-bai-mau.png")

# ====================================================================== s-hk241-c2
fig = plt.figure(figsize=(13.5, 6.2))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.35], wspace=0.06)


def delta(ax, xl=2.6, xr=7.8, yt=5.0, yb=1.0, xp=9.8):
    wire(ax, (xl, yt), (xl, yb))
    wire(ax, (xl, yt), (xr, yt)); wire(ax, (xl, yb), (xr, yb)); wire(ax, (xr, yt), (xr, yb))
    resistor(ax, ((xl + xr) / 2, yt), L=1.3); T(ax, (xl + xr) / 2, yt + 0.3, "R", fs=12, va="bottom")
    resistor(ax, ((xl + xr) / 2, yb), L=1.3); T(ax, (xl + xr) / 2, yb - 0.3, "R", fs=12, va="top")
    resistor(ax, (xr, (yt + yb) / 2), vertical=True, L=1.3); T(ax, xr + 0.3, (yt + yb) / 2, "R", fs=12, ha="left")
    ym = (yt + yb) / 2
    dot(ax, (xl, ym)); dot(ax, (xr, yt)); dot(ax, (xr, yb))
    wire(ax, (xr, yt), (xp, yt)); wire(ax, (xr, yb), (xp, yb))
    return ym


def port(ax, p, name, side="left", fs=11):
    terminal(ax, p)
    x, y = p
    ground(ax, (x, y - 0.55), s=0.2)
    wire(ax, (x, y - 0.12), (x, y - 0.55), lw=1.2, ls=(0, (2, 2)), color=AUX)
    if side == "left":
        T(ax, x - 0.3, y + 0.1, name, fs=fs, ha="right", va="bottom", bold=True)
    else:
        T(ax, x + 0.3, y + 0.1, name, fs=fs, ha="left", va="bottom", bold=True)


ax = panel(fig.add_subplot(gs[0]), (-0.6, 12.6), (-2.0, 6.6), "(a) Mạng hình Δ, $R_0$ = 50 Ω")
ax.set_anchor("N")
ym = delta(ax)
wire(ax, (0.8, ym), (2.6, ym))
port(ax, (0.8, ym), "P1")
port(ax, (9.8, 5.0), "P2", side="right")
port(ax, (9.8, 1.0), "P3", side="right")
T(ax, 2.3, -1.0, "Tìm R để", fs=11.5, ha="right")
matrix(ax, 4.55, -1.0, [["0", "1", "1"], ["1", "0", "1"], ["1", "1", "0"]], prefix=r"$[S]=\dfrac{1}{2}$", fs=11.5, cw=0.65, rh=0.48)

ax = panel(fig.add_subplot(gs[1]), (-4.6, 15.4), (-2.0, 6.6), r"(c) Thêm cáp $\lambda/4$, 50 Ω ở P1 và P3")
ax.set_anchor("N")
ym = delta(ax)
wire(ax, (0.8, ym), (2.6, ym))
strip(ax, -3.2, 0.8, ym, w=0.3)
T(ax, -1.2, ym + 0.35, r"$\lambda/4$, 50 Ω", fs=10.5, va="bottom")
plane(ax, 0.8, ym - 1.0, ym + 1.0)
T(ax, 0.8, ym - 1.1, "P1 cũ", fs=9.5, color=INK2, va="top")
port(ax, (-3.2, ym), "P1'")
strip(ax, 9.8, 13.8, 1.0, w=0.3)
T(ax, 11.8, 1.35, r"$\lambda/4$, 50 Ω", fs=10.5, va="bottom")
plane(ax, 9.8, 0.0, 2.3)
T(ax, 9.8, 2.4, "P3 cũ", fs=9.5, color=INK2, va="bottom")
port(ax, (13.8, 1.0), "P3'", side="right")
port(ax, (9.8, 5.0), "P2' (= P2)", side="right")
T(ax, 5.2, -1.0, "Cổng mới: P1', P2' (= P2), P3'. R giữ giá trị ở (a). Tìm [S'].", fs=11)
save(fig, "s-hk241-c2.png")

# ====================================================================== s-hk242-c2
fig = plt.figure(figsize=(13.5, 9.0))
gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.0], hspace=0.12)
ax = panel(fig.add_subplot(gs[0]), (0, 26), (-0.4, 6.4),
           r"(a) Wilkinson $Z_0$ = 75 Ω: P1 có điện áp $V_1=2\angle 0^\circ$ V (biên độ), P2 và P3 gắn tải 75 Ω")
yc = 3.0
source(ax, (1.2, yc - 1.1), r=0.4); ground(ax, (1.2, yc - 1.5))
wire(ax, (1.2, yc - 0.7), (1.2, yc), (5.0, yc))
T(ax, 1.75, yc - 1.1, "nguồn", fs=10, color=INK2, ha="left")
T(ax, 5.0, yc - 0.45, r"$V_1=2\angle 0^\circ$ V", fs=11, va="top", color=BLUE)
k = wilkinson(ax, 5.0, yc, arm=4.6, dy=1.7, feed=1.6, arm_lab=r"$\lambda/4$, $75\sqrt{2}$ Ω", r_lab="150 Ω")
for p, nm in ((k["p2"], "RL2"), (k["p3"], "RL3")):
    wire(ax, p, (15.6, p[1]), (15.6, p[1] - 0.3))
    resistor(ax, (15.6, p[1] - 0.85), vertical=True, L=0.9)
    wire(ax, (15.6, p[1] - 1.3), (15.6, p[1] - 1.4)); ground(ax, (15.6, p[1] - 1.4), s=0.2)
    T(ax, 15.95, p[1] - 0.85, nm + " = 75 Ω", fs=11, ha="left")
T(ax, 19.4, 3.0, "Tìm điện áp và công suất\ntrên RL2, RL3.", fs=11, ha="left")

ax = panel(fig.add_subplot(gs[1]), (0, 26), (-0.4, 6.4),
           r"(b) Mỗi cổng P2, P3 nối thêm dây 75 Ω dài $\lambda/2$; cổng mới ở đầu kia của dây")
yc = 3.0
k = wilkinson(ax, 2.0, yc, arm=4.6, dy=1.7, feed=1.6, arm_lab="", r_lab="150 Ω", names=("P1", "", ""))
for p, nm in ((k["p2"], "P2'"), (k["p3"], "P3'")):
    strip(ax, p[0], p[0] + 4.6, p[1], w=0.34)
    plane(ax, p[0], p[1] - 0.6, p[1] + 0.6)
    T(ax, p[0] - 0.15, p[1] + (0.45 if nm == "P2'" else -0.45), nm[:2] + " cũ", fs=9.5, color=INK2, ha="right",
      va="bottom" if nm == "P2'" else "top")
    terminal(ax, (p[0] + 4.6, p[1]))
    T(ax, p[0] + 4.6, p[1] + (0.38 if nm == "P2'" else -0.38), nm, fs=11.5, bold=True,
      va="bottom" if nm == "P2'" else "top")
    T(ax, p[0] + 2.3, p[1] + (0.35 if nm == "P2'" else -0.35), r"$\lambda/2$, 75 Ω", fs=10.5,
      va="bottom" if nm == "P2'" else "top")
T(ax, 19.4, 3.0, "Tìm [S'] của mạng 3 cửa mới\n(cổng P1, P2', P3').", fs=11, ha="left")
save(fig, "s-hk242-c2.png")
