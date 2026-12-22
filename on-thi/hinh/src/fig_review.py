"""Figures for chua-de/Review-HK261.md."""
from sdraw import *

# ================================================================ Ex3.1
fig, ax = plt.subplots(figsize=(10, 4.4))
panel(ax, (-1.2, 13.2), (-1.0, 5.1))
yt, yb = 3.4, 0.4
xp1, xm, xp2, xl = 1.0, 5.6, 9.6, 11.4
wire(ax, (xp1, yt), (xl, yt), (xl, yb), (xp1, yb))
resistor(ax, (3.6, yt), L=1.3); T(ax, 3.6, yt + .5, "$R_1=R$", fs=12)
resistor(ax, (7.6, yt), L=1.3); T(ax, 7.6, yt + .5, "$R_2=R$", fs=12)
wire(ax, (xm, yt), (xm, yb)); resistor(ax, (xm, 1.9), L=1.3, vertical=True); T(ax, xm + .35, 1.9, "$R_3$", fs=12, ha="left")
resistor(ax, (xl, 1.9), L=1.3, vertical=True); T(ax, xl + .35, 1.9, "$Z_0$ = 50 Ω\n(tải phối hợp)", fs=10.5, ha="left")
dot(ax, (xm, yt)); dot(ax, (xm, yb)); T(ax, xm, yt + .5, "$V_m$", fs=12, bold=True)
for x, n in ((xp1, 1), (xp2, 2)):
    terminal(ax, (x, yt)); terminal(ax, (x, yb)); T(ax, x, yb - .55, f"cổng {n}", fs=10.5, color=INK2)
T(ax, xp1, yt + .5, "$V_1$", fs=12, color=BLUE); T(ax, xp2, yt + .5, "$V_2$", fs=12, color="#b33c00")
arrow(ax, (1.5, 1.9), (2.7, 1.9), color=BLUE); T(ax, 1.5, 1.35, "$Z_{in}=Z_0$", fs=12, color=BLUE, ha="left")
wire(ax, (4.75, 4.6), (4.75, -.05), color=AUX, ls=(0, (4, 3)), lw=1.3)
arrow(ax, (4.75, 4.6), (5.9, 4.6), color=AUX, lw=1.5, ms=13)
T(ax, 6.05, 4.6, "nhìn từ đây: $R_3\\parallel(R+Z_0)=Z_0-R$", fs=10.5, ha="left", color=INK2)
save(fig, "review-ex31.png")

# ================================================================ Question 2
fig, ax = plt.subplots(figsize=(11.5, 4.6))
panel(ax, (-2.6, 15.6), (-1.1, 5.6))
yt, yb = 3.6, 0.4
wire(ax, (0, yb), (0, yt), (4.2, yt)); wire(ax, (0, yb), (12.6, yb))
source(ax, (0, 2.0), r=.45); T(ax, -.6, 2.0, "$V_s$ = 12 V\n(peak)", ha="right", fs=11)
resistor(ax, (1.9, yt), L=1.2); T(ax, 1.9, yt + .5, "$R_s$ = 50 Ω", fs=11)
wire(ax, (4.2, yt), (4.2, yb)); resistor(ax, (4.2, 2.0), L=1.2, vertical=True)
T(ax, 3.9, 2.0, "100 Ω", fs=11, ha="right")
wire(ax, (4.2, yt), (6.4, yt)); tline(ax, 6.4, 10.6, yt, h=.28); wire(ax, (10.6, yt), (12.6, yt), (12.6, yb))
T(ax, 8.5, yt + .5, "$Z_c$ = 50 Ω, λ/4", fs=11)
resistor(ax, (12.6, 2.0), L=1.2, vertical=True); T(ax, 12.95, 2.0, "150 Ω", fs=11, ha="left")
for x in (4.2, 12.6):
    dot(ax, (x, yt))
dot(ax, (4.2, yb))
ground(ax, (8.5, yb))
T(ax, 4.2, yt + 1.15, "A", bold=True, fs=12); T(ax, 12.6, yt + 1.15, "B", bold=True, fs=12)
T(ax, 4.2, yt + .5, "$V_A$", fs=12, color=BLUE); T(ax, 12.6, yt + .5, "$V_B$", fs=12, color="#b33c00")
arrow(ax, (5.0, yt + .4), (6.0, yt + .4), color=INK, lw=1.6, ms=13); T(ax, 5.5, yt + .8, "$I_i$", fs=12)
arrow(ax, (5.3, 2.7), (6.5, 2.7), color=BLUE); T(ax, 5.3, 2.1, "$Z_{in}$ = 16,67 Ω\n(chỉ dây + 150 Ω)", fs=10.5, color=BLUE, ha="left", va="top")
arrow(ax, (11.0, 2.7), (12.0, 2.7), color="#b33c00"); T(ax, 11.4, 2.25, "$Γ_L$ = 0,5", fs=10.5, color="#b33c00")
save(fig, "review-q2.png")

# ================================================================ Question 5
fig, ax = plt.subplots(figsize=(11, 4.4))
panel(ax, (-1.4, 15.8), (-1.2, 5.0))
y = 3.0
wire(ax, (0, .2), (0, y), (5.4, y)); source(ax, (0, 1.5), r=.45); ground(ax, (0, .2))
resistor(ax, (1.8, y), L=1.2); T(ax, 1.8, y + .5, "$Z_S$ = 50 Ω", fs=11)
box(ax, 5.4, 1.7, 3.2, 2.6, "[S]\n4 GHz", fs=13); wire(ax, (7.0, 1.68), (7.0, .2)); ground(ax, (7.0, .2))
T(ax, 5.15, y + .3, "G", fs=11, color=INK2); T(ax, 8.9, y + .3, "D", fs=11, color=INK2)
wire(ax, (8.62, y), (12.0, y), (12.0, .2)); resistor(ax, (12.0, 1.6), L=1.2, vertical=True); ground(ax, (12.0, .2))
T(ax, 12.35, 1.6, "$Z_L$ = 100 + j50 Ω", fs=11, ha="left")
arrow(ax, (3.6, 2.2), (2.6, 2.2), color=AUX); T(ax, 3.1, 1.6, "$Γ_S$ = 0", fs=12, color=INK2)
arrow(ax, (4.1, 2.2), (5.1, 2.2), color=BLUE); T(ax, 4.6, 1.6, "$Γ_{in}$", fs=12.5, color=BLUE)
arrow(ax, (9.3, 2.2), (10.3, 2.2), color="#b33c00"); T(ax, 9.8, 1.6, "$Γ_L$", fs=12.5, color="#b33c00")
save(fig, "review-q5.png")
