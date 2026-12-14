"""Figure for 04a: block diagram of a transistor amplifier, the four reflection coefficients
and the three power gains (kd-0-so-do.png)."""
from sdraw import *

fig, ax = plt.subplots(figsize=(13.6, 6.4))
panel(ax, (-0.2, 26.2), (-4.6, 7.0))

# boxes
box(ax, 0.2, 1.0, 3.6, 2.6, None)
source(ax, (1.2, 2.3), r=0.45)
T(ax, 2.75, 2.75, "$V_s$", fs=12)
T(ax, 2.75, 1.85, "$Z_S$", fs=12)
box(ax, 5.5, 1.0, 4.1, 2.6, "Mạng phối hợp\nngõ vào", fs=11.5)
box(ax, 11.3, 1.0, 3.7, 2.6, "Transistor\n[S]", fc="#fdeee3", fs=12)
box(ax, 16.7, 1.0, 4.1, 2.6, "Mạng phối hợp\nngõ ra", fs=11.5)
box(ax, 22.5, 1.0, 3.4, 2.6, "Tải $Z_L$", fs=12)
for x0, x1 in ((3.8, 5.5), (9.6, 11.3), (15.0, 16.7), (20.8, 22.5)):
    wire(ax, (x0, 3.05), (x1, 3.05))
    wire(ax, (x0, 1.55), (x1, 1.55))

# reference planes at the transistor ports
xi, xo = 10.45, 15.85
plane(ax, xi, -0.2, 4.9)
plane(ax, xo, -0.2, 4.9)
T(ax, xi, 5.25, "cực G", fs=10, color=INK2)
T(ax, xo, 5.25, "cực D", fs=10, color=INK2)

# reflection coefficients: orange = looking toward a termination, blue = looking into the transistor
y = 4.25
for x0, x1, col, lab in ((xi - 0.15, xi - 2.2, ORANGE, r"$\Gamma_S$"), (xi + 0.15, xi + 2.2, BLUE, r"$\Gamma_{in}$"),
                         (xo - 0.15, xo - 2.2, BLUE, r"$\Gamma_{out}$"), (xo + 0.15, xo + 2.2, ORANGE, r"$\Gamma_L$")):
    arrow(ax, (x0, y), (x1, y), color=col)
    T(ax, (x0 + x1) / 2, y + 0.5, lab, fs=13)
T(ax, 13.0, 5.95, "mũi tên cam: đứng ở cực transistor nhìn ra phía nguồn / tải;   "
  "mũi tên xanh: nhìn vào transistor", fs=10, color=INK2)

# powers at the planes
T(ax, 4.65, 0.55, "$P_{AVS}$", fs=11, bold=True)
T(ax, xi, -0.55, "$P_{in}$", fs=11, bold=True)
T(ax, xo, -0.55, "$P_{AVN}$", fs=11, bold=True)
T(ax, 21.65, 0.55, "$P_L$", fs=11, bold=True)

# gain brackets
def bracket(x0, x1, yb, text, color):
    arrow(ax, (x0, yb), (x1, yb), color=color, lw=1.8, ms=13, style="<|-|>")
    T(ax, (x0 + x1) / 2, yb - 0.42, text, fs=10.5, box=True)

bracket(4.65, 21.65, -1.55, r"$G_T=P_L/P_{AVS}$: độ lợi chuyển đổi (transducer gain), đề hỏi nhiều nhất", INK)
bracket(4.65, xo, -2.75, r"$G_A=P_{AVN}/P_{AVS}$: độ lợi khả dụng (ngõ ra coi như phối hợp liên hợp)", AQUA)
bracket(xi, 21.65, -3.95, r"$G_P=P_L/P_{in}$: độ lợi công suất (ngõ vào coi như phối hợp liên hợp)", AQUA)

T(ax, 13.0, 6.75, "Bộ khuếch đại một tầng: bốn hệ số phản xạ và ba loại độ lợi", fs=13, bold=True)
save(fig, "kd-0-so-do.png")
