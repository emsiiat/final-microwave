"""Matplotlib helpers to draw Smith-chart trajectories for the study notes.

Every point is placed at its *paper location* (the Gamma-plane position of the
label value read on a standard Z chart). Values read as y are placed at
(y-1)/(y+1), exactly where a student plots them on the paper chart.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D

BLUE = "#257de0"    # rotation along the main line (constant |Gamma|)
ORANGE = "#f47230"  # shunt element / stub (constant g)
AQUA = "#00b894"    # series element (constant r)
INK = "#191919"
INK2 = "#666666"
GRID = "#cfcfcf"
AUX = "#7a7a7a"     # auxiliary circles (g=1, mirrored, rotated)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "axes.titlesize": 12.5,
    "axes.titleweight": "bold",
})


def vn(x, n=2):
    """Number with decimal comma."""
    s = f"{x:.{n}f}"
    return s.replace(".", ",").replace("-", "−")


def cvn(c, n=2):
    """Complex a + jb with decimal comma."""
    c = complex(c)
    re = vn(c.real, n)
    sign = "+" if c.imag >= 0 else "−"
    return f"{re} {sign} j{vn(abs(c.imag), n)}"


def loc(v):
    if v is None or (isinstance(v, float) and np.isinf(v)):
        return 1 + 0j
    return (v - 1) / (v + 1)


def wtg_angle(w):
    """Angle (rad) of the paper location with WTG reading w."""
    return np.radians((0.25 - w) * 720.0)


def base(ax, wtg_ring=True, labels=True, title=None, r_list=(0.2, 0.5, 1, 2, 5),
         x_list=(0.2, 0.5, 1, 2, 5)):
    ax.set_aspect("equal")
    ax.axis("off")
    lim = 1.27 if wtg_ring else 1.08
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    # resistance circles
    for r in r_list:
        c, rad = r / (1 + r), 1 / (1 + r)
        ax.add_patch(Circle((c, 0), rad, fill=False, lw=0.7, ec=GRID, zorder=1))
        if labels:
            ax.text(c - rad + 0.012, 0.018, vn(r, 1).rstrip("0").rstrip(",") if r < 1 else f"{r:g}",
                    fontsize=8, color=INK2, ha="left", va="bottom", zorder=2)
    # reactance arcs
    rr = np.concatenate([np.linspace(0, 1, 300), np.geomspace(1, 400, 400)])
    for x in x_list:
        for s in (+1, -1):
            v = rr + 1j * s * x
            G = (v - 1) / (v + 1)
            ax.plot(G.real, G.imag, color=GRID, lw=0.7, zorder=1)
            if labels:
                g0 = (1j * s * x - 1) / (1j * s * x + 1)
                ax.text(0.93 * g0.real, 0.93 * g0.imag, ("+" if s > 0 else "−") + f"j{x:g}".replace(".", ","),
                        fontsize=8, color=INK2, ha="center", va="center", zorder=2)
    ax.plot([-1, 1], [0, 0], color=GRID, lw=0.8, zorder=1)
    ax.add_patch(Circle((0, 0), 1, fill=False, lw=1.3, ec=INK, zorder=3))
    if wtg_ring:
        for k in range(50):
            w = k * 0.01
            a = wtg_angle(w)
            l = 0.035 if k % 5 == 0 else 0.018
            ax.plot([np.cos(a), (1 + l) * np.cos(a)], [np.sin(a), (1 + l) * np.sin(a)],
                    color=INK2, lw=0.7, zorder=2)
            if k % 5 == 0:
                ax.text(1.1 * np.cos(a), 1.1 * np.sin(a), vn(w, 2), fontsize=7.5,
                        color=INK2, ha="center", va="center", zorder=2)
        # direction hint
        a1, a2 = np.radians(160), np.radians(128)
        t = np.linspace(a1, a2, 30)
        ax.plot(1.19 * np.cos(t), 1.19 * np.sin(t), color=INK2, lw=0.9)
        ax.annotate("", xy=(1.19 * np.cos(a2), 1.19 * np.sin(a2)),
                    xytext=(1.19 * np.cos(t[-3]), 1.19 * np.sin(t[-3])),
                    arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, mutation_scale=10))
        ax.text(1.215 * np.cos(np.radians(150)) - 0.02, 1.215 * np.sin(np.radians(150)) + 0.03,
                "WTG\n(về nguồn)", fontsize=7.5, color=INK2, ha="right", va="bottom")
    if title:
        ax.set_title(title, pad=6)


def _arrow(ax, pts, color, lw):
    if len(pts) < 3:
        return
    ax.annotate("", xy=(pts[-1].real, pts[-1].imag), xytext=(pts[-4].real, pts[-4].imag),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=15),
                zorder=6)


def arc_rot(ax, g0, d, color=BLUE, lw=2.2, ls="-", arrow=True, ccw=False, zorder=5):
    """Rotate along |Gamma| circle from location g0 by d wavelengths (clockwise =
    toward generator; ccw=True means toward load)."""
    rho, th0 = abs(g0), np.angle(g0)
    sgn = 1 if ccw else -1
    th = th0 + sgn * np.linspace(0, 4 * np.pi * d, 300)
    pts = rho * np.exp(1j * th)
    ax.plot(pts.real, pts.imag, color=color, lw=lw, ls=ls, zorder=zorder, solid_capstyle="round")
    if arrow:
        _arrow(ax, pts, color, lw)
    return pts[-1]


def arc_re(ax, re, im0, im1, color=AQUA, lw=2.2, ls="-", arrow=True, zorder=5):
    """Move along a constant-real-part circle (r for z-reading, g for y-reading)
    from label re+j*im0 to re+j*im1 (both placed at paper locations)."""
    t = np.linspace(im0, im1, 300)
    v = re + 1j * t
    pts = (v - 1) / (v + 1)
    ax.plot(pts.real, pts.imag, color=color, lw=lw, ls=ls, zorder=zorder, solid_capstyle="round")
    if arrow:
        _arrow(ax, pts, color, lw)
    return pts[-1]


def jump(ax, g0, g1=None, color=AUX, lw=1.2):
    """Straight dashed line through the centre (z <-> y, 180 deg)."""
    if g1 is None:
        g1 = -g0
    ax.plot([g0.real, g1.real], [g0.imag, g1.imag], color=color, lw=lw, ls=(0, (4, 3)), zorder=4)


def circle_swr(ax, rho, color=BLUE, lw=0.9, ls=(0, (2, 2.5)), alpha=0.9):
    ax.add_patch(Circle((0, 0), rho, fill=False, lw=lw, ls=ls, ec=color, alpha=alpha, zorder=2))


def circle_aux(ax, center, radius, label=None, lab_xy=None, color=AUX, lw=1.3, ls=(0, (5, 3))):
    ax.add_patch(Circle(center, radius, fill=False, lw=lw, ls=ls, ec=color, zorder=3))
    if label and lab_xy is not None:
        ax.text(*lab_xy, label, fontsize=8.5, color=INK2, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=7)


def pt(ax, g, text=None, dx=0.04, dy=0.04, ha="left", va="bottom", marker="o", ms=6.5,
       color=INK, bold=False, fs=9.5):
    ax.plot([g.real], [g.imag], marker=marker, ms=ms, color=color, mec="white", mew=1.2, zorder=8)
    if text:
        ax.text(g.real + dx, g.imag + dy, text, fontsize=fs, color=INK, ha=ha, va=va,
                fontweight="bold" if bold else "normal",
                bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.9), zorder=9)


def ray(ax, g, color=INK2, lw=0.8):
    """Thin ray from centre through g to the WTG ring (how to read WTG)."""
    a = np.angle(g)
    ax.plot([0, 1.04 * np.cos(a)], [0, 1.04 * np.sin(a)], color=color, lw=lw, ls=":", zorder=3)


def legend(ax, items, loc="lower left", bbox=(-0.02, -0.06), ncol=1, fs=9):
    handles = []
    for kind, label in items:
        if kind == "rot":
            handles.append(Line2D([0], [0], color=BLUE, lw=2.2, label=label))
        elif kind == "shunt":
            handles.append(Line2D([0], [0], color=ORANGE, lw=2.2, label=label))
        elif kind == "stub":
            handles.append(Line2D([0], [0], color=ORANGE, lw=2.0, ls=(0, (3, 2)), label=label))
        elif kind == "series":
            handles.append(Line2D([0], [0], color=AQUA, lw=2.2, label=label))
        elif kind == "jump":
            handles.append(Line2D([0], [0], color=AUX, lw=1.2, ls=(0, (4, 3)), label=label))
        elif kind == "aux":
            handles.append(Line2D([0], [0], color=AUX, lw=1.3, ls=(0, (5, 3)), label=label))
        elif kind == "swr":
            handles.append(Line2D([0], [0], color=BLUE, lw=0.9, ls=(0, (2, 2.5)), label=label))
    ax.legend(handles=handles, loc=loc, bbox_to_anchor=bbox, fontsize=fs, frameon=False, ncol=ncol,
              handlelength=2.6)


def save(fig, path):
    fig.savefig(path, dpi=120, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", path)


def arc_im(ax, im, re0, re1, color=ORANGE, lw=2.2, ls="-", arrow=True, zorder=5):
    """Move along a constant-imaginary-part arc (x for z, b for y) from re0 to re1."""
    t = np.linspace(re0, re1, 300)
    v = t + 1j * im
    pts = (v - 1) / (v + 1)
    ax.plot(pts.real, pts.imag, color=color, lw=lw, ls=ls, zorder=zorder, solid_capstyle="round")
    if arrow:
        _arrow(ax, pts, color, lw)
    return pts[-1]
