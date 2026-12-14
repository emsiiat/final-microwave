"""Figures for 03d: resistive divider (worked example), Wilkinson even/odd modes, 90-degree branch-line hybrid,
exam figures HK243 C2 (hybrid as a variable attenuator) and HK242 C1 (two lambda/2 cables)."""
from sdraw import *

GREEN = "#008f73"


def gnd_load(ax, p, lab, L=1.0, side="right", fs=10.5, drop=0.35):
    """Resistor from node p down to ground."""
    x, y = p
    wire(ax, (x, y), (x, y - drop))
    resistor(ax, (x, y - drop - L / 2), vertical=True, L=L)
    wire(ax, (x, y - drop - L), (x, y - drop - L - 0.15))
    ground(ax, (x, y - drop - L - 0.15), s=0.2)
    if lab:
        T(ax, x + (0.3 if side == "right" else -0.3), y - drop - L / 2, lab, fs=fs,
          ha="left" if side == "right" else "right")


# ====================================================================== s-3-chia-dien-tro
fig = plt.figure(figsize=(13.5, 6.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.5, 1.0], wspace=0.06)
ax = panel(fig.add_subplot(gs[0]), (0, 16.6), (-1.9, 7.4),
           r"(a) Bài mẫu: mạch chia hình Y, $R=Z_0/3$, nguồn $V_s$ = 2 V (đỉnh)")
ax.set_anchor("N")
ym = 3.4
source(ax, (0.9, ym - 1.0), r=0.4); ground(ax, (0.9, ym - 1.4))
wire(ax, (0.9, ym - 0.6), (0.9, ym), (6.6, ym))
T(ax, 0.4, ym - 1.0, "2 V", fs=10.5, ha="right")
resistor(ax, (2.1, ym)); T(ax, 2.1, ym + 0.3, "50 Ω", fs=10, va="bottom")
terminal(ax, (3.4, ym)); T(ax, 3.4, ym - 0.35, "P1", fs=11, bold=True, va="top")
resistor(ax, (5.0, ym)); T(ax, 5.0, ym + 0.3, "R", fs=11.5, va="bottom")
dot(ax, (6.6, ym))
wire(ax, (6.6, ym), (6.6, ym + 2.0), (11.4, ym + 2.0)); wire(ax, (6.6, ym), (6.6, ym - 2.0), (11.4, ym - 2.0))
resistor(ax, (8.4, ym + 2.0)); T(ax, 8.4, ym + 2.3, "R", fs=11.5, va="bottom")
resistor(ax, (8.4, ym - 2.0)); T(ax, 8.4, ym - 2.3, "R", fs=11.5, va="top")
terminal(ax, (10.0, ym + 2.0)); T(ax, 10.0, ym + 2.35, "P2", fs=11, bold=True, va="bottom")
terminal(ax, (10.0, ym - 2.0)); T(ax, 10.0, ym - 2.35, "P3", fs=11, bold=True, va="top")
gnd_load(ax, (11.4, ym + 2.0), "50 Ω", L=0.9)
gnd_load(ax, (11.4, ym - 2.0), "50 Ω", L=0.9)
T(ax, 3.4, ym + 0.9, r"$V_1$ = 1 V", fs=10.5, color=BLUE)
T(ax, 6.85, ym + 0.05, "0,667 V", fs=10.5, color=INK2, ha="left")
T(ax, 10.0, ym + 1.45, r"$V_2$ = 0,5 V", fs=10.5, color=ORANGE, va="top")
T(ax, 10.0, ym - 1.45, r"$V_3$ = 0,5 V", fs=10.5, color=ORANGE, va="bottom")
T(ax, 12.7, ym + 0.55, r"Nhìn vào P1:", fs=11, ha="left", bold=True)
T(ax, 12.7, ym - 0.2, r"$Z_{in}=R+\dfrac{R+Z_0}{2}$", fs=12, ha="left")
T(ax, 12.7, ym - 1.75, r"$=Z_0\ \Rightarrow\ R=\dfrac{Z_0}{3}$", fs=12, ha="left")
T(ax, 0.2, -0.85, r"R = 16,7 Ω.  $S_{11}=0$,  $S_{21}=2V_2/V_s=0{,}5$.", fs=10.5, ha="left")
T(ax, 0.2, -1.55, r"Mạch đối xứng: $[S]=\frac{1}{2}\times$(0 trên đường chéo, 1 ngoài chéo).",
  fs=10.5, ha="left")

ax = panel(fig.add_subplot(gs[1]), (0, 10.4), (-1.9, 7.4), "(b) 10 mW tới P1 đi đâu?")
ax.set_anchor("N")
x0, W = 0.4, 9.6
ax.add_patch(Rectangle((x0, 5.2), W, 0.8, fc=BLUE, ec="none"))
T(ax, x0 + W / 2, 5.6, "tới P1: 10 mW", fs=11, color="white", bold=True)
fr = [0.25, 0.25, 0.5]
cols = [ORANGE, ORANGE, "#bdbdbd"]
labs = ["P2: 2,5", "P3: 2,5", "3 điện trở: 5 mW"]
xs = x0
for f, c, l in zip(fr, cols, labs):
    ax.add_patch(Rectangle((xs, 3.4), W * f, 0.8, fc=c, ec="white", lw=1.5))
    T(ax, xs + W * f / 2, 3.8, l, fs=10.5, color="white" if c == ORANGE else INK, bold=True)
    xs += W * f
T(ax, x0, 2.6, r"$|S_{21}|^2=|S_{31}|^2=\frac{1}{4}$: mỗi ngõ ra $-6$ dB.", fs=11, ha="left")
T(ax, x0, 1.7, "Một nửa công suất thành nhiệt.", fs=11, ha="left")
T(ax, x0, 0.8, r"Ngõ ra không cách ly: $S_{23}=\frac{1}{2}$.", fs=11, ha="left")
T(ax, x0, -0.1, "Đổi lại: phối hợp cả 3 cổng, rộng băng,", fs=11, ha="left", color=INK2)
T(ax, x0, -0.8, "rẻ (chỉ 3 điện trở).", fs=11, ha="left", color=INK2)
save(fig, "s-3-chia-dien-tro.png")

# ====================================================================== s-3-wilkinson
fig = plt.figure(figsize=(13.5, 11.0))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], hspace=0.12, wspace=0.08)
ax = panel(fig.add_subplot(gs[0, :]), (0, 26), (-0.9, 7.0),
           "(a) Wilkinson chia đều: hai nhánh λ/4 trở kháng $\\sqrt{2}Z_0$, điện trở $R=2Z_0$ nối giữa P2 và P3")
yc = 3.2
k = wilkinson(ax, 2.0, yc, arm=5.6, dy=1.9, feed=1.8, arm_lab=r"$\lambda/4$,  $\sqrt{2}Z_0$ (70,7 Ω)", r_lab="")
T(ax, k["xe"] + 0.3, yc + 0.55, r"$R=2Z_0$", fs=10.5, ha="left")
wire(ax, (0.8, yc), (12.8, yc), color=AUX, lw=1.2, ls=(0, (8, 3, 2, 3)), z=2)
T(ax, 0.8, yc - 0.3, "trục đối xứng", fs=9.5, color=INK2, ha="left", va="top")
xr = 14.6
T(ax, xr, 5.9, "Vào ở P1:", fs=11, ha="left", bold=True)
T(ax, xr + 0.3, 5.1, r"chia đều, cùng pha: $S_{21}=S_{31}=-j/\sqrt{2}$ (0,707∠−90°)", fs=11, ha="left")
T(ax, xr + 0.3, 4.35, "hai đầu R cùng điện áp → không có dòng qua R → không tổn hao", fs=10.5, ha="left", color=INK2)
T(ax, xr, 3.3, "Vào ở P2:", fs=11, ha="left", bold=True)
T(ax, xr + 0.3, 2.5, r"một nửa ra P1, một nửa nóng ở R, P3 không nhận gì: $S_{32}=0$", fs=11, ha="left")
T(ax, xr, 1.45, "Cả 3 cổng phối hợp:", fs=11, ha="left", bold=True)
T(ax, xr + 0.3, 0.65, r"$S_{11}=S_{22}=S_{33}=0$", fs=11.5, ha="left")
T(ax, xr + 0.3, -0.35, r"$[S]=\dfrac{-j}{\sqrt{2}}$ (hàng 1: 0 1 1; hàng 2: 1 0 0; hàng 3: 1 0 0)", fs=11, ha="left")

# (b) even mode
ax = panel(fig.add_subplot(gs[1, 0]), (0, 12.6), (-2.6, 6.6), "(b) Chế độ chẵn: P2, P3 được kích cùng pha (+V, +V)")
ax.set_anchor("N")
yl = 3.4
gnd_load(ax, (1.6, yl), r"$2Z_0$", L=1.0, side="left", drop=0.3)
dot(ax, (1.6, yl))
strip(ax, 1.6, 7.6, yl, w=0.24)
T(ax, 4.6, yl + 0.35, r"$\lambda/4$,  $\sqrt{2}Z_0$", fs=11, va="bottom")
dot(ax, (7.6, yl))
wire(ax, (7.6, yl), (7.6, yl - 0.3)); resistor(ax, (7.6, yl - 0.9), vertical=True, L=0.9)
wire(ax, (7.6, yl - 1.35), (7.6, yl - 1.7)); terminal(ax, (7.6, yl - 1.7))
T(ax, 7.95, yl - 0.9, r"$R/2$", fs=11, ha="left")
T(ax, 7.95, yl - 1.8, "hở: I = 0", fs=10.5, ha="left", color=GREEN)
wire(ax, (7.6, yl), (10.6, yl)); terminal(ax, (10.6, yl))
T(ax, 10.6, yl + 0.35, "P2", fs=11.5, bold=True, va="bottom")
arrow(ax, (10.3, yl + 1.25), (8.0, yl + 1.25), INK, lw=1.5, ms=12)
T(ax, 9.15, yl + 1.5, r"$Z_{in}$", fs=11.5, va="bottom")
T(ax, 1.25, yl - 2.0, "nửa của\n$Z_0$ ở P1", fs=9.5, color=INK2, ha="right", va="top")
T(ax, 0.2, -0.3, "Trục đối xứng hở mạch: không có dòng qua R.", fs=10.5, ha="left")
T(ax, 0.2, -1.1, r"Dây λ/4 biến $2Z_0$ thành $(\sqrt{2}Z_0)^2/2Z_0=Z_0$: P2 phối hợp.", fs=10.5, ha="left")
T(ax, 0.2, -1.9, "Sóng chẵn đi trọn ra P1; R không nhận gì.", fs=10.5, ha="left", color=GREEN)

# (c) odd mode
ax = panel(fig.add_subplot(gs[1, 1]), (0, 12.6), (-2.6, 6.6), "(c) Chế độ lẻ: P2, P3 được kích ngược pha (+V, −V)")
ax.set_anchor("N")
dot(ax, (1.6, yl))
wire(ax, (1.6, yl), (1.6, yl - 0.6)); ground(ax, (1.6, yl - 0.6), s=0.2)
T(ax, 1.25, yl - 1.0, "nối tắt\n(đất ảo)", fs=9.5, color=INK2, ha="right", va="top")
strip(ax, 1.6, 7.6, yl, w=0.24)
T(ax, 4.6, yl + 0.35, r"$\lambda/4$,  $\sqrt{2}Z_0$", fs=11, va="bottom")
gnd_load(ax, (7.6, yl), r"$R/2=Z_0$", L=1.0, drop=0.3)
dot(ax, (7.6, yl))
wire(ax, (7.6, yl), (10.6, yl)); terminal(ax, (10.6, yl))
T(ax, 10.6, yl + 0.35, "P2", fs=11.5, bold=True, va="bottom")
arrow(ax, (10.3, yl + 1.25), (8.0, yl + 1.25), INK, lw=1.5, ms=12)
T(ax, 9.15, yl + 1.5, r"$Z_{in}$", fs=11.5, va="bottom")
T(ax, 0.2, -0.3, "Trục đối xứng là đất ảo (V = 0).", fs=10.5, ha="left")
T(ax, 0.2, -1.1, r"Dây λ/4 nối tắt nhìn từ P2 là hở: P2 chỉ thấy $R/2=Z_0$.", fs=10.5, ha="left")
T(ax, 0.2, -1.9, "Sóng lẻ nóng hết ở R; P1 không nhận gì.", fs=10.5, ha="left", color="#b03a00")
save(fig, "s-3-wilkinson.png")

# ====================================================================== s-3-hybrid
fig = plt.figure(figsize=(13.5, 6.4))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.05], wspace=0.05)
ax = panel(fig.add_subplot(gs[0]), (-0.4, 13.0), (-1.6, 7.4), "(a) Hybrid 90° kiểu branch-line (mạch dải)")
ax.set_anchor("N")
X1, X2, Yt, Yb = 3.4, 9.4, 5.2, 1.0
strip(ax, X1, X2, Yt, w=0.46); strip(ax, X1, X2, Yb, w=0.46)
vstrip(ax, Yb, Yt, X1, w=0.3); vstrip(ax, Yb, Yt, X2, w=0.3)
for (xa, xb, y) in ((0.9, X1, Yt), (0.9, X1, Yb), (X2, 11.9, Yt), (X2, 11.9, Yb)):
    strip(ax, xa, xb, y, w=0.3)
for (x, y, n) in ((0.9, Yt, "1"), (11.9, Yt, "2"), (11.9, Yb, "3"), (0.9, Yb, "4")):
    terminal(ax, (x, y))
    T(ax, x + (-0.35 if x < 5 else 0.35), y, n, fs=14, bold=True, ha="right" if x < 5 else "left")
T(ax, (X1 + X2) / 2, Yt + 0.45, r"$\lambda/4$,  $Z_0/\sqrt{2}$ = 35,4 Ω", fs=11, va="bottom")
T(ax, (X1 + X2) / 2, Yb - 0.45, r"$\lambda/4$,  $Z_0/\sqrt{2}$ = 35,4 Ω", fs=11, va="top")
T(ax, X1 + 0.35, (Yt + Yb) / 2, "λ/4\n$Z_0$", fs=11, ha="left")
T(ax, X2 - 0.35, (Yt + Yb) / 2, "λ/4\n$Z_0$", fs=11, ha="right")
T(ax, 0.9, Yt + 0.85, "vào", fs=10.5, color=BLUE)
arrow(ax, (0.2, Yt + 0.5), (1.9, Yt + 0.5), BLUE, lw=1.8, ms=13)
T(ax, 11.9, Yt + 1.3, "0,707∠−90°", fs=10.5, color=ORANGE)
T(ax, 11.9, Yt + 0.75, "(nửa công suất)", fs=9.5, color=INK2)
T(ax, 11.9, Yb - 0.75, "0,707∠−180°", fs=10.5, color=ORANGE)
T(ax, 11.9, Yb - 1.3, "(nửa công suất)", fs=9.5, color=INK2)
T(ax, 0.9, Yb - 0.75, "0: cách ly", fs=10.5, color=GREEN)

ax = panel(fig.add_subplot(gs[1]), (0, 13.6), (-1.6, 7.4), "(b) Ma trận S (Pozar 7.59, giống đề HK243)")
ax.set_anchor("N")
matrix(ax, 3.4, 5.0, [["0", "j", "1", "0"], ["j", "0", "0", "1"], ["1", "0", "0", "j"], ["0", "1", "j", "0"]],
       prefix=r"$[S]=\dfrac{-1}{\sqrt{2}}$", fs=12.5, cw=0.8, rh=0.62)
T(ax, 7.4, 6.05, "cột j = cổng vào", fs=9.5, color=INK2, ha="left")
T(ax, 7.4, 5.5, "hàng i = cổng ra", fs=9.5, color=INK2, ha="left")
notes = [
    (r"• Vào cổng 1: ra 2 ($-j/\sqrt{2}$) và 3 ($-1/\sqrt{2}$), cổng 4 cách ly.", INK),
    ("• Hai ngõ ra lệch pha 90°: tên gọi \"hybrid 90°\".", INK),
    ("• Cặp cách ly: 1–4 và 2–3. Đường chéo = 0: phối hợp.", INK),
    ("• Không tổn hao: mỗi cột có tổng |S|² = 1/2 + 1/2 = 1.", INK),
    ("• Thuận nghịch: S đối xứng qua đường chéo.", INK),
]
y = 2.65
for s_, c in notes:
    T(ax, 0.3, y, s_, fs=10.5, ha="left", color=c)
    y -= 0.82
save(fig, "s-3-hybrid.png")

# ====================================================================== s-hk243-c2 (problem only)
fig, ax = plt.subplots(figsize=(13.0, 4.6))
panel(ax, (0, 26), (-1.5, 7.2), "HK243 C2: hybrid 90° làm bộ suy hao thay đổi được (cổng 2 và 3 gắn hai tải $Z_L$ giống nhau)")
box(ax, 8.0, 0.4, 5.6, 5.6, None)
T(ax, 10.8, 3.6, "Hybrid 90°", fs=13, bold=True); T(ax, 10.8, 2.7, "[S]", fs=12)
for (y, n, side) in ((4.9, "Port 1", "L"), (1.5, "Port 4", "L"), (4.9, "Port 2", "R"), (1.5, "Port 3", "R")):
    if side == "L":
        wire(ax, (4.6, y), (8.0, y)); terminal(ax, (4.6, y)); T(ax, 6.3, y + 0.3, n, fs=11, va="bottom")
    else:
        wire(ax, (13.6, y), (17.6, y)); terminal(ax, (15.4, y)); T(ax, 14.5, y + 0.3, n, fs=11, va="bottom")
        gnd_load(ax, (17.6, y), r"$Z_L$", L=1.0, drop=0.25)
        arrow(ax, (16.9, y - 0.55), (15.9, y - 0.55), BLUE, lw=1.4, ms=11)
        T(ax, 16.4, y - 0.8, r"$\Gamma$", fs=11.5, color=BLUE, va="top")
arrow(ax, (1.6, 4.9), (4.2, 4.9), BLUE); T(ax, 1.4, 4.9, "In", fs=12, ha="right", color=BLUE)
arrow(ax, (4.2, 1.5), (1.6, 1.5), ORANGE); T(ax, 1.4, 1.5, "Out", fs=12, ha="right", color=ORANGE)
matrix(ax, 22.2, 3.3, [["0", "j", "1", "0"], ["j", "0", "0", "1"], ["1", "0", "0", "j"], ["0", "1", "j", "0"]],
       prefix=r"$[S]=-\dfrac{1}{\sqrt{2}}$", fs=11.5, cw=0.75, rh=0.6)
T(ax, 0.2, -1.05, r"(a) S của mạng 2 cửa (1, 4) theo $Z_L$.  (b) $V_S$ = 1 V, $Z_S$ = 50 Ω, tải $Z_4$ = 100 Ω: tìm $Z_L$ cho suy hao 3 dB; công suất trên $Z_4$.",
  fs=10.5, ha="left")
save(fig, "s-hk243-c2.png")

# ====================================================================== s-hk243-c2-duong-di (solution picture)
fig = plt.figure(figsize=(13.5, 6.6))
gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.1], wspace=0.05)
ax = panel(fig.add_subplot(gs[0]), (0, 13.0), (-1.4, 7.6), r"(a) Đường đi của sóng vào cổng 1 ($a_1$)")
ax.set_anchor("N")
box(ax, 3.6, 0.6, 4.2, 5.6, None); T(ax, 4.0, 1.15, "Hybrid 90°", fs=11, bold=True, ha="left")
for y in (5.1, 1.7):
    wire(ax, (1.2, y), (3.6, y)); terminal(ax, (1.2, y))
    wire(ax, (7.8, y), (10.4, y)); terminal(ax, (10.4, y))
    wire(ax, (10.4, y), (11.4, y)); gnd_load(ax, (11.4, y), r"$Z_L$", L=0.8, drop=0.2)
T(ax, 1.2, 5.5, "1", fs=13, bold=True, va="bottom"); T(ax, 1.2, 1.3, "4", fs=13, bold=True, va="top")
T(ax, 10.4, 5.5, "2", fs=13, bold=True, va="bottom"); T(ax, 10.4, 1.3, "3", fs=13, bold=True, va="top")
# outgoing from 1 to 2 and 3
arrow(ax, (4.0, 5.1), (7.4, 5.1), ORANGE, lw=2.0, ms=14, rad=0.0)
arrow(ax, (4.0, 5.0), (7.4, 1.9), ORANGE, lw=2.0, ms=14)
T(ax, 5.7, 5.45, r"$-j/\sqrt{2}$", fs=11, color=ORANGE, va="bottom")
T(ax, 6.25, 3.75, r"$-1/\sqrt{2}$", fs=11, color=ORANGE, ha="left")
T(ax, 9.1, 6.35, r"dội: $\times\Gamma$", fs=11, color=BLUE)
T(ax, 9.1, 0.0, r"dội: $\times\Gamma$", fs=11, color=BLUE)
T(ax, 0.2, -0.9, "Hai tải giống nhau nên hai sóng dội về có cùng Γ.", fs=10.5, ha="left", color=INK2)

ax = panel(fig.add_subplot(gs[1]), (0, 14.6), (-1.4, 7.6), "(b) Hai sóng dội về gặp nhau ở cổng 4 và cổng 1")
ax.set_anchor("N")
rows = [
    ("", "đi qua cổng 2", "đi qua cổng 3", "tổng"),
    ("ra cổng 4", r"$(-\frac{j}{\sqrt{2}})\Gamma(-\frac{1}{\sqrt{2}})=\frac{j\Gamma}{2}$",
     r"$(-\frac{1}{\sqrt{2}})\Gamma(-\frac{j}{\sqrt{2}})=\frac{j\Gamma}{2}$", r"$j\Gamma$"),
    ("về cổng 1", r"$(-\frac{j}{\sqrt{2}})\Gamma(-\frac{j}{\sqrt{2}})=-\frac{\Gamma}{2}$",
     r"$(-\frac{1}{\sqrt{2}})\Gamma(-\frac{1}{\sqrt{2}})=+\frac{\Gamma}{2}$", r"$0$"),
]
xs_ = [0.2, 2.9, 7.7, 12.6]
y = 6.3
for i, r in enumerate(rows):
    for j, c in enumerate(r):
        col = INK2 if i == 0 else (GREEN if j == 3 else INK)
        T(ax, xs_[j] + (0 if j == 0 else 0.0), y, c, fs=10.5 if i == 0 else 11.5, ha="left", color=col,
          bold=(i == 0 or j == 0))
    y -= 1.45
T(ax, 0.2, 1.65, r"Cổng 4: hai đường cùng pha, cộng lại $\Rightarrow S_{41}=j\Gamma$.", fs=11, ha="left")
T(ax, 0.2, 0.85, r"Cổng 1: hai đường ngược pha, triệt nhau $\Rightarrow S_{11}=0$ với mọi $Z_L$.", fs=11, ha="left")
T(ax, 0.2, -0.05, r"(Mỗi hệ số: ra khỏi hybrid × dội ở tải × đi tiếp qua hybrid.)", fs=10.5, ha="left", color=INK2)
T(ax, 0.2, -0.85, r"Tương tự vào ở 4: $S_{14}=j\Gamma$, $S_{44}=0$.", fs=11, ha="left")
save(fig, "s-hk243-c2-duong-di.png")

# ====================================================================== s-3-cap-lambda2 (HK242 C1, problem only)
fig, ax = plt.subplots(figsize=(13.0, 6.2))
panel(ax, (0, 22), (-1.4, 8.6), "HK242 C1: hai cáp đồng trục $l_1=l_2=\\lambda/2$, trở kháng đặc tính $R_o$; vỏ cáp nối đất")
y1, y2, yo = 4.6, 2.0, 6.8
xi = 6.0
for (yy, nm, vv) in ((y1, "Input1", "V1"), (y2, "Input2", "V2")):
    source(ax, (1.0, yy - 0.9), r=0.4); ground(ax, (1.0, yy - 1.3))
    wire(ax, (1.0, yy - 0.5), (1.0, yy), (xi, yy))
    T(ax, 0.45, yy - 0.9, vv, fs=11.5, ha="right")
    resistor(ax, (2.8, yy)); T(ax, 2.8, yy + 0.3, r"$2R_o$", fs=11, va="bottom")
    terminal(ax, (4.6, yy)); T(ax, 4.6, yy - 0.3, nm, fs=10.5, va="top")
dot(ax, (xi, y1))
# cable l2 from Input1 up to Output
wire(ax, (xi, y1), (xi, yo), (7.0, yo))
strip(ax, 7.0, 15.0, yo, w=0.36)
T(ax, 11.0, yo + 0.4, r"cáp $l_2=\lambda/2$, $R_o$", fs=11, va="bottom")
wire(ax, (15.0, yo), (16.6, yo)); dot(ax, (16.6, yo))
T(ax, 16.6, yo + 0.35, "Output", fs=11, va="bottom", bold=True)
gnd_load(ax, (16.6, yo), r"$R_o$", L=1.0, drop=0.3)
arrow(ax, (7.2, yo - 0.6), (9.6, yo - 0.6), INK, lw=1.4, ms=11)
T(ax, 9.8, yo - 0.6, r"$Z_{in1}$, $\Gamma_{in1}$", fs=11, ha="left")
# cable l1: U shape from Input1 to Input2
wire(ax, (xi, y1), (7.0, y1)); wire(ax, (xi, y2), (7.0, y2)); dot(ax, (xi, y2))
strip(ax, 7.0, 13.4, y1, w=0.36); strip(ax, 7.0, 13.4, y2, w=0.36); vstrip(ax, y2, y1, 13.4, w=0.36)
T(ax, 10.2, (y1 + y2) / 2, r"cáp $l_1=\lambda/2$, $R_o$ (uốn chữ U)", fs=11)
T(ax, 0.2, -0.85, r"(a) $Z_{in1}$, $\Gamma_{in1}$ nhìn vào đầu cáp $l_2$.   (b) $V_1=5\angle 180^\circ$ V, $V_2=5\angle 0^\circ$ V: "
  r"điện áp ở Input1, Input2, Output; so sánh công suất.   (c) Một ứng dụng.", fs=10.5, ha="left")
save(fig, "s-3-cap-lambda2.png")
