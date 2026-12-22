"""Hinh cho dap an de thi thu 01: thi-thu-01-c1.png (mach Cau 1 voi Z, V tung diem),
thi-thu-01-c3.png (quy dao Smith Net_G, Net_D va so do Cau 3). So tinh lai tai day, doi chieu bang check_thi_thu_01.py."""
import numpy as np
import matplotlib.pyplot as plt
from smithplot import base, arc_rot, arc_re, jump, circle_swr, circle_aux, pt, ray, loc, vn, AQUA, ORANGE, BLUE, INK, INK2
from smith import wtg as WTG, single_stub, open_stub_len
from amp import P, scm, lnet, lc
from fig_hk253_c3 import cz, note
import sdraw as sd

CAM = "#b33c00"

# ================================================================ Cau 1
fig, ax = plt.subplots(figsize=(14.2, 4.7))
sd.panel(ax, (-1.9, 19.6), (-1.0, 6.0))
yt, yb = 3.6, 0.4
sd.wire(ax, (0, yb), (0, yt), (16.8, yt), (16.8, yb), (0, yb))
sd.source(ax, (0, 2.0), r=.45); sd.T(ax, -.6, 2.0, "$V_s$ = 10 V", ha="right", fs=11)
sd.resistor(ax, (1.7, yt), L=1.2); sd.T(ax, 1.7, yt + .5, "$R_s$ = 50 Ω", fs=11)
sd.terminal(ax, (3.6, yt))
sd.tline(ax, 4.6, 7.9, yt, h=.28); sd.T(ax, 6.25, yt + .5, "cáp 1: 50 Ω, λ/4", fs=11)
sd.tline(ax, 10.7, 15.4, yt, h=.28); sd.T(ax, 13.05, yt + .5, "cáp 2: 75 Ω, λ/2", fs=11)
for x, n in ((9.4, "A"), (16.8, "B")):
    sd.dot(ax, (x, yt)); sd.wire(ax, (x, yt), (x, yb)); sd.resistor(ax, (x, 2.0), L=1.2, vertical=True)
    sd.T(ax, x + .32, 2.0 if n == "B" else 1.55, f"$R_{n}$ = 150 Ω", fs=11, ha="left"); sd.T(ax, x, yt + 1.65, n, bold=True, fs=12.5)
sd.dot(ax, (9.4, yb)); sd.ground(ax, (6.25, yb))
sd.T(ax, 3.6, yt + 1.65, "Input", bold=True, fs=11.5)
sd.T(ax, 3.6, yt + 1.05, "4∠0° V", fs=11.5, color=BLUE); sd.T(ax, 9.4, yt + 1.05, "6∠−90° V", fs=11.5, color=BLUE)
sd.T(ax, 16.8, yt + 1.05, "6∠+90° V", fs=11.5, color=CAM)
sd.arrow(ax, (3.7, 2.75), (4.7, 2.75), color=BLUE); sd.T(ax, 3.7, 2.2, "$Z_{in}$ = 33,3 Ω", fs=11, color=BLUE, ha="left")
sd.arrow(ax, (7.9, 2.75), (8.9, 2.75), color=BLUE); sd.T(ax, 9.0, 2.2, "$Z_A$ = 75 Ω", fs=11, color=BLUE, ha="right")
sd.arrow(ax, (9.9, 2.75), (10.9, 2.75), color=CAM); sd.T(ax, 11.05, 2.75, "150 Ω (cáp λ/2 lặp lại $R_B$)", fs=10.5, color=CAM, ha="left")
sd.arrow(ax, (15.3, 1.9), (16.3, 1.9), color=CAM); sd.T(ax, 15.8, 1.35, "$Γ_B$ = 1/3", fs=11, color=CAM)
sd.save(fig, "thi-thu-01-c1.png")

# ================================================================ Cau 3
F = 2.4e9
GMS, GML, _ = scm((P(.602, -130.5), P(.052, 40.5), P(3.550, 52.0), P(.561, -26.0)))
zg, zd = [(1 + np.conj(g)) / (1 - np.conj(g)) for g in (GMS, GML)]
G = [q for q in single_stub(1 / zg) if q["bs"] > 0][0]; lst = open_stub_len(G["bs"])
D = [q for q in lnet(zd) if q["b2"] < 0][0]
Lsh, Cse = lc(b=D["b2"], f=F)[1] * 1e9, lc(x=D["x1"], f=F)[1] * 1e12

fig = plt.figure(figsize=(14.5, 11.8))
gs = fig.add_gridspec(2, 2, height_ratios=[2.35, 1], hspace=0.14, wspace=0.05)

# ---------------------------------------------------------------- Net_G: day + stub ho
ax = fig.add_subplot(gs[0, 0])
base(ax, title=f"Net_G bằng dây + stub hở\nd = {vn(G['d'], 3)}λ, l = {vn(lst, 3)}λ")
gz, gy, gd, gt = loc(zg), loc(1 / zg), loc(G["yd"]), loc(1j * G["bs"])
circle_swr(ax, abs(gz)); circle_aux(ax, (0.5, 0), 0.5)
jump(ax, gz, gy); ray(ax, gy); ray(ax, gd)
arc_rot(ax, gy, G["d"], color=BLUE)
arc_re(ax, 1.0, G["yd"].imag, 0.0, color=ORANGE)
arc_rot(ax, -1 + 0j, lst, color=ORANGE, ls=(0, (3, 2)), lw=2.8, zorder=6)
pt(ax, gz); note(ax, gz, f"① z = {cz(zg)}\nWTG {vn(WTG(gz), 3)}", 0.0, -0.14, ha="center")
pt(ax, gy); note(ax, gy, f"② y = {cz(1 / zg)}\nWTG {vn(WTG(gy), 3)}", -0.05, 0.0, ha="right")
pt(ax, gd); note(ax, gd, f"③ y = {cz(G['yd'])}\nWTG {vn(WTG(gd), 3)}", 0.10, -0.15, ha="right")
pt(ax, gt); note(ax, gt, f"stub +j{vn(G['bs'], 3)}\nWTG {vn(WTG(gt), 3)}", 0.02, -0.13, ha="center")
pt(ax, 0j); note(ax, 0j, "④ tâm", -0.05, 0.08, ha="right")
ax.text(0, -1.33, f"①→② sang y: đối xứng qua tâm\n②→③ đoạn dây: quay thuận kim đồng hồ {vn(G['d'], 3)}λ tới vòng g = 1\n"
                  f"③→④ stub thêm +j{vn(G['bs'], 3)}; stub hở đo từ WTG 0 (nét đứt cam)", fontsize=9.6, ha="center", va="top", linespacing=1.45)

# ---------------------------------------------------------------- Net_D: song song truoc, noi tiep sau
ax = fig.add_subplot(gs[0, 1])
base(ax, title=f"Net_D bằng L, C\nL = {vn(Lsh)} nH song song, C = {vn(Cse, 3)} pF nối tiếp")
circle_aux(ax, (-0.5, 0), 0.5, label="vòng ảnh của r = 1", lab_xy=(-0.42, 0.60))
gz, gy, gm, gq = loc(zd), loc(1 / zd), loc(D["mid"]), loc(1 / D["mid"])
jump(ax, gz, gy)
arc_re(ax, (1 / zd).real, (1 / zd).imag, D["mid"].imag, color=ORANGE)
jump(ax, gm, gq)
arc_re(ax, 1.0, (1 / D["mid"]).imag, 0.0, color=AQUA)
pt(ax, gz); note(ax, gz, f"① z = {cz(zd)}\nWTG {vn(WTG(gz), 3)}", 0.0, -0.14, ha="center")
pt(ax, gy); note(ax, gy, f"② y = {cz(1 / zd)}\nWTG {vn(WTG(gy), 3)}", -0.02, 0.14, ha="center")
pt(ax, gm); note(ax, gm, f"③ y = {cz(D['mid'])}\nWTG {vn(WTG(gm), 3)}", 0.0, -0.15, ha="center")
pt(ax, gq); note(ax, gq, f"④ z = {cz(1 / D['mid'])}\nWTG {vn(WTG(gq), 3)}", 0.0, 0.14, ha="center")
pt(ax, 0j); note(ax, 0j, "⑤ tâm", 0.06, -0.06)
ax.text(0, -1.33, f"①→② sang y;  ②→③ song song L: đi trên vòng g = {vn((1 / zd).real, 3)}, b giảm {vn(-D['b2'], 3)}\n"
                  f"③→④ trở lại z: đối xứng qua tâm\n④→⑤ nối tiếp C: đi trên vòng r = 1, x giảm {vn(-D['x1'], 3)}", fontsize=9.6, ha="center", va="top", linespacing=1.45)

# ---------------------------------------------------------------- so do
ax = fig.add_subplot(gs[1, :])
sd.panel(ax, (-1.2, 23.2), (-2.3, 3.4))
y = 1.2
sd.box(ax, -0.8, y - 0.7, 2.2, 1.4, "Nguồn\n50 Ω", fs=10.5, bold=False)
sd.wire(ax, (1.42, y), (10.2, y))
sd.dot(ax, (3.6, y)); sd.wire(ax, (3.6, y), (3.6, 0.7)); sd.vtline(ax, -1.2, 0.7, 3.6, h=0.26, color=sd.ORANGE)
sd.T(ax, 3.95, -0.3, f"stub hở 50 Ω\nl = {vn(lst, 3)}λ", ha="left", fs=10.5)
sd.tline(ax, 4.6, 8.8, y, h=0.26); sd.T(ax, 6.7, y + 0.5, f"dây 50 Ω, d = {vn(G['d'], 3)}λ", fs=10.5)
sd.box(ax, 10.2, y - 0.9, 2.6, 1.8, "G   [S]   D", fs=11)
sd.wire(ax, (12.82, y), (20.4, y), (20.4, y - 0.4))
sd.dot(ax, (14.8, y)); sd.wire(ax, (14.8, y), (14.8, -0.9)); sd.inductor(ax, (14.8, 0.1), L=1.3, vertical=True); sd.ground(ax, (14.8, -0.9))
sd.T(ax, 15.25, 0.1, f"L = {vn(Lsh)} nH", ha="left", fs=10.5)
sd.cap(ax, (18.0, y), vertical=False, plate=0.7, gap=0.18); sd.T(ax, 18.0, y + 0.7, f"C = {vn(Cse, 3)} pF", fs=10.5)
sd.resistor(ax, (20.4, y - 0.9), vertical=True, L=1.0); sd.wire(ax, (20.4, y - 1.4), (20.4, y - 1.6)); sd.ground(ax, (20.4, y - 1.6))
sd.T(ax, 20.8, y - 0.9, "$R_L$ = 50 Ω", ha="left", fs=10.5)
sd.T(ax, 6.0, 2.75, "Net_G", bold=True, fs=11.5); sd.T(ax, 16.6, 2.75, "Net_D", bold=True, fs=11.5)
sd.arrow(ax, (9.9, -0.6), (8.9, -0.6), color=INK2, lw=1.6); sd.T(ax, 9.4, -1.1, "$Γ_{MS}$", fs=11)
sd.arrow(ax, (12.7, -0.6), (13.7, -0.6), color=INK2, lw=1.6); sd.T(ax, 13.2, -1.1, "$Γ_{ML}$", fs=11)
sd.save(fig, "thi-thu-01-c3.png")
print(G["d"], lst, Lsh, Cse)
