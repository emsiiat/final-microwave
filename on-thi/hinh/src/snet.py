"""Small linear-circuit solver used to check every answer of stage 03 (S matrix).

The circuit is solved by nodal analysis, so an S matrix is obtained from the
schematic itself (resistors, lines, dependent sources), not from the formula
being checked.

Node 0 is ground. Elements:
  ('Z',  n1, n2, Z)              impedance Z between n1 and n2
  ('TL', n1, n2, Zc, theta)      lossless line Zc, electrical length theta (rad),
                                 from n1 to n2, return conductor = ground
  ('G',  nx, ny, np, nn, gm)     dependent current gm*(V[np]-V[nn]) flowing
                                 from node nx through the source into node ny
A "port" is a node (to ground). solve() terminates each port k with a Thevenin
source Vs[k] in series with Zt[k] (default: 0 V and Z0, i.e. a matched load).
"""
import sys
import numpy as np

try:  # Windows consoles default to cp1252, which cannot print '∠'
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


# ---------------------------------------------------------------- formatting
def pol(z, n=4, deg=2):
    """'mag∠angle°' string of a complex number."""
    z = complex(z)
    return f"{abs(z):.{n}f}∠{np.degrees(np.angle(z)):.{deg}f}°"


def cfmt(z, n=4):
    z = complex(z)
    return f"{z.real:+.{n}f}{z.imag:+.{n}f}j"


def mat(S, n=4):
    S = np.asarray(S)
    rows = []
    for r in S:
        rows.append("  [" + ",  ".join(pol(x, n) if abs(x) > 1e-12 else "0" for x in r) + "]")
    return "\n".join(rows)


def db(x):
    return 20 * np.log10(abs(x))


# ---------------------------------------------------------------- solver
def _expand(elements):
    """Split every line into segments shorter than 0.45*pi so its Y matrix exists
    (a lambda/2 line has no Y matrix)."""
    nmax = 0
    for e in elements:
        if e[0] in ("Z", "TL"):
            nmax = max(nmax, e[1], e[2])
        elif e[0] == "G":
            nmax = max(nmax, *e[1:5])
    out = []
    for e in elements:
        if e[0] == "TL":
            _, n1, n2, Zc, th = e
            k = max(1, int(np.ceil(abs(th) / (0.45 * np.pi))))
            nodes = [n1] + [nmax + i + 1 for i in range(k - 1)] + [n2]
            nmax += k - 1
            for i in range(k):
                out.append(("TL", nodes[i], nodes[i + 1], Zc, th / k))
        else:
            out.append(e)
    return out, nmax


def _ymatrix(elements, n):
    Y = np.zeros((n + 1, n + 1), complex)  # row/col 0 = ground, dropped later
    for e in elements:
        if e[0] == "Z":
            _, a, b, Z = e
            y = 1 / Z
            Y[a, a] += y; Y[b, b] += y; Y[a, b] -= y; Y[b, a] -= y
        elif e[0] == "TL":
            _, a, b, Zc, th = e
            y11 = -1j / Zc / np.tan(th)
            y12 = 1j / Zc / np.sin(th)
            Y[a, a] += y11; Y[b, b] += y11; Y[a, b] += y12; Y[b, a] += y12
        elif e[0] == "G":
            _, x, yy, p, q, gm = e
            Y[x, p] += gm; Y[x, q] -= gm; Y[yy, p] -= gm; Y[yy, q] += gm
    return Y


def _renumber(elements, ports):
    """Map the node labels actually used to 1..n (0 stays ground)."""
    used = set(ports)
    for e in elements:
        if e[0] in ("Z", "TL"):
            used |= {e[1], e[2]}
        elif e[0] == "G":
            used |= set(e[1:5])
    used.discard(0)
    m = {0: 0}
    for i, nd in enumerate(sorted(used), 1):
        m[nd] = i
    new = []
    for e in elements:
        if e[0] in ("Z", "TL"):
            new.append((e[0], m[e[1]], m[e[2]]) + tuple(e[3:]))
        else:
            new.append(("G",) + tuple(m[x] for x in e[1:5]) + (e[5],))
    return new, [m[p] for p in ports], m


def solve(elements, ports, Z0=50.0, Vs=None, Zt=None):
    """Terminate port k (a node) with source Vs[k] in series with Zt[k].
    Returns dict: Vn (dict node -> voltage), V, I (port voltage and current INTO
    the network), a, b (waves normalised to Z0), P (net power into the network
    at each port, peak phasors)."""
    orig = list(ports)
    elements, ports, nmap = _renumber(elements, ports)
    els, n = _expand(elements)
    m = len(ports)
    Vs = np.zeros(m, complex) if Vs is None else np.asarray(Vs, complex)
    Zt = np.full(m, Z0, complex) if Zt is None else np.asarray(Zt, complex)
    Y = _ymatrix(els, n)
    J = np.zeros(n + 1, complex)
    for k, node in enumerate(ports):
        Y[node, node] += 1 / Zt[k]
        J[node] += Vs[k] / Zt[k]
    x = np.zeros(n + 1, complex)
    x[1:] = np.linalg.solve(Y[1:, 1:], J[1:])
    Vn = {nd: x[i] for nd, i in nmap.items()}
    V = np.array([Vn[p] for p in orig])
    I = (Vs - V) / Zt
    a = (V + Z0 * I) / (2 * np.sqrt(Z0))
    b = (V - Z0 * I) / (2 * np.sqrt(Z0))
    P = 0.5 * np.real(V * np.conj(I))
    return dict(Vn=Vn, V=V, I=I, a=a, b=b, P=P)


def smatrix(elements, ports, Z0=50.0):
    """S matrix of the circuit seen at the given port nodes (all ports Z0)."""
    m = len(ports)
    S = np.zeros((m, m), complex)
    for j in range(m):
        Vs = np.zeros(m, complex)
        Vs[j] = 2 * np.sqrt(Z0)          # matched source -> a_j = 1
        r = solve(elements, ports, Z0, Vs)
        S[:, j] = r["b"] / r["a"][j]
    return S


# ---------------------------------------------------------------- S-matrix tools
def is_reciprocal(S, tol=1e-9):
    return np.allclose(S, S.T, atol=tol)


def is_lossless(S, tol=1e-9):
    S = np.asarray(S)
    return np.allclose(S.conj().T @ S, np.eye(len(S)), atol=tol)


def col_power(S):
    """Sum_k |S_kj|^2 for each column j (fraction of power leaving when only j is fed)."""
    return np.sum(np.abs(np.asarray(S)) ** 2, axis=0)


def shift(S, thetas):
    """Move reference planes OUTWARD by electrical lengths thetas (rad)."""
    D = np.diag(np.exp(-1j * np.asarray(thetas, float)))
    return D @ np.asarray(S) @ D


def gamma(Z, Z0=50.0):
    if Z is None or (isinstance(Z, float) and np.isinf(Z)):
        return 1.0 + 0j
    return (Z - Z0) / (Z + Z0)


def gin(S, GL):
    """Input reflection of a 2-port with load reflection GL at port 2."""
    return S[0, 0] + S[0, 1] * S[1, 0] * GL / (1 - S[1, 1] * GL)


def terminate(S, a_src, gammas):
    """Multiport with reflection gammas[k] at every port k (None = port driven
    by a matched source whose incident wave is a_src[k]).
    Solves b = S a with a_k = gammas[k] * b_k (+ a_src[k]). Returns a, b."""
    S = np.asarray(S, complex)
    m = len(S)
    G = np.diag([0 if g is None else g for g in gammas])
    a0 = np.array([a_src[k] if gammas[k] is None else 0 for k in range(m)], complex)
    # a = a0 + G b,  b = S a  ->  b = S a0 + S G b
    b = np.linalg.solve(np.eye(m) - S @ G, S @ a0)
    a = a0 + G @ b
    return a, b
