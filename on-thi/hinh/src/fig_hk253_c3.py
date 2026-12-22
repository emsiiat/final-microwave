"""HK253 C3(c): Net_G by L, C and Net_D by line + open stub at 3 GHz, plus the schematic.
All numbers are recomputed here from the S row (see also check_hk253.py). Output: hinh/hk253-c3.png"""
import numpy as np
import matplotlib.pyplot as plt
from smithplot import base, arc_rot, arc_re, jump, circle_swr, circle_aux, pt, ray, loc, vn, AQUA, ORANGE, BLUE, INK, INK2
from smith import wtg as WTG, single_stub, open_stub_len
from amp import P, scm, lnet, lc
import sdraw as sd

def cz(c, n=3):
    c = complex(c)
    return f"{vn(c.real, n)} {'+' if c.imag >= 0 else '−'} j{vn(abs(c.imag), n)}"


def note(ax, g, text, dx, dy, ha="left", va="center"):
    ax.text(g.real + dx, g.imag + dy, text, fontsize=9.4, color=INK, ha=ha, va=va,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92), zorder=9)


def ve(S, F, nguon, tai, out, nhan_stub=(-0.06, -0.12, "right")):
    """S = (s11, s12, s21, s22) tai tan so F; nguon, tai: nhan tren so do; out: ten file .png;
    nhan_stub: do lech va cach canh cua nhan diem stub tren vanh ngoai"""
    GMS, GML, _ = scm(S)
    zg = (1 + np.conj(GMS)) / (1 - np.conj(GMS))
    zd = (1 + np.conj(GML)) / (1 - np.conj(GML))
    A = [q for q in lnet(zg) if q["X"] > 0][0]
    D = [q for q in single_stub(1 / zd) if q["bs"] > 0][0]
    Lser, Csh = lc(x=A["x1"], f=F)[1] * 1e9, lc(b=A["b2"], f=F)[1] * 1e12
    lst = open_stub_len(D["bs"])

    fig = plt.figure(figsize=(14.5, 11.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[2.35, 1], hspace=0.12, wspace=0.05)

    # ---------------------------------------------------------------- Net_G
    ax = fig.add_subplot(gs[0, 0])
    base(ax, title=f"Net_G bằng L, C\nL = {vn(Lser)} nH nối tiếp, C = {vn(Csh)} pF song song")
    circle_aux(ax, (-0.5, 0), 0.5, label="vòng ảnh của g = 1", lab_xy=(-0.42, -0.62))
    gz, gm, gy = loc(zg), loc(A["mid"]), loc(1 / A["mid"])
    arc_re(ax, zg.real, zg.imag, A["mid"].imag, color=AQUA)
    jump(ax, gm, gy)
    arc_re(ax, 1.0, (1 / A["mid"]).imag, 0.0, color=ORANGE)
    pt(ax, gz); note(ax, gz, f"① z = {cz(zg)}\nWTG {vn(WTG(gz), 3)}", 0.05, -0.12)
    pt(ax, gm); note(ax, gm, f"② z = {cz(A['mid'])}\nWTG {vn(WTG(gm), 3)}", 0.07, 0.10)
    pt(ax, gy); note(ax, gy, f"③ y = {cz(1 / A['mid'])}\nWTG {vn(WTG(gy), 3)}", -0.02, -0.15, ha="center")
    pt(ax, 0j); note(ax, 0j, "④ tâm", 0.05, 0.10)
    ax.text(0, -1.33, f"①→② nối tiếp L: đi trên vòng r = {vn(zg.real, 3)}, x tăng {vn(A['x1'], 3)}\n"
                      f"②→③ sang y: đối xứng qua tâm\n③→④ song song C: đi trên vòng g = 1, b tăng {vn(A['b2'], 3)}",
            fontsize=9.6, ha="center", va="top", linespacing=1.45)

    # ---------------------------------------------------------------- Net_D
    ax = fig.add_subplot(gs[0, 1])
    base(ax, title=f"Net_D bằng dây + stub hở\nd = {vn(D['d'], 4)}λ, l = {vn(lst, 4)}λ")
    gz, gy, gd, gt = loc(zd), loc(1 / zd), loc(D["yd"]), loc(1j * D["bs"])
    circle_swr(ax, abs(gz)); circle_aux(ax, (0.5, 0), 0.5)
    jump(ax, gz, gy); ray(ax, gy); ray(ax, gd)
    arc_rot(ax, gy, D["d"], color=BLUE)
    arc_re(ax, 1.0, D["yd"].imag, 0.0, color=ORANGE)
    arc_rot(ax, -1 + 0j, lst, color=ORANGE, ls=(0, (3, 2)), lw=2.8, zorder=6)
    pt(ax, gz); note(ax, gz, f"① z = {cz(zd)}\nWTG {vn(WTG(gz), 3)}", -0.02, -0.14, ha="center")
    pt(ax, gy); note(ax, gy, f"② y = {cz(1 / zd)}\nWTG {vn(WTG(gy), 3)}", 0.07, 0.12)
    pt(ax, gd); note(ax, gd, f"③ y = {cz(D['yd'])}\nWTG {vn(WTG(gd), 3)}", 0.05, -0.12)
    pt(ax, gt); note(ax, gt, f"stub +j{vn(D['bs'], 3)}\nWTG {vn(WTG(gt), 3)}", nhan_stub[0], nhan_stub[1], ha=nhan_stub[2])
    pt(ax, 0j); note(ax, 0j, "④ tâm", -0.05, 0.10, ha="right")
    ax.text(0, -1.33, f"①→② sang y: đối xứng qua tâm\n②→③ đoạn dây: quay thuận kim đồng hồ {vn(D['d'], 4)}λ tới vòng g = 1\n"
                      f"③→④ stub thêm +j{vn(D['bs'], 3)}; stub hở đo từ WTG 0 (nét đứt cam)",
            fontsize=9.6, ha="center", va="top", linespacing=1.45)

    # ---------------------------------------------------------------- schematic
    ax = fig.add_subplot(gs[1, :])
    sd.panel(ax, (-1.2, 23.2), (-2.3, 3.4))
    y = 1.2
    sd.box(ax, -0.8, y - 0.7, 2.2, 1.4, nguon, fs=10.5, bold=False)
    sd.wire(ax, (1.42, y), (8.6, y))
    sd.dot(ax, (3.6, y)); sd.wire(ax, (3.6, y), (3.6, -0.7)); sd.cap(ax, (3.6, 0.2)); sd.ground(ax, (3.6, -0.7))
    sd.T(ax, 4.0, 0.2, f"C = {vn(Csh)} pF", ha="left", fs=10.5)
    sd.inductor(ax, (6.4, y), L=1.5); sd.T(ax, 6.4, y + 0.6, f"L = {vn(Lser)} nH", fs=10.5)
    sd.box(ax, 8.6, y - 0.9, 2.6, 1.8, "G   [S]   D", fs=11)
    sd.wire(ax, (11.22, y), (20.4, y), (20.4, y - 0.4))
    sd.tline(ax, 12.2, 16.6, y, h=0.26); sd.T(ax, 14.4, y + 0.5, f"dây 50 Ω, d = {vn(D['d'], 4)}λ", fs=10.5)
    sd.dot(ax, (17.6, y)); sd.wire(ax, (17.6, y), (17.6, 0.7)); sd.vtline(ax, -1.2, 0.7, 17.6, h=0.26, color=sd.ORANGE)
    sd.T(ax, 17.3, -0.3, f"stub hở 50 Ω\nl = {vn(lst, 4)}λ", ha="right", fs=10.5)
    sd.resistor(ax, (20.4, y - 0.9), vertical=True, L=1.0); sd.wire(ax, (20.4, y - 1.4), (20.4, y - 1.6)); sd.ground(ax, (20.4, y - 1.6))
    sd.T(ax, 20.8, y - 0.9, tai, ha="left", fs=10.5)
    sd.T(ax, 5.0, 2.75, "Net_G", bold=True, fs=11.5); sd.T(ax, 16.0, 2.75, "Net_D", bold=True, fs=11.5)
    sd.arrow(ax, (8.3, -0.6), (7.3, -0.6), color=INK2, lw=1.6); sd.T(ax, 7.8, -1.1, "$Γ_{MS}$", fs=11)
    sd.arrow(ax, (11.6, -0.6), (12.6, -0.6), color=INK2, lw=1.6); sd.T(ax, 12.1, -1.1, "$Γ_{ML}$", fs=11)
    sd.save(fig, out)
    print(Lser, Csh, D["d"], lst)


if __name__ == "__main__":
    ve((P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)), 3e9, "Anten\n50 Ω", "$R_o$ = 50 Ω", "hk253-c3.png")
