"""Formulas of stage 04 (microwave amplifier): gains, stability, conjugate match, noise.

Notation follows Pozar ch. 12 and the common slides (Gin, Gout, Delta, B1, C1).
Thay Hieu's slides write Gamma_1, Gamma_2, D, A1, B1 for the same things.
Every reflection coefficient is referenced to Z0 (50 ohm unless stated).

Two-port S data are passed as a tuple (S11, S12, S21, S22) of complex numbers.
"""
import sys
import numpy as np

try:  # Windows consoles default to cp1252, which cannot print '∠'
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


# ---------------------------------------------------------------- basics
def P(mag, ang_deg):
    """Complex number from magnitude and angle in degrees."""
    return mag * np.exp(1j * np.radians(ang_deg))


def pol(z, n=4, deg=2):
    z = complex(z)
    return f"{abs(z):.{n}f}∠{np.degrees(np.angle(z)):.{deg}f}°"


def cf(z, n=4):
    z = complex(z)
    return f"{z.real:.{n}f} {'+' if z.imag >= 0 else '-'} j{abs(z.imag):.{n}f}"


def dB(g):
    """Power ratio -> dB."""
    return 10 * np.log10(g)


def dBm(p_watt):
    return 10 * np.log10(p_watt / 1e-3)


def gamma(Z, Z0=50.0):
    return (Z - Z0) / (Z + Z0)


def zof(G, Z0=50.0):
    """Impedance (ohm) of reflection coefficient G."""
    return Z0 * (1 + G) / (1 - G)


def row(S, f=None):
    s11, s12, s21, s22 = S
    head = f"f={f} " if f is not None else ""
    return (head + f"S11={pol(s11,3,1)} S12={pol(s12,3,1)} S21={pol(s21,3,1)} S22={pol(s22,3,1)}")


# ---------------------------------------------------------------- terminated two-port (L.O. 7.1)
def delta(S):
    s11, s12, s21, s22 = S
    return s11 * s22 - s12 * s21


def gin(S, GL):
    s11, s12, s21, s22 = S
    return s11 + s12 * s21 * GL / (1 - s22 * GL)


def gout(S, GS):
    s11, s12, s21, s22 = S
    return s22 + s12 * s21 * GS / (1 - s11 * GS)


# ---------------------------------------------------------------- gains (L.O. 7.2)
def GT(S, GS, GL):
    s11, s12, s21, s22 = S
    Gi = gin(S, GL)
    return (abs(s21) ** 2 * (1 - abs(GS) ** 2) * (1 - abs(GL) ** 2)
            / (abs(1 - GS * Gi) ** 2 * abs(1 - s22 * GL) ** 2))


def GA(S, GS):
    s11, s12, s21, s22 = S
    Go = gout(S, GS)
    return abs(s21) ** 2 * (1 - abs(GS) ** 2) / (abs(1 - s11 * GS) ** 2 * (1 - abs(Go) ** 2))


def GP(S, GL):
    s11, s12, s21, s22 = S
    Gi = gin(S, GL)
    return abs(s21) ** 2 * (1 - abs(GL) ** 2) / ((1 - abs(Gi) ** 2) * abs(1 - s22 * GL) ** 2)


def GTU(S, GS, GL):
    s11, s12, s21, s22 = S
    return (abs(s21) ** 2 * (1 - abs(GS) ** 2) * (1 - abs(GL) ** 2)
            / (abs(1 - s11 * GS) ** 2 * abs(1 - s22 * GL) ** 2))


def gain_parts(S, GS, GL):
    """G_S, G_0, G_L of GT = G_S * G_0 * G_L (G_S uses Gin, so it is exact, not unilateral)."""
    s11, s12, s21, s22 = S
    Gi = gin(S, GL)
    Gs = (1 - abs(GS) ** 2) / abs(1 - GS * Gi) ** 2
    G0 = abs(s21) ** 2
    Gl = (1 - abs(GL) ** 2) / abs(1 - s22 * GL) ** 2
    return Gs, G0, Gl


def unilateral_U(S):
    s11, s12, s21, s22 = S
    return abs(s12 * s21 * s11 * s22) / ((1 - abs(s11) ** 2) * (1 - abs(s22) ** 2))


def pavs(Vs, ZS):
    """Power available from a source of peak open-circuit voltage Vs and impedance ZS."""
    return abs(Vs) ** 2 / (8 * np.real(ZS))


# ---------------------------------------------------------------- stability (L.O. 7.1)
def kfac(S):
    s11, s12, s21, s22 = S
    D = delta(S)
    return (1 - abs(s11) ** 2 - abs(s22) ** 2 + abs(D) ** 2) / (2 * abs(s12 * s21))


def mu(S):
    """mu-test (load side). mu > 1 <=> unconditionally stable."""
    s11, s12, s21, s22 = S
    D = delta(S)
    return (1 - abs(s11) ** 2) / (abs(s22 - D * np.conj(s11)) + abs(s12 * s21))


def mu2(S):
    s11, s12, s21, s22 = S
    D = delta(S)
    return (1 - abs(s22) ** 2) / (abs(s11 - D * np.conj(s22)) + abs(s12 * s21))


def stab_circles(S):
    """Load (output) stability circle: |Gin| = 1 in the GL plane; source circle: |Gout| = 1 in GS plane."""
    s11, s12, s21, s22 = S
    D = delta(S)
    CL = np.conj(s22 - D * np.conj(s11)) / (abs(s22) ** 2 - abs(D) ** 2)
    RL = abs(s12 * s21 / (abs(s22) ** 2 - abs(D) ** 2))
    CS = np.conj(s11 - D * np.conj(s22)) / (abs(s11) ** 2 - abs(D) ** 2)
    RS = abs(s12 * s21 / (abs(s11) ** 2 - abs(D) ** 2))
    return CL, RL, CS, RS


# ---------------------------------------------------------------- maximum gain (L.O. 7.3)
def scm(S):
    """Simultaneous conjugate match. Returns (GMS, GML, details).
    Pozar (12.40)-(12.41): B1, C1, B2, C2. Thay Hieu calls them A1, B1, A2, B2."""
    s11, s12, s21, s22 = S
    D = delta(S)
    B1 = 1 + abs(s11) ** 2 - abs(s22) ** 2 - abs(D) ** 2
    B2 = 1 + abs(s22) ** 2 - abs(s11) ** 2 - abs(D) ** 2
    C1 = s11 - D * np.conj(s22)
    C2 = s22 - D * np.conj(s11)
    sg1 = -1 if B1 > 0 else 1
    sg2 = -1 if B2 > 0 else 1
    GMS = (B1 + sg1 * np.sqrt(B1 ** 2 - 4 * abs(C1) ** 2 + 0j)) / (2 * C1)
    GML = (B2 + sg2 * np.sqrt(B2 ** 2 - 4 * abs(C2) ** 2 + 0j)) / (2 * C2)
    return GMS, GML, dict(D=D, B1=B1, B2=B2, C1=C1, C2=C2, disc1=B1 ** 2 - 4 * abs(C1) ** 2,
                          disc2=B2 ** 2 - 4 * abs(C2) ** 2)


def gtmax(S):
    s11, s12, s21, s22 = S
    K = kfac(S)
    return abs(s21) / abs(s12) * (K - np.sqrt(K ** 2 - 1))


def gmsg(S):
    s11, s12, s21, s22 = S
    return abs(s21) / abs(s12)


def gtumax(S):
    s11, s12, s21, s22 = S
    return abs(s21) ** 2 / ((1 - abs(s11) ** 2) * (1 - abs(s22) ** 2))


# ---------------------------------------------------------------- noise
def noise_F(Fmin_dB, rn, Gopt, GS):
    """Linear noise factor F for source reflection GS. rn = Rn/Z0."""
    Fmin = 10 ** (Fmin_dB / 10)
    return Fmin + 4 * rn * abs(GS - Gopt) ** 2 / ((1 - abs(GS) ** 2) * abs(1 + Gopt) ** 2)


def noise_circle(Fmin_dB, rn, Gopt, F_dB):
    Fmin = 10 ** (Fmin_dB / 10)
    F = 10 ** (F_dB / 10)
    N = (F - Fmin) / (4 * rn) * abs(1 + Gopt) ** 2
    CF = Gopt / (N + 1)
    RF = np.sqrt(N * (N + 1 - abs(Gopt) ** 2)) / (N + 1)
    return N, CF, RF


def friis(F_list, G_list):
    """Cascade noise factor (linear F, linear available gains)."""
    F = F_list[0]
    g = 1.0
    for k in range(1, len(F_list)):
        g *= G_list[k - 1]
        F += (F_list[k] - 1) / g
    return F


# ---------------------------------------------------------------- report helpers
def stab_report(S, name=""):
    K = kfac(S); D = delta(S)
    verdict = "on dinh vo dieu kien" if (K > 1 and abs(D) < 1) else "co the mat on dinh"
    print(f"  {name} |Delta|={abs(D):.4f} ({pol(D)}) K={K:.4f} mu={mu(S):.4f} mu'={mu2(S):.4f} -> {verdict}")
    return K, D


# ---------------------------------------------------------------- matching networks (L.O. 7.3, uses stage-02 tools)
def zn(G):
    """Normalized impedance of reflection G."""
    return (1 + G) / (1 - G)


def yn(G):
    """Normalized admittance of reflection G."""
    return (1 - G) / (1 + G)


def lnet(zv):
    """L-network (02b) matching normalized 'virtual load' zv to the centre.
    Returns a list of dicts: kind 'Gamma' = series element next to the load, shunt element at the 50-ohm end
    (needs r <= 1); kind 'Rev' = shunt next to the load, series at the 50-ohm end (needs g <= 1).
    x1: normalized series reactance, b2: normalized shunt susceptance."""
    r, x = zv.real, zv.imag
    y = 1 / zv
    g, b = y.real, y.imag
    out = []
    if r <= 1:
        for sg in (+1, -1):
            X = sg * np.sqrt(r * (1 - r))
            out.append(dict(kind="Gamma", X=X, x1=X - x, b2=X / r, mid=r + 1j * X))
    if g <= 1:
        for sg in (+1, -1):
            B = sg * np.sqrt(g * (1 - g))
            out.append(dict(kind="Rev", B=B, b2=B - b, x1=B / g, mid=g + 1j * B))
    return out


def lc(x=None, b=None, f=1e9, Z0=50.0):
    """Element value of a normalized series reactance x or shunt susceptance b at frequency f."""
    w = 2 * np.pi * f
    if x is not None:
        X = x * Z0
        return ("L", X / w) if X > 0 else ("C", 1 / (w * -X))
    B = b / Z0
    return ("C", B / w) if B > 0 else ("L", 1 / (w * -B))


def lc_str(kv):
    k, v = kv
    return f"L = {v*1e9:.3f} nH" if k == "L" else f"C = {v*1e12:.3f} pF"


def gamma_seen_lnet(sol):
    """Reflection seen from the transistor through an L-network whose other end is Z0 (forward check)."""
    if sol["kind"] == "Gamma":           # Z0 // shunt b2, then series x1 toward the transistor
        z = 1 / (1 + 1j * sol["b2"]) + 1j * sol["x1"]
    else:                                 # Z0 + series x1, then shunt b2 toward the transistor
        z = 1 / (1 / (1 + 1j * sol["x1"]) + 1j * sol["b2"])
    return (z - 1) / (z + 1)


def gamma_seen_stub(b_stub, d, y_term=1.0):
    """Reflection seen from the transistor: termination y_term with a shunt stub b_stub at it,
    then a line of d wavelengths toward the transistor (stub at the far end)."""
    from smith import zin
    y = zin(y_term + 1j * b_stub, d)      # admittance transforms like impedance along a line
    return (1 - y) / (1 + y)


def stub_then_line(y_term, Gt):
    """General design, stub at the termination then a line toward the transistor.
    y_term: normalized admittance of the termination (source or load). Gt: reflection the transistor must see.
    Returns solutions (dict y1, b_stub, d)."""
    from smith import cw_dist, zin
    yt = (1 - Gt) / (1 + Gt)
    g = y_term.real
    rho = abs(Gt)
    num = rho ** 2 * (1 + g) ** 2 - (1 - g) ** 2
    out = []
    if num < 0:
        return out
    bb = np.sqrt(num / (1 - rho ** 2))
    for b in (bb, -bb):
        y1 = g + 1j * b
        d = cw_dist((y1 - 1) / (y1 + 1), (yt - 1) / (yt + 1))
        out.append(dict(y1=y1, b_stub=b - y_term.imag, d=d, check=zin(y1, d), yt=yt))
    return out


def line_then_stub(y_term, Gt):
    """General design, a line at the termination then a shunt stub at the transistor."""
    from smith import cw_dist, zin, val
    yt = (1 - Gt) / (1 + Gt)
    gt = yt.real
    G0 = (y_term - 1) / (y_term + 1)
    rho = abs(G0)
    ths = np.linspace(-np.pi, np.pi, 400001)
    ys = val(rho * np.exp(1j * ths))
    f = ys.real - gt
    idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
    out = []
    for i in idx:
        th = ths[i] - f[i] * (ths[i + 1] - ths[i]) / (f[i + 1] - f[i])
        y1 = val(rho * np.exp(1j * th))
        d = cw_dist(G0, (y1 - 1) / (y1 + 1))
        out.append(dict(y1=y1, d=d, b_stub=yt.imag - y1.imag, check=zin(y_term, d), yt=yt))
    out.sort(key=lambda s: s["d"])
    return out
