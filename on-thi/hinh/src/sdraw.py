"""Drawing helpers for the stage-03 circuit figures (S matrix).

Colour code (same palette as stage 02):
  BLUE   incident wave a (into a port)
  ORANGE outgoing wave b (out of a port)
  LINEC  transmission-line conductors (thick bars, as in the 01b figures)
  AUX    dashed grey: reference planes and helper lines
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, FancyBboxPatch, Arc

BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
INK = "#191919"
INK2 = "#666666"
AUX = "#7a7a7a"
LINEC = "#4a90d9"
BOXC = "#eef4fb"
LW = 2.0
OUT = r"c:/Users/PC/Desktop/Academic_Documents/HK261/Microwave_Engineering/final/on-thi/hinh/"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "mathtext.fontset": "dejavusans",
    "axes.titlesize": 12.5,
    "axes.titleweight": "bold",
})


def panel(ax, xlim, ylim, title=None, loc="left"):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    if title:
        ax.set_title(title, loc=loc, pad=6)
    return ax


def save(fig, name):
    fig.savefig(OUT + name, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("saved", name)


def T(ax, x, y, s, fs=10.5, ha="center", va="center", color=INK, bold=False, box=False, z=8, **kw):
    bb = dict(boxstyle="round,pad=0.18", fc="white", ec="none", alpha=0.92) if box else None
    ax.text(x, y, s, fontsize=fs, ha=ha, va=va, color=color,
            fontweight="bold" if bold else "normal", bbox=bb, zorder=z, **kw)


def wire(ax, *pts, color=INK, lw=LW, ls="-", z=2):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle="round", zorder=z)


def dot(ax, p, r=0.07, color=INK):
    ax.add_patch(Circle(p, r, color=color, zorder=6))


def terminal(ax, p, r=0.09):
    ax.add_patch(Circle(p, r, fc="white", ec=INK, lw=1.6, zorder=7))


def resistor(ax, c, L=0.95, W=0.32, vertical=False, fc="white", ec=INK, lw=1.8):
    x, y = c
    if vertical:
        ax.add_patch(Rectangle((x - W / 2, y - L / 2), W, L, fc=fc, ec=ec, lw=lw, zorder=5))
    else:
        ax.add_patch(Rectangle((x - L / 2, y - W / 2), L, W, fc=fc, ec=ec, lw=lw, zorder=5))


def cap(ax, c, vertical=True, gap=0.13, plate=0.42, lw=2.2):
    """Capacitor on a wire: vertical=True means the wire runs vertically."""
    x, y = c
    if vertical:
        ax.add_patch(Rectangle((x - plate / 2, y - gap / 2), plate, gap, fc="white", ec="none", zorder=4))
        wire(ax, (x - plate / 2, y + gap / 2), (x + plate / 2, y + gap / 2), lw=lw, z=5)
        wire(ax, (x - plate / 2, y - gap / 2), (x + plate / 2, y - gap / 2), lw=lw, z=5)
    else:
        ax.add_patch(Rectangle((x - gap / 2, y - plate / 2), gap, plate, fc="white", ec="none", zorder=4))
        wire(ax, (x - gap / 2, y - plate / 2), (x - gap / 2, y + plate / 2), lw=lw, z=5)
        wire(ax, (x + gap / 2, y - plate / 2), (x + gap / 2, y + plate / 2), lw=lw, z=5)


def inductor(ax, c, L=0.9, n=4, vertical=False, lw=1.8):
    x, y = c
    r = L / (2 * n)
    if not vertical:
        ax.add_patch(Rectangle((x - L / 2, y - 0.05), L, 0.3, fc="white", ec="none", zorder=4))
        for i in range(n):
            cx = x - L / 2 + r * (2 * i + 1)
            ax.add_patch(Arc((cx, y), 2 * r, 2 * r * 1.4, theta1=0, theta2=180, lw=lw, color=INK, zorder=5))
    else:
        ax.add_patch(Rectangle((x - 0.05, y - L / 2), 0.3, L, fc="white", ec="none", zorder=4))
        for i in range(n):
            cy = y - L / 2 + r * (2 * i + 1)
            ax.add_patch(Arc((x, cy), 2 * r * 1.4, 2 * r, theta1=-90, theta2=90, lw=lw, color=INK, zorder=5))


def source(ax, c, r=0.38):
    x, y = c
    ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=2.0, zorder=5))
    t = np.linspace(-1, 1, 60)
    ax.plot(x + 0.62 * r * t, y + 0.38 * r * np.sin(np.pi * t), color=BLUE, lw=1.8, zorder=6)


def csource(ax, c, r=0.34, down=True):
    """Dependent current source drawn as a circle with an arrow."""
    x, y = c
    ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=1.9, zorder=5))
    s = -1 if down else 1
    ax.annotate("", xy=(x, y + s * 0.62 * r), xytext=(x, y - s * 0.62 * r),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6, mutation_scale=12), zorder=6)


def ground(ax, p, s=0.26):
    x, y = p
    wire(ax, (x, y), (x, y - 0.18), lw=1.8)
    for i, w in enumerate((s, 0.62 * s, 0.26 * s)):
        wire(ax, (x - w, y - 0.18 - 0.1 * i), (x + w, y - 0.18 - 0.1 * i), lw=1.8)


def tline(ax, x0, x1, y, h=0.16, color=LINEC):
    ax.add_patch(Rectangle((min(x0, x1), y - h / 2), abs(x1 - x0), h, fc=color, ec="none", zorder=3))


def vtline(ax, y0, y1, x, h=0.16, color=LINEC):
    ax.add_patch(Rectangle((x - h / 2, min(y0, y1)), h, abs(y1 - y0), fc=color, ec="none", zorder=3))


def box(ax, x0, y0, w, h, text=None, fc=BOXC, fs=12, bold=True):
    ax.add_patch(FancyBboxPatch((x0, y0), w, h, boxstyle="round,pad=0.02,rounding_size=0.15",
                                fc=fc, ec=INK, lw=1.8, zorder=4))
    if text:
        T(ax, x0 + w / 2, y0 + h / 2, text, fs=fs, bold=bold)


def arrow(ax, p0, p1, color=BLUE, lw=2.3, ms=16, ls="-", z=7, style="-|>", rad=0.0):
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                        linestyle=ls, zorder=z, shrinkA=0, shrinkB=0,
                        connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(a)


def plane(ax, x, y0, y1, label=None, ly=None, fs=9.5, ha="center"):
    wire(ax, (x, y0), (x, y1), color=AUX, lw=1.4, ls=(0, (4, 3)), z=3)
    if label:
        T(ax, x, (y1 + 0.28) if ly is None else ly, label, fs=fs, color=INK2, ha=ha, va="bottom")


def port_line(ax, x_term, x_box, ytop, ybot, bar=(0.2, 0.8)):
    """Two-wire port feed from terminals at x_term to the box edge at x_box,
    with line bars on both conductors over the fraction 'bar' of the run."""
    terminal(ax, (x_term, ytop)); terminal(ax, (x_term, ybot))
    wire(ax, (x_term, ytop), (x_box, ytop)); wire(ax, (x_term, ybot), (x_box, ybot))
    xa = x_term + bar[0] * (x_box - x_term); xb = x_term + bar[1] * (x_box - x_term)
    tline(ax, xa, xb, ytop); tline(ax, xa, xb, ybot)


def strip(ax, x0, x1, y, w=0.3, color=LINEC):
    """Horizontal strip conductor (microstrip-style drawing of a line)."""
    ax.add_patch(Rectangle((min(x0, x1), y - w / 2), abs(x1 - x0), w, fc=color, ec=INK, lw=0.8, zorder=3))


def vstrip(ax, y0, y1, x, w=0.3, color=LINEC):
    ax.add_patch(Rectangle((x - w / 2, min(y0, y1)), w, abs(y1 - y0), fc=color, ec=INK, lw=0.8, zorder=3))


def wilkinson(ax, x0, yc, arm=4.0, dy=1.6, feed=1.4, arm_lab=r"$\lambda/4$,  $\sqrt{2}Z_0$",
              r_lab=r"$R=2Z_0$", names=("P1", "P2", "P3"), fs=10.5, r_side="left"):
    """Strip drawing of an equal-split Wilkinson divider.
    P1 terminal at (x0, yc); junction at x0+feed; arms of length 'arm' at yc +- dy;
    resistor between the arm ends; P2/P3 terminals at the right.  Returns key points."""
    xj, xe = x0 + feed, x0 + feed + arm
    xp = xe + feed
    strip(ax, x0, xj, yc, w=0.34)
    vstrip(ax, yc - dy, yc + dy, xj, w=0.22)
    strip(ax, xj, xe, yc + dy, w=0.22); strip(ax, xj, xe, yc - dy, w=0.22)
    strip(ax, xe, xp, yc + dy, w=0.34); strip(ax, xe, xp, yc - dy, w=0.34)
    wire(ax, (xe, yc + dy), (xe, yc - dy), z=4)
    resistor(ax, (xe, yc), vertical=True, L=1.0)
    for p in ((x0, yc), (xp, yc + dy), (xp, yc - dy)):
        terminal(ax, p)
    if names:
        T(ax, x0, yc + 0.38, names[0], fs=fs + 0.5, bold=True, va="bottom")
        T(ax, xp, yc + dy + 0.38, names[1], fs=fs + 0.5, bold=True, va="bottom")
        T(ax, xp, yc - dy - 0.38, names[2], fs=fs + 0.5, bold=True, va="top")
    if arm_lab:
        T(ax, (xj + xe) / 2, yc + dy + 0.3, arm_lab, fs=fs, va="bottom")
        T(ax, (xj + xe) / 2, yc - dy - 0.3, arm_lab, fs=fs, va="top")
    if r_lab:
        if r_side == "left":
            T(ax, xe - 0.32, yc, r_lab, fs=fs, ha="right")
        else:
            T(ax, xe + 0.32, yc, r_lab, fs=fs, ha="left")
    return dict(p1=(x0, yc), p2=(xp, yc + dy), p3=(xp, yc - dy), xj=xj, xe=xe)


def matrix(ax, x, y, rows, prefix=None, suffix=None, fs=12, cw=0.8, rh=0.6, color=INK):
    """Small matrix with square brackets; the left bracket starts at x, centred on y.
    prefix is right-aligned just left of x, suffix left-aligned after the right bracket."""
    n, m = len(rows), len(rows[0])
    if prefix:
        T(ax, x - 0.1, y, prefix, fs=fs, ha="right", color=color)
    W, h = m * cw, n * rh
    yt, yb = y + h / 2, y - h / 2
    wire(ax, (x + 0.15, yt), (x, yt), (x, yb), (x + 0.15, yb), color=color, lw=1.4, z=8)
    xr = x + W + 0.3
    wire(ax, (xr - 0.15, yt), (xr, yt), (xr, yb), (xr - 0.15, yb), color=color, lw=1.4, z=8)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            T(ax, x + 0.15 + (j + 0.5) * cw, yt - (i + 0.5) * rh, v, fs=fs, color=color)
    if suffix:
        T(ax, xr + 0.15, y, suffix, fs=fs, ha="left", color=color)
    return xr
