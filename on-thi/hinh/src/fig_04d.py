"""Figures for 04d (matching networks of an amplifier) and the Smith charts of chua-de/HK241-C3, HK242-C3,
HK243-C3, HK231-C3. Every point is placed where it sits on the paper Z chart (values read as y at (y-1)/(y+1)).
All numbers are printed by check_04d.py."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from smithplot import *
from smith import wtg as WTG, single_stub, open_stub_len, short_stub_len, zin, cw_dist
from amp import P, scm, gout, zn, yn, lnet, stub_then_line, line_then_stub
from snet import smatrix

exec(open("fig_02c.py", encoding="utf-8").read().split("def g1(ax):")[0].split("STUB_LS = (0, (3, 2))")[1])  # nv, cz, jb, lab
OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
STUB_LS = (0, (3, 2))


def stub_len(b, kind):
    return open_stub_len(b) if kind == "open" else short_stub_len(b)


def stub_arc(ax, b, kind, U=None, text=None):
    L = stub_len(b, kind)
    start = -1 + 0j if kind == "open" else 1 + 0j
    if L > 1e-9:
        arc_rot(ax, start, L, color=ORANGE, ls=STUB_LS, lw=2.8, zorder=6)
    tgt = loc(1j * b)
    lab(ax, tgt, text or f"đích stub {jb(b)}\nWTG {vn(WTG(tgt), 3)}", inward=True, off=0.06, u=U)
    return L


def vpanel(ax, zv, sol, kind, title, U=None, zname="① tải ảo z"):
    """Conjugate (virtual-load) method: match zv to the centre with a line then a shunt stub."""
    U = U or {}
    yv = 1 / zv
    gz, gy = loc(zv), loc(yv)
    base(ax, title=title)
    circle_swr(ax, abs(gz))
    circle_aux(ax, (0.5, 0), 0.5)
    jump(ax, gz, gy)
    lab(ax, gz, f"{zname} = {cz(zv)}", u=U.get("z"))
    ray(ax, gy)
    if 1e-9 < sol["d"] < 0.5 - 1e-9:
        lab(ax, gy, f"② y = {cz(yv)}\nWTG {vn(WTG(gy), 3)}", u=U.get("y"))
        arc_rot(ax, gy, sol["d"], color=BLUE)
        gd = sol["loc"]
        ray(ax, gd)
        lab(ax, gd, f"③ {cz(sol['yd'])}\nWTG {vn(WTG(gd), 3)}", u=U.get("yd"))
    else:
        lab(ax, gy, f"② = ③ y = {cz(yv)}\nđã nằm trên vòng g = 1 (d = 0)", u=U.get("y"))
    arc_re(ax, 1.0, sol["yd"].imag, 0.0, color=ORANGE)
    L = stub_arc(ax, sol["bs"], kind, U=U.get("tgt"))
    pt(ax, 0j)
    return L


def leg_v(ax, kind, d, L, bbox=(-0.03, -0.13), first="tải ảo → y: đối xứng qua tâm"):
    items = [Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label=first),
             Line2D([0], [0], color=BLUE, lw=2.2, label=(f"đoạn dây d = {vn(d, 4)}λ (chiều kim đồng hồ)" if d > 1e-9
                                                         else "không cần đoạn dây: y đã ở trên vòng g = 1")),
             Line2D([0], [0], color=ORANGE, lw=2.2, label="stub: đi trên vòng g = 1 về tâm"),
             Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS,
                    label=(f"stub hở {vn(L, 4)}λ: từ y = 0 (WTG 0)" if kind == "open"
                           else f"stub ngắn {vn(L, 4)}λ: từ y = ∞ (WTG 0,25)"))]
    ax.legend(handles=items, loc="lower left", bbox_to_anchor=bbox, fontsize=8.8, frameon=False, handlelength=2.6)


def report(name, zv, kind="open"):
    print(f"  {name}: zv = {zv:.4f}")
    for k, s in enumerate(single_stub(1 / zv), 1):
        print(f"     sol{k}: d = {s['d']:.4f} yd = {s['yd']:.4f} b = {s['bs']:+.4f} {kind} = {stub_len(s['bs'], kind):.4f}")
    return single_stub(1 / zv)


# ================================================================ kd-3-hai-cach-nhin: Pozar 12.3 input network
S = (P(0.72, -116), P(0.03, 57), P(2.60, 76), P(0.73, -54))
GMS, GML, _ = scm(S)
zv = zn(np.conj(GMS))
sols = report("Pozar 12.3 input", zv)
s2 = sols[1]
fig, axs = plt.subplots(1, 2, figsize=(12.8, 7.0))
L = vpanel(axs[0], zv, s2, "open", "(a) Cách 1: tải ảo z = Zin của transistor / 50\n(giống hệt 02c), đi từ tải ảo về tâm",
           U=dict(z=-1 - 0.3j, y=1 + 0.2j, yd=1 - 0.4j, tgt=-0.6 - 1j), zname="① tải ảo")
leg_v(axs[0], "open", s2["d"], L)
ax = axs[1]
base(ax, title="(b) Cách 2: đứng ở nguồn 50 Ω (tâm), đi về cực G\nphải tới đúng ΓMS")
b = s2["bs"]
y1 = 1 + 1j * b
g1p = loc(y1)
circle_aux(ax, (0.5, 0), 0.5)
circle_swr(ax, abs(g1p))
arc_re(ax, 1.0, 0.0, b, color=ORANGE)
ray(ax, g1p)
lab(ax, g1p, f"② sau stub: y = {cz(y1)}\nWTG {vn(WTG(g1p), 3)}", u=1 + 0.35j)
arc_rot(ax, g1p, s2["d"], color=BLUE)
yt = yn(GMS)
gyt = loc(yt)
ray(ax, gyt)
lab(ax, gyt, f"③ sau dây d: y = {cz(yt)}\nWTG {vn(WTG(gyt), 3)}", u=0.6 - 1j)
jump(ax, gyt, GMS)
lab(ax, GMS, "④ đọc nhãn z: ΓMS = 0,872∠123,4°\n(z = 0,088 + j0,535)", u=-1 + 0.5j, bold=True)
lab(ax, 0j, "① nguồn 50 Ω: y = 1", u=-0.3 - 1j, off=0.05)
stub_arc(ax, b, "open", U=-0.5 - 1j)
ax.legend(handles=[Line2D([0], [0], color=ORANGE, lw=2.2, label=f"stub {jb(b)} tại nguồn: từ tâm đi trên vòng g = 1"),
                   Line2D([0], [0], color=BLUE, lw=2.2, label=f"đoạn dây {vn(s2['d'], 4)}λ về phía cực G (chiều kim đồng hồ)"),
                   Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label="y → z: đối xứng qua tâm"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS, label=f"stub hở {vn(L, 4)}λ (từ WTG 0)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.13), fontsize=8.8, frameon=False, handlelength=2.6)
fig.suptitle("Pozar Ex 12.3 = thầy Hiếu Example 1, mạng vào: cùng d = 0,119λ, stub hở 0,206λ (khớp slide tr. 72)",
             fontsize=12, fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, OUT + "kd-3-hai-cach-nhin.png")

# ================================================================ kd-3-bai-mau-q3: Review Q3 (c)
Sq3 = (P(0.460, -142.0), P(0.108, 27.0), P(3.850, 31.5), P(0.275, -86.5))
GMS, GML, _ = scm(Sq3)
fig, axs = plt.subplots(1, 2, figsize=(12.8, 7.0))
ax = axs[0]
zv = zn(np.conj(GMS))
sA, sB = [q for q in lnet(zv) if q["kind"] == "Gamma"]
base(ax, title="(a) Net_G bằng L, C (3 GHz): kiểu Γ\nnối tiếp L sát cực G, song song C phía nguồn")
circle_aux(ax, (-0.5, 0), 0.5)
gz = loc(zv)
arc_re(ax, zv.real, zv.imag, sA["mid"].imag, color=AQUA)
jump(ax, loc(sA["mid"]), loc(1 / sA["mid"]))
arc_re(ax, 1.0, (1 / sA["mid"]).imag, 0.0, color=ORANGE)
lab(ax, gz, f"① tải ảo z = {cz(zv)}\n(Zin transistor / 50)", u=-1 - 0.6j)
lab(ax, loc(sA["mid"]), f"② z = {cz(sA['mid'])}\n(trên vòng ảnh g = 1)", u=-1 + 0.5j)
lab(ax, loc(1 / sA["mid"]), f"③ y = {cz(1 / sA['mid'])}", u=1 - 0.3j)
lab(ax, 0j, "④ tâm", u=-0.4 + 1j, off=0.05)
ax.plot([loc(sB["mid"]).real], [loc(sB["mid"]).imag], marker="o", ms=7, mfc="white", mec=INK2, mew=1.4, zorder=8)
ax.text(loc(sB["mid"]).real + 0.05, loc(sB["mid"]).imag - 0.05, "nghiệm B: z = 0,141 − j0,348\n(tụ nối tiếp, cuộn song song)",
        fontsize=8.6, color=INK2, va="top", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=9)
ax.legend(handles=[Line2D([0], [0], color=AQUA, lw=2.2, label="nối tiếp x = +0,562 → L = 1,49 nH (đi trên vòng r = 0,141)"),
                   Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label="z → y: đối xứng qua tâm"),
                   Line2D([0], [0], color=ORANGE, lw=2.2, label="song song b = +2,469 → C = 2,62 pF (vòng g = 1)"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label="vòng ảnh của g = 1 (đọc nhãn z)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.13), fontsize=8.8, frameon=False, handlelength=2.6)
zo = zn(np.conj(GML))
so = report("Review Q3 Net_D", zo)
L = vpanel(axs[1], zo, so[1], "open", "(b) Net_D: dây + stub hở (Z0 = 50 Ω)\nnghiệm 2 (stub ngắn hơn λ/4)",
           U=dict(z=-1 - 0.2j, y=-1 + 0.25j, yd=1 - 0.3j, tgt=0.8 + 1j), zname="① tải ảo")
leg_v(axs[1], "open", so[1]["d"], L)
fig.suptitle("Review Question 3 (c): quỹ đạo trên giấy Smith", fontsize=12.5, fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, OUT + "kd-3-bai-mau-q3.png")


# ================================================================ HK241 / HK242: open stubs both sides
def exam_fig(S, name, fname, Ug, Ud, pick_g=0, pick_d=1):
    GMS, GML, _ = scm(S)
    fig, axs = plt.subplots(1, 2, figsize=(12.8, 7.0))
    zg, zd = zn(np.conj(GMS)), zn(np.conj(GML))
    sg, sd_ = report(name + " Net_G", zg), report(name + " Net_D", zd)
    Lg = vpanel(axs[0], zg, sg[pick_g], "open",
                f"(a) Mạng vào (cực G): nghiệm {pick_g+1}\nd = {vn(sg[pick_g]['d'], 4)}λ, stub hở {vn(open_stub_len(sg[pick_g]['bs']), 4)}λ",
                U=Ug, zname="① tải ảo")
    leg_v(axs[0], "open", sg[pick_g]["d"], Lg)
    Ld = vpanel(axs[1], zd, sd_[pick_d], "open",
                f"(b) Mạng ra (cực D): nghiệm {pick_d+1}\nd = {vn(sd_[pick_d]['d'], 4)}λ, stub hở {vn(open_stub_len(sd_[pick_d]['bs']), 4)}λ",
                U=Ud, zname="① tải ảo")
    leg_v(axs[1], "open", sd_[pick_d]["d"], Ld)
    fig.suptitle(f"{name}: hai mạch phối hợp bằng dây + stub hở", fontsize=12.5, fontweight="bold", y=1.0)
    fig.tight_layout()
    save(fig, OUT + fname)


exam_fig((P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3)), "HK241 C3 (3 GHz)", "kd-hk241-c3.png",
         Ug=dict(z=-0.3 - 1j, y=1 + 0.6j, yd=1 - 0.35j, tgt=-0.6 - 1j), Ud=dict(z=-1 - 0.2j, y=-1 + 0.25j, yd=1 - 0.3j, tgt=0.8 + 1j))
exam_fig((P(0.450, -140.5), P(0.101, 26.8), P(3.998, 33.9), P(0.265, -88.9)), "HK242 C3 (5 GHz)", "kd-hk242-c3.png",
         Ug=dict(z=-1 - 0.4j, y=1 + 0.3j, yd=1 - 0.35j, tgt=-0.6 - 1j), Ud=dict(z=-1 - 0.2j, y=1 + 0.3j, yd=1 - 0.3j, tgt=-0.5 - 1j))

# ================================================================ HK243 C3 (d): short stubs
els = [("Z", 1, 3, 10), ("Z", 3, 0, -20j), ("G", 4, 0, 3, 0, 0.5), ("Z", 4, 0, 80), ("Z", 4, 2, 20j)]
Sm = smatrix(els, [1, 2])
S = (Sm[0, 0], Sm[0, 1], Sm[1, 0], Sm[1, 1])
zi, zo = zn(S[0]), zn(S[3])          # virtual loads = targets* = S11, S22
si, so = report("HK243 input", zi, "short"), report("HK243 output", zo, "short")
s0 = dict(si[1])                      # d = 0.5 = same as 0
s0["d"] = 0.0
fig, axs = plt.subplots(1, 2, figsize=(12.8, 7.0))
L = vpanel(axs[0], zi, s0, "short", "(a) Mạng vào: tải ảo = S11 (z = 0,2 − j0,4)\nstub ngắn ngay tại cực G (d = 0)",
           U=dict(z=-1 - 0.3j, y=1 + 0.3j, tgt=-0.2 - 1j), zname="① tải ảo")
leg_v(axs[0], "short", 0.0, L)
L = vpanel(axs[1], zo, so[0], "short", "(b) Mạng ra: tải ảo = S22 (z = 1,6 + j0,4)\nnghiệm 1: d = 0,1817λ, stub ngắn 0,1675λ",
           U=dict(z=1 + 0.5j, y=-1 - 0.3j, yd=1 + 0.5j, tgt=-0.3 + 1j), zname="① tải ảo")
leg_v(axs[1], "short", so[0]["d"], L)
fig.suptitle("HK243 C3 (d): phối hợp bằng stub ngắn mạch (S12 = 0 nên tải ảo chính là S11, S22)",
             fontsize=12.5, fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, OUT + "kd-hk243-c3.png")

# ================================================================ HK231 C3 (b): general (forward) method
S = (P(0.72, -116), P(0.03, 57), P(2.6, 76), P(0.73, -54))
GS = P(0.25, -120)
GL = np.conj(gout(S, GS))
fig, axs = plt.subplots(1, 2, figsize=(12.8, 7.0))
# (a) input: 25-ohm source, line at the source, stub at the gate
ax = axs[0]
s = line_then_stub(2 + 0j, GS)[0]
print("HK231 input sol1", s)
base(ax, title="(a) Mạng vào: nguồn 25 Ω → dây d → stub tại cực G\nphải tới ΓS = 0,25∠−120°")
gS0 = loc(2 + 0j)
circle_swr(ax, abs(gS0))
gS_ = s["yt"].real
circle_aux(ax, (gS_ / (1 + gS_), 0), 1 / (1 + gS_))
lab(ax, gS0, "① nguồn 25 Ω: y = 2\nWTG 0,25", u=1 + 0.7j, off=0.05)
arc_rot(ax, gS0, s["d"], color=BLUE)
g1p = loc(s["y1"])
ray(ax, g1p)
lab(ax, g1p, f"② y = {cz(s['y1'])}\nWTG {vn(WTG(g1p), 3)}", u=0.6 - 1j)
arc_re(ax, gS_, s["y1"].imag, s["yt"].imag, color=ORANGE)
gyt = loc(s["yt"])
lab(ax, gyt, f"③ y = {cz(s['yt'])}\nWTG {vn(WTG(gyt), 3)}", u=1 + 0.5j)
jump(ax, gyt, GS)
lab(ax, GS, "④ đọc nhãn z: ΓS = 0,25∠−120°\n(z = 0,714 − j0,330)", u=-1 - 0.6j, bold=True)
stub_arc(ax, s["b_stub"], "open", U=-0.4 + 1j)
ax.legend(handles=[Line2D([0], [0], color=BLUE, lw=2.2, label=f"dây d = {vn(s['d'], 4)}λ từ nguồn về cực G (|Γ| = 1/3)"),
                   Line2D([0], [0], color=ORANGE, lw=2.2, label=f"stub {jb(s['b_stub'], 4)}: đi trên vòng g = {vn(gS_, 3)}"),
                   Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label=f"vòng g = {vn(gS_, 3)} (đọc nhãn y)"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS, label=f"stub hở {vn(open_stub_len(s['b_stub']), 4)}λ (từ WTG 0)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.13), fontsize=8.8, frameon=False, handlelength=2.6)
# (b) output: ZL = 25 + j25, stub at the load, line toward the drain
ax = axs[1]
s = stub_then_line(1 - 1j, GL)[0]
print("HK231 output sol1", s)
base(ax, title="(b) Mạng ra: tải 25 + j25 Ω → stub tại tải → dây d\nphải tới ΓL = Γout* = 0,735∠52,7°")
gL0 = loc(1 - 1j)
circle_aux(ax, (0.5, 0), 0.5)
circle_swr(ax, abs(GL))
lab(ax, loc(0.5 + 0.5j), "zL = 0,5 + j0,5", u=1 + 0.3j, off=0.05)
jump(ax, loc(0.5 + 0.5j), gL0)
lab(ax, gL0, "① yL = 1 − j1\nWTG 0,338", u=-0.2 - 1j, off=0.05)
arc_re(ax, 1.0, -1.0, s["y1"].imag, color=ORANGE)
g1p = loc(s["y1"])
ray(ax, g1p)
lab(ax, g1p, f"② y = {cz(s['y1'])}\nWTG {vn(WTG(g1p), 3)}", u=1 + 0.4j)
arc_rot(ax, g1p, s["d"], color=BLUE)
gyt = loc(s["yt"])
ray(ax, gyt)
lab(ax, gyt, f"③ y = {cz(s['yt'])}\nWTG {vn(WTG(gyt), 3)}", u=-1 - 0.2j)
jump(ax, gyt, GL)
lab(ax, GL, "④ đọc nhãn z: ΓL = 0,735∠52,7°\n(z = 0,709 + j1,801)", u=-0.3 + 1j, bold=True)
stub_arc(ax, s["b_stub"], "open", U=0.3 - 1j)
ax.legend(handles=[Line2D([0], [0], color=ORANGE, lw=2.2, label=f"stub {jb(s['b_stub'], 4)} tại tải: đi trên vòng g = 1"),
                   Line2D([0], [0], color=BLUE, lw=2.2, label=f"dây d = {vn(s['d'], 4)}λ từ tải về cực D"),
                   Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label="z ↔ y: đối xứng qua tâm"),
                   Line2D([0], [0], color=ORANGE, lw=2.0, ls=STUB_LS, label=f"stub hở {vn(open_stub_len(s['b_stub']), 4)}λ (từ WTG 0)")],
          loc="lower left", bbox_to_anchor=(-0.03, -0.13), fontsize=8.8, frameon=False, handlelength=2.6)
fig.suptitle("HK231 C3 (b): đầu cuối không phải 50 Ω, đi từ nguồn / tải về transistor", fontsize=12.5,
             fontweight="bold", y=1.0)
fig.tight_layout()
save(fig, OUT + "kd-hk231-c3.png")
