"""Helpers for Smith-chart computations (normalized quantities).

Conventions
- z, y: normalized impedance / admittance.
- Gamma location on the paper chart: for a point read as z, loc = (z-1)/(z+1);
  for a point read as y (same paper, labels read as y), loc = (y-1)/(y+1).
- WTG (wavelengths toward generator) of a location: (0.25 - angle/720) mod 0.5.
- Moving d wavelengths toward the generator: loc -> loc * exp(-j 4 pi d)
  (clockwise by 720 d degrees). Same rule for z-reading and y-reading.
"""
import numpy as np

def loc(v):
    """Paper location (complex Gamma-plane point) of a label value v (z or y)."""
    if np.isinf(v):
        return 1 + 0j
    return (v - 1) / (v + 1)

def val(g):
    """Label value read at paper location g."""
    return (1 + g) / (1 - g)

def ang(x):
    return float(np.degrees(np.angle(x)))

def wtg(g):
    """WTG reading (in lambda) at paper location g."""
    return (0.25 - ang(g) / 720.0) % 0.5

def rot(g, d):
    """Rotate location g by d wavelengths toward generator (clockwise)."""
    return g * np.exp(-1j * 4 * np.pi * d)

def zin(z, d):
    """Normalized input impedance (or admittance) after d wavelengths of line."""
    t = np.tan(2 * np.pi * d)
    return (z + 1j * t) / (1 + 1j * z * t)

def vswr(g):
    a = abs(g)
    return (1 + a) / (1 - a)

def cw_dist(g_from, g_to):
    """Wavelengths to go clockwise (toward generator) from g_from to g_to."""
    return ((ang(g_from) - ang(g_to)) / 720.0) % 0.5

def open_stub_len(b):
    """Open stub length (lambda) giving normalized susceptance b (y = j tan(bl))."""
    return (np.arctan(b) / (2 * np.pi)) % 0.5

def short_stub_len(b):
    """Short stub length (lambda) giving normalized susceptance b (y = -j cot(bl))."""
    if b == 0:
        return 0.25
    return (np.arctan(-1.0 / b) / (2 * np.pi)) % 0.5

def single_stub(yL):
    """Shunt single-stub solutions. Returns list of dicts (d, y_d, b_stub)."""
    gL = loc(yL)
    rho = abs(gL)
    out = []
    for sgn in (+1, -1):
        phi = sgn * np.arccos(rho)          # g=1 circle meets |G|=rho here
        gt = rho * np.exp(1j * phi)
        d = cw_dist(gL, gt)
        yd = val(gt)
        out.append(dict(d=d, yd=yd, bs=-yd.imag, loc=gt))
    out.sort(key=lambda s: s['d'])
    return out

def fmt(c, n=3):
    """a+jb format with sign."""
    c = complex(c)
    s = '+' if c.imag >= 0 else '-'
    return f"{c.real:.{n}f} {s} j{abs(c.imag):.{n}f}"

def pol(c, n=3):
    c = complex(c)
    return f"{abs(c):.{n}f} /_ {ang(c):.2f} deg"

def row(name, reading, v, g=None):
    """Print a coordinate-table row: label value, |Gamma|, angle of location, WTG."""
    if g is None:
        g = loc(v)
    print(f"  {name:28s} {reading}={fmt(v)}  |G|={abs(g):.3f}  angle={ang(g):8.2f}  WTG={wtg(g):.4f}")
