"""Figures + checks for 02c (single stub) and chua-de HK241 C1, HK243 C1(d)."""
import numpy as np, matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from smithplot import *
from smith import wtg as WTG, val, single_stub, open_stub_len, short_stub_len, zin, cw_dist

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
STUB_LS = (0, (3, 2))


def nv(x, n=3):
    t = f"{abs(x):.{n}f}".rstrip("0").rstrip(".").replace(".", ",")
    return ("−" if x < 0 else "") + t


def cz(c, n=3):
    c = complex(c)
    return f"{nv(c.real, n)} {'+' if c.imag >= 0 else '−'} j{nv(abs(c.imag), n)}"


def jb(b, n=3):
    return f"{'+' if b >= 0 else '−'}j{nv(abs(b), n)}"


def lab(ax, g, text, off=0.07, inward=False, bold=False, dx=0.0, dy=0.0, u=None):
    """Point + label placed radially (outward by default) or along direction u."""
    if u is None:
        u = g / abs(g) if abs(g) > 1e-9 else 1 + 0j
        if inward:
            u = -u
    else:
        u = complex(u) / abs(complex(u))
    p = g + off * u + dx + 1j * dy
    ha = "left" if u.real >= 0 else "right"
    va = "bottom" if u.imag >= 0 else "top"
    pt(ax, g)
    ax.text(p.real, p.imag, text, fontsize=9.3, color=INK, ha=ha, va=va,
            fontweight="bold" if bold else "normal",
            bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.9), zorder=9)


def g1(ax):
    circle_aux(ax, (0.5, 0), 0.5)


def stub_len(b, kind):
    return open_stub_len(b) if kind == "open" else short_stub_len(b)


def stub_panel(ax, zL, sol, kind, title, tag="", show_z=True, U=None, zlab=None):
    U = U or {}
    yL = 1 / zL
    gL, gy = loc(zL), loc(yL)
    base(ax, title=title)
    circle_swr(ax, abs(gL))
    g1(ax)
    if show_z:
        jump(ax, gL, gy)
        lab(ax, gL, zlab if zlab is not None else f"① zL = {cz(zL)}", u=U.get("zL"))
    lab(ax, gy, f"② yL = {cz(yL)}\nWTG {vn(WTG(gy), 3)}", u=U.get("yL"))
    ray(ax, gy)
    arc_rot(ax, gy, sol["d"], color=BLUE)
    gd = sol["loc"]
    ray(ax, gd)
    lab(ax, gd, f"③{tag} {cz(sol['yd'])}\nWTG {vn(WTG(gd), 3)}", u=U.get("yd"))
    arc_re(ax, 1.0, sol["yd"].imag, 0.0, color=ORANGE)
    b = sol["bs"]
    l = stub_len(b, kind)
    start = -1 + 0j if kind == "open" else 1 + 0j
    arc_rot(ax, start, l, color=ORANGE, ls=STUB_LS, lw=2.8, zorder=6)
    tgt = loc(1j * b)
    lab(ax, tgt, f"đích stub {jb(b)}\nWTG {vn(WTG(tgt), 3)}", inward=True, off=0.06, u=U.get("tgt"))
    pt(ax, 0j)
    return l


def legend_stub(ax, kind, extra=None, bbox=(-0.03, -0.12)):
    items = [Line2D([0], [0], color=BLUE, lw=2.2, label="đi dọc dây về nguồn (chiều kim đồng hồ)"),
             Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS,
                    label=("stub hở: từ y = 0 (WTG 0)" if kind == "open" else "stub ngắn: từ y = ∞ (WTG 0,25)")),
             Line2D([0], [0], color=ORANGE, lw=2.2, label="stub cộng jb: đi trên vòng g = 1 về tâm"),
             Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 1 (đọc nhãn y)")]
    if extra:
        items += extra
    ax.legend(handles=items, loc="lower left", bbox_to_anchor=bbox, fontsize=8.8, frameon=False, handlelength=2.6)


def report(name, zL, kind_list=("short", "open"), f=None, Z0=50):
    yL = 1 / zL
    print(f"\n=== {name}: zL={zL:.4f} yL={yL:.4f} |G|={abs(loc(zL)):.4f} VSWR={(1+abs(loc(zL)))/(1-abs(loc(zL))):.3f} WTG(zL)={WTG(loc(zL)):.4f} WTG(yL)={WTG(loc(yL)):.4f}")
    sols = single_stub(yL)
    for k, s in enumerate(sols, 1):
        chk = zin(yL, s["d"])
        line = f" sol{k}: d={s['d']:.4f} yd={s['yd']:.4f} (check {chk:.4f}) WTG={WTG(s['loc']):.4f} b_stub={s['bs']:+.4f} WTGtgt={WTG(loc(1j*s['bs'])):.4f}"
        for kd in kind_list:
            line += f" {kd}={stub_len(s['bs'], kd):.4f}"
        if f:
            B = s["bs"] / Z0; w = 2 * np.pi * f
            line += f" | lumped: {'C %.2f pF' % (B / w * 1e12) if B > 0 else 'L %.2f nH' % (1 / (w * -B) * 1e9)}"
        print(line)
    return sols


# ---------------------------------------------------------------- fig 0: concept
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.6))
ax = axs[0]
base(ax, title="(a) Dây chêm: y = jb, nằm trên vòng ngoài")
arc_rot(ax, -1 + 0j, 0.125, color=ORANGE, ls=STUB_LS, lw=2.8)
arc_rot(ax, 1 + 0j, 0.125, color=ORANGE, ls=STUB_LS, lw=2.8)
lab(ax, -1 + 0j, "stub hở bắt đầu ở\ny = 0 (WTG 0)", inward=True, off=0.06, dy=0.03)
lab(ax, 1 + 0j, "stub ngắn bắt đầu ở\ny = ∞ (WTG 0,25)", inward=True, off=0.06, dy=0.03)
lab(ax, loc(1j), "hở dài 0,125λ:\ny = +j1 (dung)", inward=True, off=0.06)
lab(ax, loc(-1j), "ngắn dài 0,125λ:\ny = −j1 (cảm)", inward=True, off=0.06)
ax.text(0, -0.28, "Dài thêm l thì quay thêm l\ntheo chiều kim đồng hồ (như 02a)", ha="center", fontsize=9.3, color=INK,
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9))
ax = axs[1]
zc = 2 + 1j; yc = 1 / zc
print("concept: yL", yc)
base(ax, title="(b) Ý tưởng: đi dọc dây tới vòng g = 1,\nrồi stub triệt phần ảo")
gy = loc(yc)
circle_swr(ax, abs(gy)); g1(ax)
ss = single_stub(yc)
for k, s in enumerate(ss, 1):
    arc_rot(ax, gy, s["d"], color=BLUE, lw=2.0 if k == 1 else 1.6, ls="-" if k == 1 else (0, (6, 3)))
    arc_re(ax, 1.0, s["yd"].imag, 0.0, color=ORANGE)
    lab(ax, s["loc"], f"nghiệm {k}: y = 1 {'+' if s['yd'].imag > 0 else '−'} jb\nstub cho {'−' if s['yd'].imag > 0 else '+'}jb", off=0.06)
lab(ax, gy, f"yL = {cvn(yc, 1)}", off=0.06)
lab(ax, 0j, "tâm: y = 1", off=0.0, dx=-0.05, dy=-0.05)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.0, label="dọc dây tới giao điểm 1 (d ngắn)"),
                   Line2D([0], [0], color=BLUE, lw=1.6, ls=(0, (6, 3)), label="dọc dây tới giao điểm 2"),
                   Line2D([0], [0], color=ORANGE, lw=2.2, label="stub: đi trên vòng g = 1 về tâm"),
                   Line2D([0], [0], color=BLUE, lw=0.9, ls=(0, (2, 2.5)), label="vòng SWR"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 1 (đọc nhãn y)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.12), fontsize=8.8, frameon=False, handlelength=2.6)
fig.tight_layout()
save(fig, OUT + "stub-0-y-tuong.png")

# ---------------------------------------------------------------- fig 1: worked example 25 - j50
zL = 0.5 - 1j
sols = report("Bai mau 25-j50, 100 MHz", zL, f=100e6)
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
stub_panel(axs[0], zL, sols[0], "short", "Nghiệm 1: d = 0,063λ, stub ngắn 0,090λ",
           U=dict(zL=-1, yL=-1 + 0.4j, yd=1 - 0.6j, tgt=-1 + 0.25j))
legend_stub(axs[0], "short")
stub_panel(axs[1], zL, sols[1], "open", "Nghiệm 2: d = 0,207λ, stub hở 0,160λ",
           U=dict(zL=-1, yL=-1 + 0.4j, yd=1, tgt=-1 - 0.25j))
legend_stub(axs[1], "open")
fig.tight_layout()
save(fig, OUT + "stub-1-bai-mau.png")

# ---------------------------------------------------------------- fig 2: exercises p.99 and p.94-96
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
zL = (30 - 20j) / 50
sols = report("p.99 Bai 4: 30-j20, open stub", zL, kind_list=("open",))
stub_panel(axs[0], zL, sols[0], "open", "Bài 3: ZL = 30 − j20 Ω, nghiệm 1 (stub hở)",
           U=dict(zL=-1 - 0.3j, yL=1 - 0.2j, yd=1 - 0.5j))
s2 = sols[1]
lab(axs[0], s2["loc"], f"nghiệm 2: {cz(s2['yd'])}\n(d = {vn(s2['d'], 3)}λ)", off=0.07, u=-1 + 0.5j)
legend_stub(axs[0], "open")
Vs = 2.0; Rs = 50
G = abs(loc(zL)); Pmax = Vs ** 2 / (4 * Rs)
print(f" Pmax={Pmax*1e3:.3f} mW, before={Pmax*(1-G**2)*1e3:.3f} mW")

ax = axs[1]
zL = (30 - 40j) / 50
sols = report("p.94-96 Bai 1: 30-j40, short stub", zL, kind_list=("short",))
yL = 1 / zL; gy = loc(yL)
d_s, l_s = 0.2083, 0.1136
yd = zin(yL, d_s); ys = -1j / np.tan(2 * np.pi * l_s); ytot = yd + ys
Gt = (1 - ytot) / (1 + ytot)
print(f" slide design: y(d)={yd:.4f} y_stub={ys:.4f} total={ytot:.4f} |G|={abs(Gt):.4f} SWR={(1+abs(Gt))/(1-abs(Gt)):.3f}")
for k, s in enumerate(sols, 1):
    print(f"  correct pair {k}: d={s['d']:.4f} short={short_stub_len(s['bs']):.4f}")
base(ax, title="Bài 4: tìm lỗi (ZL = 30 − j40 Ω, stub ngắn)")
circle_swr(ax, abs(gy)); g1(ax)
jump(ax, loc(zL), gy)
lab(ax, loc(zL), "① zL = 0,6 − j0,8", u=-1 + 1.3j)
lab(ax, gy, "② yL = 0,6 + j0,8\nWTG 0,125", u=-1 + 0.3j)
arc_rot(ax, gy, d_s, color=BLUE)
lab(ax, loc(yd), "③ 1 − j1,155\nWTG 0,333", off=0.06, u=-1 - 0.5j)
arc_re(ax, 1.0, yd.imag, ytot.imag, color=ORANGE)
ax.plot([loc(ytot).real], [loc(ytot).imag], marker="X", ms=11, color=INK, mec="white", mew=1.2, zorder=9)
ax.text(loc(ytot).real - 0.02, loc(ytot).imag - 0.07, "④ 1 − j2,309\nSWR 7,19 (sai)", fontsize=9.3, ha="center",
        va="top", fontweight="bold", bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.9), zorder=9)
arc_re(ax, 1.0, yd.imag, 0.0, color=ORANGE, ls=(0, (1.5, 1.5)), lw=2.0)
arc_rot(ax, 1 + 0j, l_s, color=ORANGE, ls=STUB_LS, lw=2.8)
lab(ax, loc(-1.1547j), "stub 0,1136λ\ncho −j1,155", inward=True, off=0.06)
pt(ax, 0j)
s1 = sols[0]
lab(ax, s1["loc"], "đúng: d = 0,0417λ\n1 + j1,155", off=0.06)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.2, label="dọc dây 0,2083λ về nguồn"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS, label="stub ngắn 0,1136λ (từ WTG 0,25)"),
                   Line2D([0], [0], color=ORANGE, lw=2.2, label="cộng −j1,155: đi xa tâm (sai)"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=(0, (1.5, 1.5)), label="cần +j1,155 để về tâm"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 1 (đọc nhãn y)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.12), fontsize=8.8, frameon=False, handlelength=2.6)
fig.tight_layout()
save(fig, OUT + "stub-2-tl.png")

# ---------------------------------------------------------------- HK241 C1
print("\n=== HK241 C1 ===")
S = 8 / 2; rho = (S - 1) / (S + 1); th = 720 * 0.08
GL = rho * np.exp(1j * np.radians(th)); zL = val(GL)
print(f" S={S} rho={rho} theta={th} GL={GL:.4f} zL={zL:.4f} ZL={zL*50:.3f}")
sols = report("HK241", zL, kind_list=("open",))
Pav = 5 ** 2 / (8 * 50)
print(f" Pav={Pav*1e3:.2f} mW before={Pav*(1-rho**2)*1e3:.2f} mW | |V+|=2.5 -> Vmax={2.5*(1+rho)} Vmin={2.5*(1-rho)}")
print(f" using 8V/2V: P_L=Vmax*Vmin/(2Z0)={8*2/100*1e3:.1f} mW")
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
for k, (ax, s) in enumerate(zip(axs, sols), 1):
    if k == 1:
        stub_panel(ax, zL, s, "open", f"HK241 (a) và (b) nghiệm 1: d = {vn(s['d'], 3)}λ, stub hở {vn(open_stub_len(s['bs']), 3)}λ",
                   U=dict(zL=-1 + 0.8j, yd=1 + 0.3j), zlab="①")
        arc_rot(ax, rho + 0j, 0.08, color=BLUE, ccw=True, lw=1.6, ls=(0, (6, 3)))
        lab(ax, rho + 0j, "Vmax: z = 4\nWTG 0,25", off=0.05, u=1 - 0.5j)
        legend_stub(ax, "open", extra=[Line2D([0], [0], color=BLUE, lw=1.6, ls=(0, (6, 3)),
                                              label="(a) từ bụng đi về tải 0,08λ (ngược chiều)")])
    else:
        stub_panel(ax, zL, s, "open", f"HK241 (b) nghiệm 2: d = {vn(s['d'], 3)}λ, stub hở {vn(open_stub_len(s['bs']), 3)}λ",
                   U=dict(zL=-1 + 0.4j, yd=1 - 1j), zlab=f"① zL = {cz(zL)}\nWTG 0,17")
        legend_stub(ax, "open")
fig.tight_layout()
save(fig, OUT + "stub-hk241.png")

# ---------------------------------------------------------------- HK243 C1(d)
print("\n=== HK243 C1(d) ===")
Gt = 0.5 * np.exp(-1j * np.radians(30)); zt = val(Gt); yt = 1 / zt
print(f" target zt={zt:.4f} yt={yt:.4f} WTG(zt)={WTG(Gt):.4f}")
yL = 2.0 + 0j
print(" g range on |G|=1/3 circle: [", 1 / 2, ",", 2, "]  need g =", round(yt.real, 4))
bb = np.sqrt(5 / 3)
for b in (bb, -bb):
    y1 = yL + 1j * b; z1 = 1 / y1; G1 = loc(z1)
    d = cw_dist(G1, Gt)
    print(f" b={b:+.4f} open l={open_stub_len(b):.4f} y={y1:.4f} WTG(y)={WTG(loc(y1)):.4f} z={z1:.4f} G={abs(G1):.4f}/_{np.degrees(np.angle(G1)):.2f} WTG(z)={WTG(G1):.4f} d={d:.4f} check={zin(z1, d):.4f}")
fig, axs = plt.subplots(1, 2, figsize=(12.6, 6.8))
ax = axs[0]
base(ax, title="HK243(d): vì sao cách làm chuẩn không được")
circle_swr(ax, 1 / 3)
circle_aux(ax, (yt.real / (1 + yt.real), 0), 1 / (1 + yt.real))
gy = loc(yL)
lab(ax, gy, "yL = 2", off=0.05)
lab(ax, 1 / 3 * np.exp(1j * np.pi), "g nhỏ nhất\ntrên vòng SWR: 0,5", off=0.05, dy=0.02)
lab(ax, loc(yt), f"đích yt = {cz(yt)}", off=0.05, bold=True, u=1 + 1j)
ax.text(0.3, -0.45, "vòng g = 0,354 nằm ngoài\nvòng SWR |Γ| = 1/3:\nkhông có giao điểm", ha="center", fontsize=9.3,
        bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.9), zorder=9)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=0.9, ls=(0, (2, 2.5)), label="vòng SWR của tải (|Γ| = 1/3)"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng g = 0,354 (đọc nhãn y)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.08), fontsize=8.8, frameon=False, handlelength=2.6)
ax = axs[1]
base(ax, title="Giả thiết: stub hở tại tải, rồi đoạn dây d")
b = bb; y1 = yL + 1j * b; z1 = 1 / y1; G1 = loc(z1); d = cw_dist(G1, Gt)
circle_swr(ax, 0.5)
lab(ax, loc(yL), "① yL = 2", off=0.05, dy=-0.03)
arc_re(ax, 2.0, 0.0, b, color=ORANGE)
lab(ax, loc(y1), "② y = 2 + j1,291", off=0.06, u=-0.3 + 1j)
jump(ax, loc(y1), G1)
lab(ax, G1, "③ z = 0,353 − j0,228\nWTG 0,460", off=0.06, u=0.3 - 1j)
arc_rot(ax, G1, d, color=BLUE)
ray(ax, G1); ray(ax, Gt)
lab(ax, Gt, "④ đích\nWTG 0,292", off=0.06, bold=True, u=1 - 0.2j)
arc_rot(ax, -1 + 0j, open_stub_len(b), color=ORANGE, ls=STUB_LS, lw=2.8)
lab(ax, loc(1j * b), "stub hở 0,145λ\ncho +j1,291", inward=True, off=0.06)
ax.legend(handles=[Line2D([0], [0], color=ORANGE, lw=2.2, label="stub tại tải: đi trên vòng g = 2"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS, label="chiều dài stub hở (từ WTG 0)"),
                   Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label="y → z: đối xứng qua tâm"),
                   Line2D([0], [0], color=BLUE, lw=2.2, label=f"đoạn dây d = {vn(d, 3)}λ về nguồn"),
                   Line2D([0], [0], color=BLUE, lw=0.9, ls=(0, (2, 2.5)), label="vòng |Γ| = 0,5")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.12), fontsize=8.8, frameon=False, handlelength=2.6)
fig.tight_layout()
save(fig, OUT + "stub-hk243d.png")
