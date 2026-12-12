"""Figures + checks for 02d (quarter-wave transformer, double stub)."""
import numpy as np, matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
from smithplot import *
from smith import wtg as WTG, val, open_stub_len, short_stub_len, zin, cw_dist

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
exec(open("fig_02c.py", encoding="utf-8").read().split("def g1(ax):")[0].split("STUB_LS = (0, (3, 2))")[1])  # nv, cz, jb, lab
STUB_LS = (0, (3, 2))


def rotated_g1(ax, dsp=0.125, label=None):
    """g = 1 circle rotated toward the load by dsp (counter-clockwise 720*dsp deg)."""
    c = 0.5 * np.exp(1j * np.radians(720 * dsp))
    circle_aux(ax, (c.real, c.imag), 0.5)
    return c


def double_stub(yL, dsp=0.125):
    t = np.tan(2 * np.pi * dsp)
    g, bL = yL.real, yL.imag
    disc = (1 + t * t) * g - g * g * t * t
    out = []
    if disc < 0:
        return out
    for s in (+1, -1):
        b1 = -bL + (1 + s * np.sqrt(disc)) / t
        y1 = g + 1j * (bL + b1)
        y2 = zin(y1, dsp)
        out.append(dict(b1=b1, y1=y1, y2=y2, b2=-y2.imag))
    return out


# ---------------------------------------------------------------- quarter-wave
print("=== lambda/4: ZL = 40 (p.63) -> Z1 =", np.sqrt(50 * 40))
zL = 2 + 1j
gL = loc(zL); rho = abs(gL); S = (1 + rho) / (1 - rho)
dmax = cw_dist(gL, rho + 0j); dmin = cw_dist(gL, -rho + 0j)
Rmax, Rmin = 50 * S, 50 / S
Z1a, Z1b = np.sqrt(50 * Rmax), np.sqrt(50 * Rmin)
print(f" zL=2+j1 WTG={WTG(gL):.4f} |G|={rho:.4f} S={S:.4f} dmax={dmax:.4f} Rmax={Rmax:.2f} Z1={Z1a:.2f} | dmin={dmin:.4f} Rmin={Rmin:.2f} Z1={Z1b:.2f}")
print(f" on Z1 chart: {Rmax/Z1a:.4f} -> {Z1a/Rmax:.4f} (x Z1 = {Z1a*Z1a/Rmax:.2f}); {Rmin/Z1b:.4f} -> {Z1b/Rmin:.4f}")

fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.6))
ax = axs[0]
base(ax, title="(a) Chuẩn hóa theo Z0 = 50 Ω: đưa tải phức về trục thực")
circle_swr(ax, rho)
ray(ax, gL)
arc_rot(ax, gL, dmax, color=BLUE)
arc_rot(ax, gL, dmin, color=BLUE, lw=1.6, ls=(0, (6, 3)))
lab(ax, gL, "① zL = 2 + j1\nWTG 0,213", u=1 + 1.2j)
lab(ax, rho + 0j, f"② bụng: z = {nv(S)}\nd = {nv(dmax)}λ", u=-0.2 - 1j)
lab(ax, -rho + 0j, f"②' nút: z = {nv(1 / S)}\nd = {nv(dmin)}λ", u=-1 + 0.6j)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.2, label="cách 1: về nguồn tới bụng (R = 130,9 Ω)"),
                   Line2D([0], [0], color=BLUE, lw=1.6, ls=(0, (6, 3)), label="cách 2: về nguồn tới nút (R = 19,1 Ω)"),
                   Line2D([0], [0], color=BLUE, lw=0.9, ls=(0, (2, 2.5)), label="vòng SWR, S = 2,618")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.1), fontsize=8.8, frameon=False, handlelength=2.6)
ax = axs[1]
base(ax, title="(b) Chuẩn hóa theo Z1 = 80,9 Ω: đoạn λ/4 quay 180°")
z1n = Rmax / Z1a
g1n = loc(z1n + 0j)
circle_swr(ax, abs(g1n))
arc_rot(ax, g1n, 0.25, color=BLUE)
lab(ax, g1n, f"② 130,9/80,9 = {nv(z1n)}", u=0.3 - 1j)
lab(ax, -g1n, f"③ {nv(1 / z1n)} = 50/80,9\n→ nhìn vào thấy 50 Ω", u=-0.5 + 1j)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.2, label="đi λ/4 trên dây Z1: quay 180°, z → 1/z")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.05), fontsize=8.8, frameon=False, handlelength=2.6)
fig.tight_layout()
save(fig, OUT + "lam4-1-bai-mau.png")


# ---------------------------------------------------------------- double stub, Pozar Ex 5.4
def ds_panel(ax, zL, sol, title, kind2="open", show_z=True, U=None, note=None, short=False):
    U = U or {}
    nm = (lambda k: "") if short else (lambda k: k + " = ")
    yL = 1 / zL
    base(ax, title=title)
    g1c = rotated_g1(ax)
    circle_aux(ax, (0.5, 0), 0.5)
    if show_z:
        jump(ax, loc(zL), loc(yL))
        lab(ax, loc(zL), f"① zL = {cz(zL)}", u=U.get("zL"))
    lab(ax, loc(yL), f"② {nm('yL')}{cz(yL)}", u=U.get("yL"))
    if abs(sol["b1"]) > 1e-6:
        arc_re(ax, yL.real, yL.imag, sol["y1"].imag, color=ORANGE)
    lab(ax, loc(sol["y1"]), f"③ {nm('y1')}{cz(sol['y1'])}", u=U.get("y1"))
    arc_rot(ax, loc(sol["y1"]), 0.125, color=BLUE)
    lab(ax, loc(sol["y2"]), f"④ {nm('y2')}{cz(sol['y2'])}", u=U.get("y2"))
    arc_re(ax, 1.0, sol["y2"].imag, 0.0, color=ORANGE)
    pt(ax, 0j)
    if note:
        ax.text(*note[0], note[1], fontsize=9, ha="center", va="center", color=INK,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9), zorder=9)
    ax.legend(handles=[Line2D([0], [0], color=ORANGE, lw=2.2, label="stub: đi trên vòng g hằng"),
                       Line2D([0], [0], color=BLUE, lw=2.2, label="đoạn λ/8 giữa 2 stub: quay 90° về nguồn"),
                       Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 1 và vòng g = 1 quay 90° về tải")],
              loc="lower left", bbox_to_anchor=(-0.03, -0.1), fontsize=8.8, frameon=False, handlelength=2.6)


print("\n=== Pozar Ex 5.4: ZL = 60 - j80, open stubs, lambda/8 ===")
zL = (60 - 80j) / 50
sols = double_stub(1 / zL)
for k, s in enumerate(sols, 1):
    print(f" sol{k}: b1={s['b1']:+.4f} y1={s['y1']:.4f} (WTG {WTG(loc(s['y1'])):.4f}) y2={s['y2']:.4f} (WTG {WTG(loc(s['y2'])):.4f})"
          f" b2={s['b2']:+.4f} l1(open)={open_stub_len(s['b1']):.4f} l2(open)={open_stub_len(s['b2']):.4f}")
print(" yL", 1 / zL, "WTG", WTG(loc(1 / zL)))
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
ds_panel(axs[0], zL, sols[0], "Nghiệm 1: b1 = +1,314, b2 = +3,381",
         U=dict(zL=-0.3 - 1j, yL=-1 + 0.2j, y1=-1 + 0.3j, y2=1 + 0.2j))
ds_panel(axs[1], zL, sols[1], "Nghiệm 2: b1 = −0,114, b2 = −1,381",
         U=dict(zL=1 - 0.3j, yL=-0.5 + 1j, y1=-1 - 0.6j, y2=1 + 0.2j), short=True)
fig.tight_layout()
save(fig, OUT + "stubdoi-1-bai-mau.png")

# ---------------------------------------------------------------- p.98 and forbidden-region variant
print("\n=== p.98: double stub lambda/8, l1 open at load, l2 short ===")
for name, Z in (("text 100+j50", 100 + 50j), ("figure 100-j50", 100 - 50j)):
    zL = Z / 50
    ss = double_stub(1 / zL)
    print(f" {name}: yL={1/zL:.4f} WTG={WTG(loc(1/zL)):.4f}")
    for k, s in enumerate(ss, 1):
        print(f"   sol{k}: b1={s['b1']:+.4f} l1(open)={open_stub_len(s['b1']):.4f} y1={s['y1']:.4f} (WTG {WTG(loc(s['y1'])):.4f})"
              f" y2={s['y2']:.4f} (WTG {WTG(loc(s['y2'])):.4f}) b2={s['b2']:+.4f} l2(short)={short_stub_len(s['b2']):.4f}")

print("\n=== variant: ZL = 15 + j10 (forbidden for lambda/8 at load) ===")
zL = (15 + 10j) / 50; yL = 1 / zL
print(" yL", yL, "double_stub ->", double_stub(yL))
for d0 in (0.01, 0.02, 0.05, 0.1):
    y0 = zin(yL, d0)
    ss = double_stub(y0)
    print(f" d0={d0}: y={y0:.4f} g={y0.real:.4f}", "".join(
        f" | b1={s['b1']:+.4f} l1o={open_stub_len(s['b1']):.4f} y1={s['y1']:.4f} y2={s['y2']:.4f} b2={s['b2']:+.4f} l2o={open_stub_len(s['b2']):.4f}"
        for s in ss))


# ---------------------------------------------------------------- figure 3: p.98 and variant
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
zL = 2 + 1j
sol = [x for x in double_stub(1 / zL) if abs(x["b1"] - 0.4) < 1e-6][0]
ds_panel(axs[0], zL, sol, "Bài 2 (tr. 98) theo lời đề: ZL = 100 + j50 Ω",
         U=dict(zL=1 + 0.2j, yL=-1 - 0.6j, y1=-1 + 0.6j, y2=0.6 + 1j),
         note=((0.0, -0.62), "Theo hình đề (100 − j50):\nyL = 0,4 + j0,2 trùng ③,\nkhông cần stub 1"))
ax = axs[1]
zL = 0.3 + 0.2j; yL = 1 / zL; d0 = 0.1
y0 = zin(yL, d0)
sol = [x for x in double_stub(y0) if x["b1"] < 1.5][0]
base(ax, title="Bài 3 (biến thể): ZL = 15 + j10 Ω, chèn 0,1λ trước stub 1")
ax.add_patch(Circle((2 / 3, 0), 1 / 3, fc="#ececec", ec=INK2, lw=1.0, hatch="////", zorder=1.5))
ax.text(0.67, 0.12, "g > 2:\nvùng cấm", ha="center", va="bottom", fontsize=9,
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9), zorder=9)
rotated_g1(ax); circle_aux(ax, (0.5, 0), 0.5)
jump(ax, loc(zL), loc(yL))
lab(ax, loc(zL), "① zL = 0,3 + j0,2", u=-1 + 0.5j)
lab(ax, loc(yL), f"② yL = {cz(yL)}", u=1 - 1j)
arc_rot(ax, loc(yL), d0, color=BLUE)
lab(ax, loc(y0), f"③ {cz(y0)}", u=0.4 - 1j)
arc_re(ax, y0.real, y0.imag, sol["y1"].imag, color=ORANGE)
lab(ax, loc(sol["y1"]), f"④ {cz(sol['y1'])}", u=-1 + 0.2j)
arc_rot(ax, loc(sol["y1"]), 0.125, color=BLUE)
lab(ax, loc(sol["y2"]), f"⑤ {cz(sol['y2'])}", u=0.3 + 1j)
arc_re(ax, 1.0, sol["y2"].imag, 0.0, color=ORANGE)
pt(ax, 0j)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.2, label="đi dọc dây: 0,1λ rồi λ/8 (chiều kim đồng hồ)"),
                   Line2D([0], [0], color=ORANGE, lw=2.2, label="stub: đi trên vòng g hằng"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 1 và vòng g = 1 quay 90° về tải")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.1), fontsize=8.8, frameon=False, handlelength=2.6)
print("variant shown:", sol, "l1 open", open_stub_len(sol["b1"]), "l2 open", open_stub_len(sol["b2"]),
      "| WTG yL", WTG(loc(yL)), "y0", WTG(loc(y0)), "y1", WTG(loc(sol["y1"])), "y2", WTG(loc(sol["y2"])))
fig.tight_layout()
save(fig, OUT + "stubdoi-2-tl.png")
