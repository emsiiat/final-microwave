"""Step-by-step figure for Net_G of HK241 C3 (3 GHz): virtual-load method, then the forward check.
Taught in chat (B5, 20/12). Every number is recomputed here from the S row; nothing is typed in by hand.
Output: hinh/kd-5-netG-tung-buoc.png"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from smithplot import (base, arc_rot, arc_re, jump, circle_swr, circle_aux, pt, ray, save, loc, vn,
                       BLUE, ORANGE, INK, INK2, AUX)
from smith import wtg as WTG, open_stub_len
from amp import P, scm

OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"
STUB_LS = (0, (3, 2))

S = (P(0.411, -165.5), P(0.119, 23.1), P(3.736, 22.7), P(0.240, -97.3))  # s11, s12, s21, s22
GMS, GML, _ = scm(S)
Gv = np.conj(GMS)                      # virtual load = Z_in of the transistor at SCM
zv = (1 + Gv) / (1 - Gv)
yv = 1 / zv
b = 2 * abs(Gv) / np.sqrt(1 - abs(Gv) ** 2)
yd = 1 - 1j * b                        # solution 1 (stub b > 0, shorter open stub)
yd2 = 1 + 1j * b
gz, gy, gd, gd2 = loc(zv), loc(yv), loc(yd), loc(yd2)
d = (WTG(gd) - WTG(gy)) % 0.5
bs = b
L = open_stub_len(bs)
# forward check: source (centre) -> stub +jb -> line d toward the gate
y0 = 1 + 1j * bs
t = np.tan(2 * np.pi * d)
yG = (y0 + 1j * t) / (1 + 1j * y0 * t)
GS = (1 - yG) / (1 + yG)
assert abs(GS - GMS) < 1e-9, (GS, GMS)


def cz(c, n=3):
    c = complex(c)
    s = "+" if c.imag >= 0 else "−"
    return f"{vn(c.real, n)} {s} j{vn(abs(c.imag), n)}"


def polv(c, n=3, dg=1):
    return f"{vn(abs(c), n)}∠{vn(np.degrees(np.angle(c)), dg)}°"


def note(ax, g, text, dx, dy, ha="left", va="center"):
    ax.text(g.real + dx, g.imag + dy, text, fontsize=9, color=INK, ha=ha, va=va,
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.92), zorder=9)


def caption(ax, text):
    ax.text(0, -1.42, text, fontsize=9.3, color=INK, ha="center", va="top", linespacing=1.35)


fig, axs = plt.subplots(2, 3, figsize=(17.5, 13.2))
fig.suptitle("HK241 C3, 3 GHz · Net_G bằng dây + stub hở, từng bước (cách tải ảo, rồi kiểm bằng cách đi xuôi)",
             fontsize=14, fontweight="bold", y=0.995)

# (a) target and virtual load
ax = axs[0, 0]
base(ax, title="Bước 1 · Đích ΓMS và tải ảo Γv = ΓMS*")
circle_swr(ax, abs(GMS))
ax.plot([gz.real, GMS.real], [gz.imag, GMS.imag], color=AUX, lw=1.1, ls=":", zorder=4)
pt(ax, GMS, color=ORANGE, ms=8)
note(ax, GMS, f"đích ΓMS = {polv(GMS)}\n(cực G phải thấy khi nhìn về nguồn)", 0.06, 0.16)
pt(ax, gz)
note(ax, gz, f"① tải ảo Γv = {polv(Gv)}\nz = {cz(zv)}  (WTG {vn(WTG(gz), 3)})", 0.06, -0.2)
caption(ax, "Transistor khi SCM có Γin = ΓMS*. Thay nó bằng một tải ảo đúng như vậy:\n"
            "ảnh của ΓMS qua trục ngang. Vẽ vòng |Γ| = " + vn(abs(Gv), 3) + " (nét chấm xanh).")

# (b) to admittance
ax = axs[0, 1]
base(ax, title="Bước 2 · Sang dẫn nạp: đối xứng qua tâm")
circle_swr(ax, abs(Gv))
circle_aux(ax, (0.5, 0), 0.5, label="vòng g = 1", lab_xy=(0.5, 0.56))
jump(ax, gz, gy)
pt(ax, gz)
note(ax, gz, "① z", 0.02, 0.14)
ray(ax, gy)
pt(ax, gy)
note(ax, gy, f"② y = {cz(yv)}\nWTG {vn(WTG(gy), 3)}", -0.05, 0.2, ha="right")
caption(ax, "Stub mắc song song nên làm với y. Điểm y nằm đối xứng với z qua tâm.\n"
            "Tô vòng g = 1 (chính là vòng r = 1, đọc là g): đích của bước 3.")

# (c) rotate toward generator to g = 1
ax = axs[0, 2]
base(ax, title=f"Bước 3 · Đi dọc dây về nguồn tới g = 1: d = {vn(d, 4)}λ")
circle_swr(ax, abs(Gv))
circle_aux(ax, (0.5, 0), 0.5)
pt(ax, gy)
note(ax, gy, f"② WTG {vn(WTG(gy), 3)}", 0.0, 0.12, ha="center")
arc_rot(ax, gy, d, color=BLUE)
ray(ax, gd)
pt(ax, gd)
note(ax, gd, f"③ y = {cz(yd)}\nWTG {vn(WTG(gd), 3)}", 0.05, -0.13)
pt(ax, gd2, color="white", ms=7)
ax.plot([gd2.real], [gd2.imag], marker="o", ms=7, mfc="white", mec=INK, zorder=9)
note(ax, gd2, f"nghiệm 2: {cz(yd2)}\nWTG {vn(WTG(gd2), 3)} (d = {vn((WTG(gd2) - WTG(gy)) % 0.5, 4)}λ)", 0.05, 0.16)
caption(ax, f"Quay theo chiều kim đồng hồ trên vòng |Γ|, gặp vòng g = 1 trước ở ③.\n"
            f"d = WTG③ − WTG② = {vn(WTG(gd), 3)} − {vn(WTG(gy), 3)} = {vn(d, 4)}λ. Đoạn dây này nối vào cực G.")

# (d) stub
ax = axs[1, 0]
base(ax, title=f"Bước 4 · Stub hở +j{vn(bs, 3)}: dài {vn(L, 4)}λ")
circle_aux(ax, (0.5, 0), 0.5)
pt(ax, gd)
note(ax, gd, f"③ {cz(yd)}", -0.02, -0.14, ha="center")
arc_re(ax, 1.0, yd.imag, 0.0, color=ORANGE)
arc_rot(ax, -1 + 0j, L, color=ORANGE, ls=STUB_LS, lw=2.8, zorder=6)
gt = loc(1j * bs)
ray(ax, gt)
pt(ax, gt)
note(ax, gt, f"điểm +j{vn(bs, 3)}\nWTG {vn(WTG(gt), 3)}", -0.05, 0.14, ha="right")
pt(ax, -1 + 0j)
note(ax, -1 + 0j, "y = 0 (hở)\nWTG 0", 0.06, -0.14)
pt(ax, 0j)
note(ax, 0j, "④ tâm: 50 Ω", 0.05, 0.1)
caption(ax, f"Tại ③ phần ảo là −j{vn(b, 3)}: stub phải cho +j{vn(bs, 3)} để y = 1 (cung cam liền).\n"
            f"Stub hở bắt đầu ở y = 0 (WTG 0), quay tới điểm +j{vn(bs, 3)}: l = {vn(WTG(gt), 4)} − 0 = {vn(L, 4)}λ.")

# (e) forward check
ax = axs[1, 1]
base(ax, title="Kiểm · Đi xuôi từ nguồn 50 Ω tới cực G")
circle_swr(ax, abs(GMS))
circle_aux(ax, (0.5, 0), 0.5)
pt(ax, 0j)
note(ax, 0j, "nguồn 50 Ω", 0.05, -0.1)
g1 = loc(y0)
arc_re(ax, 1.0, 0.0, bs, color=ORANGE)
pt(ax, g1)
note(ax, g1, f"+ stub: y = {cz(y0)}\nWTG {vn(WTG(g1), 3)}", -0.03, 0.15, ha="center")
arc_rot(ax, g1, d, color=BLUE)
gG = loc(yG)
pt(ax, gG)
note(ax, gG, f"+ dây {vn(d, 4)}λ:\ny = {cz(yG)}\nWTG {vn(WTG(gG), 3)}", 0.0, -0.3, ha="center")
jump(ax, gG, GS)
pt(ax, GS, color=ORANGE, ms=8)
note(ax, GS, f"đổi về z: Γ = {polv(GS)}\n= ΓMS (đúng đích)", 0.06, 0.2)
caption(ax, "Bắt đầu ở tâm, cộng stub (đi lên trên vòng g = 1), rồi quay chiều kim đồng hồ\n"
            f"đúng d = {vn(d, 4)}λ. Đổi điểm y về z (đối xứng qua tâm): tới đúng ΓMS.")

# (f) schematic
ax = axs[1, 2]
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.set_title("Sơ đồ Net_G (thứ tự trên mạch)", pad=6)
yl = 6.0
ax.add_patch(Rectangle((0.2, yl - 0.9), 1.6, 1.8, fc="white", ec=INK, lw=1.3))
ax.text(1.0, yl, "Nguồn\n50 Ω", ha="center", va="center", fontsize=10)
ax.plot([1.8, 3.4], [yl, yl], color=INK, lw=1.6)
ax.plot([3.4, 3.4], [yl, 3.3], color=ORANGE, lw=4)
ax.text(3.55, 4.4, f"stub hở\n{vn(L, 4)}λ\n(song song)", fontsize=9.5, color=INK, ha="left", va="center")
ax.plot([3.4, 8.0], [yl, yl], color=BLUE, lw=4)
ax.text(5.9, yl + 0.45, f"dây 50 Ω, d = {vn(d, 4)}λ", fontsize=9.5, ha="center", va="bottom")
ax.add_patch(Rectangle((8.0, yl - 0.9), 1.7, 1.8, fc="#f2f2f2", ec=INK, lw=1.3))
ax.text(8.85, yl, "cực G\n(transistor)", ha="center", va="center", fontsize=9.5)
ax.annotate("", xy=(2.0, yl + 1.7), xytext=(7.9, yl + 1.7),
            arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.1))
ax.text(5.0, yl + 2.0, f"đứng ở G nhìn về nguồn: thấy ΓS = ΓMS = {polv(GMS)}", fontsize=9.2,
        ha="center", va="bottom", color=INK)
ax.text(5.0, 1.6, "Phần tử chạm tải ảo (đoạn dây d) nằm sát transistor.\n"
                  "Stub nằm ở phía nguồn 50 Ω.\n"
                  f"Nghiệm 2: d = {vn((WTG(gd2) - WTG(gy)) % 0.5, 4)}λ, stub hở {vn(open_stub_len(-b), 4)}λ (dài hơn, bỏ).",
        fontsize=9.3, ha="center", va="center", linespacing=1.4)

fig.subplots_adjust(left=0.02, right=0.98, top=0.95, bottom=0.03, wspace=0.08, hspace=0.32)
save(fig, OUT + "kd-5-netG-tung-buoc.png")
print("GMS", polv(GMS), "zv", cz(zv), "WTG z", WTG(gz), "yv", cz(yv), "WTG y", WTG(gy), "b", b,
      "d", d, "L", L, "d2", (WTG(gd2) - WTG(gy)) % 0.5, "L2", open_stub_len(-b), "yG", cz(yG), "WTG yG", WTG(gG))
