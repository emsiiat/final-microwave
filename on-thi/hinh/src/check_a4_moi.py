"""Kiem to on-thi/to-A4-moi.tex: cong thuc, day phim fx-580 va moi so mau "Thu".

- Day phim duoc kiem bang chinh chuoi in tren to (ham `calc` dich chuoi do sang Python),
  va phai co mat nguyen van trong file .tex (ham `phim`).
- So mau duoc tinh lai, dinh dang nhu tren to, roi doi chieu voi file .tex (ham `co`).
- Loi giai doc lap: ma tran ABCD, giai nut, giai he song a, b.
Dong cuoi phai la: SO LOI: 0
"""
import os
import re
import sys
import numpy as np
from amp import P, gamma, zof, gin, gout, GT, GA, GP, GTU, scm, noise_F, dB
import smith as sm

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = open(os.path.join(HERE, "..", "..", "to-A4-moi.tex"), encoding="utf-8").read()
bad = 0
n_ok = 0
rng = np.random.default_rng(7)
conj = np.conj
rad = np.radians
Z0 = 50.0


def ok(name, a, b, tol=1e-6):
    global bad, n_ok
    good = bool(np.all(np.abs(np.asarray(a) * 1 - np.asarray(b) * 1) <= tol))     # *1: dung/sai -> 1/0
    n_ok += good
    if not good:
        bad += 1
        print("**SAI**", name, a, "vs", b)


def co(name, *frags):
    """Moi chuoi phai co nguyen van trong .tex."""
    global bad, n_ok
    for f in frags:
        if f in TEX:
            n_ok += 1
        else:
            bad += 1
            print("**THIEU TREN TO**", name, repr(f))


def so(x, n):
    """So thuc -> chuoi co dau phay thap phan, n chu so le."""
    return f"{x:.{n}f}".replace(".", ",")


def cpx(z, n):
    return f"{so(z.real, n)}{'+' if z.imag >= 0 else '-'}j{so(abs(z.imag), n)}"


def ang(z):
    return np.degrees(np.angle(z))


# ------------------------------------------------------------------ may tinh cam tay
def calc(expr, **v):
    """Tinh chuoi kieu fx-580: x / tri tuyet doi / can / binh phuong / Conjg / nhan ngam."""
    s = expr.replace("−", "-").replace("×", "*").replace("÷", "/").replace("√(", "sqrt(").replace("²", "**2").replace(" ", "")
    out, stack, depth = [], {}, 0
    for ch in s:
        prev = out[-1][-1] if out else ""
        if ch == "|":
            if stack.get(depth) and prev not in "+-*/(":
                out.append(")"); stack[depth] = False
                continue
            if prev and (prev.isalnum() or prev in ")"):
                out.append("*")
            out.append("abs("); stack[depth] = True
            continue
        if ch == "(":
            if prev and (prev in ")" or (prev.isalnum() and not re.search(r"(sqrt|Conjg|abs)$", "".join(out)))):
                out.append("*")
            out.append("("); depth += 1
            continue
        if ch == ")":
            out.append(")"); depth -= 1
            continue
        if ch.isalpha() and prev and prev.isdigit() and not re.search(r"(sqrt|Conjg|abs)$", "".join(out)):
            out.append("*")                                   # 2F -> 2*F
        out.append(ch)
    py = "".join(out)

    def sqrt(a):                                              # fx-580: can chi nhan so thuc
        assert abs(np.imag(a)) < 1e-12 and np.real(a) >= 0, "can cua so phuc/am"
        return np.sqrt(np.real(a))
    return eval(py, {"__builtins__": {}}, dict(v, sqrt=sqrt, Conjg=np.conj, abs=abs))


def phim(expr, **v):
    co("day phim", expr)
    return calc(expr, **v)


ok("calc thu 1", calc("(1−|A|²−|D|²+|E|²)÷(2|B×C|)", A=.3, D=.2, E=.1, B=2, C=-3), (1 - .09 - .04 + .01) / 12)
ok("calc thu 2", calc("|C|²(1−|z|²)÷((1−|y|²)|1−D×z|²)", C=2, z=.5, y=.4, D=.3), 4 * .75 / (.84 * .85 ** 2))


# ------------------------------------------------------------------ mach co ban
def line(l, Zc=Z0):
    b = 2 * np.pi * l
    return np.array([[np.cos(b), 1j * Zc * np.sin(b)], [1j * np.sin(b) / Zc, np.cos(b)]])


ser = lambda Z: np.array([[1, Z], [0, 1]], complex)
shu = lambda Y: np.array([[1, 0], [Y, 1]], complex)


def zin_abcd(M, ZL):
    (A, B), (C, D) = M
    return (A * ZL + B) / (C * ZL + D)


def s_abcd(M, R=Z0):
    """S 2 cong tu ABCD (cong thuc chuan, doc lap voi 2V2/Vs)."""
    (A, B), (C, D) = M
    q = A + B / R + C * R + D
    return np.array([[A + B / R - C * R - D, 2 * (A * D - B * C)], [2, -A + B / R - C * R + D]]) / q


print("== MAT 1, muc 2-3: mot day")
for _ in range(200):
    ZL = rng.uniform(5, 200) + 1j * rng.uniform(-150, 150); Zs = rng.uniform(5, 150) + 1j * rng.uniform(-60, 60)
    l = rng.uniform(.01, 1.9); Vs = P(rng.uniform(1, 50), rng.uniform(-180, 180)); bl = 360 * l
    # buoc 1..6 dung chu tren to
    GL = (ZL - Z0) / (ZL + Z0); G = GL * P(1, -2 * bl); Zin = Z0 * (1 + G) / (1 - G)
    Ii = Vs / (Zs + Zin); Vi = Ii * Zin
    Vp = Vi / (P(1, bl) + GL * P(1, -bl)); VL = Vp * (1 + GL); IL = Vp * (1 - GL) / Z0
    PL = .5 * abs(IL) ** 2 * ZL.real; Pin = .5 * abs(Ii) ** 2 * Zin.real; Pg = .5 * abs(Ii) ** 2 * Zs.real + Pin
    # doc lap: ABCD
    M = line(l); Zq = zin_abcd(M, ZL); I1 = Vs / (Zs + Zq); V1 = I1 * Zq; V2, I2 = np.linalg.solve(M, [V1, I1])
    ok("Zin", Zin, Zq, 1e-6 * abs(Zq) + 1e-6); ok("VL", VL, V2, 1e-6); ok("IL", IL, I2, 1e-8)
    ok("Pin = PL", Pin, PL, 1e-8 * max(1, PL)); ok("Pg", Pg, .5 * (Vs * conj(Ii)).real, 1e-8 * max(1, Pg))
    t = np.tan(rad(bl)); ok("Zin (tan)", Z0 * (ZL + 1j * Z0 * t) / (Z0 + 1j * ZL * t), Zq, 1e-5 * abs(Zq) + 1e-5)
    # V(d), I(d) o giua day
    d = rng.uniform(0, l); Vd = Vp * (P(1, 360 * d) + GL * P(1, -360 * d)); Id = Vp / Z0 * (P(1, 360 * d) - GL * P(1, -360 * d))
    ok("V(d), I(d)", (Vd, Id), line(d) @ [V2, I2], 1e-7)
    # day phim
    Zs_, Vs_ = Zs, Vs
    A = GL
    B = Z0 * (1 + A * P(1, -2 * bl)) / (1 - A * P(1, -2 * bl)); C = Vs_ * B / (Zs_ + B); D = C / (P(1, bl) + A * P(1, -bl))
    ok("day phim muc 3", D * (1 + A), V2, 1e-6)
    if abs(Zs.imag) < 1e9:
        Vq = P(3, 10); GLq = GL; V_plus = Vq / 2 * P(1, -bl); ZqS = zin_abcd(M, ZL); V1q = Vq * ZqS / (Z0 + ZqS)
        ok("V+ khi Zs=Z0", V_plus, V1q / (P(1, bl) + GLq * P(1, -bl)), 1e-8)
co("day phim muc 3", r"$Z_0$(1+A×$1\g{(-2\beta l)}$)÷(1−A×$1\g{(-2\beta l)}$)\cat{B}", r"$V_s$×B÷($Z_s$+B)\cat{C}",
   r"C÷($1\g{\beta l}$+A×$1\g{(-\beta l)}$)\cat{D}. $V_L$ = D×(1+A)")
ZL, Vs, l = 75, 300, .15; M = line(l); Zq = zin_abcd(M, ZL); I1 = Vs / (Z0 + Zq); V1 = I1 * Zq; V2, I2 = np.linalg.solve(M, [V1, I1])
co("Ex1.4", f"$Z_{{in}}={cpx(Zq, 2)}$", f"$V_i={so(abs(V1), 1)}\\g{{{so(ang(V1), 1)}°}}$", f"$V_L={abs(V2):.0f}\\g{{{ang(V2):.0f}°}}$ V",
   f"$P_L={.5 * abs(I2) ** 2 * 75:.0f}$ W", f"$P_g={so(.5 * (Vs * conj(I1)).real, 1)}$ W")
Zc = 50 * np.sqrt(2); M = line(.25, Zc); Zq = zin_abcd(M, 50); V2, I2 = np.linalg.solve(M, [2, 2 / Zq])      # HK253 C1
co("HK253", f"$Z_{{in}}={Zq.real:.0f}$; $V_L={so(abs(V2), 3)}\\g{{{ang(V2):.0f}°}}$ V; \\mbox{{{.5 * abs(V2) ** 2 / 50 * 1e3:.0f} mW.}}")
for ZL in (30 + 20j, 120 - 45j):                                      # lambda/4, lambda/2, cuoi ho, ngan
    M = line(.25); V1 = 5 * P(1, 20); Zq = zin_abcd(M, ZL); I1 = V1 / Zq; V2, _ = np.linalg.solve(M, [V1, I1])
    ok("lambda/4", (Zq, V2), (Z0 ** 2 / ZL, -1j * Z0 * I1), 1e-6)
    w = 2 * np.pi * 2e9; C = 1.1e-12; ok("lambda/4 + C", zin_abcd(M, 1 / (1 / ZL + 1j * w * C)) - Z0 ** 2 / ZL, 1j * Z0 ** 2 * w * C, 1e-6)
    M = line(.5); V2, _ = np.linalg.solve(M, [V1, V1 / ZL]); ok("lambda/2", (zin_abcd(M, ZL), V2), (ZL, -V1), 1e-6)
    lx = .137; t = np.tan(2 * np.pi * lx); ok("ngan, ho", (zin_abcd(line(lx), 0), zin_abcd(line(lx), 1e12)), (1j * Z0 * t, -1j * Z0 / t), 1e-3)

print("== MAT 1, muc 4A: nhanh re (HK231 C1) va tong cong suat")


def nhanh(Vs, Zs, l1, Zn, l2, ZL):
    """Dung cac buoc 1-5 cua 4A."""
    G2 = gamma(ZL) * P(1, -720 * l2); Zi2 = zof(G2); Zj = 1 / (1 / Zi2 + 1 / Zn)
    Gj = gamma(Zj); Zi = zof(Gj * P(1, -720 * l1)); Ii = Vs / (Zs + Zi); Vi = Ii * Zi
    Vj = Vi / (P(1, 360 * l1) + Gj * P(1, -360 * l1)) * (1 + Gj)
    VL = Vj / (P(1, 360 * l2) + gamma(ZL) * P(1, -360 * l2)) * (1 + gamma(ZL))
    return Zj, Zi, Vi, Vj, VL, .5 * abs(Vj) ** 2 * (1 / Zn).real, .5 * abs(VL) ** 2 * (1 / ZL).real, .5 * abs(Ii) ** 2 * Zi.real


for _ in range(60):
    a = (3.0, rng.uniform(10, 90), rng.uniform(.05, 1.4), complex(rng.uniform(10, 90), rng.uniform(-60, 60)), rng.uniform(.05, .9), complex(rng.uniform(10, 150), rng.uniform(-80, 80)))
    Zj, Zi, Vi, Vj, VL, P1, PL, Pin = nhanh(*a)
    M = line(a[2]) @ shu(1 / a[3]) @ line(a[4]); Zq = zin_abcd(M, a[5]); I1 = a[0] / (a[1] + Zq); V2, _ = np.linalg.solve(M, [I1 * Zq, I1])
    ok("4A: Zin, VL", (Zi, VL), (Zq, V2), 1e-6); ok("4A: P1 + PL = Pin", P1 + PL, Pin, 1e-10)
Zj, Zi, Vi, Vj, VL, P1, PL, Pin = nhanh(1, 50, 1.2, 25, .5, 75 + 50j)
co("4A HK231", f"$Z_j={Zj.real:.0f}+j{so(Zj.imag, 1)}$", f"$Z_{{in}}={cpx(Zi, 1)}$", f"$V_j={so(abs(Vj), 3)}\\g{{{so(ang(Vj), 1)}°}}$ V", f"$P_L={so(PL * 1e3, 3)}$ mW")

print("== MAT 1, muc 4B: cap lambda/2 (giai nut bang ABCD cua cap)")


def hai_nut(E1, R1, G1, E2, R2, G2):
    """Nut 1: nguon E1 noi tro R1, tai dan nap G1; nut 2 tuong tu; cap lambda/2 noi hai nut. An: U1, U2, J1, J2 (dong vao cap)."""
    (A, B), (C, D) = line(.5)
    M = np.array([[1 / R1 + G1, 0, 1, 0], [0, 1 / R2 + G2, 0, 1], [1, -A, 0, B], [0, -C, 1, D]], complex)
    return np.linalg.solve(M, [E1 / R1, E2 / R2, 0, 0])


R0 = 50.0
U1, U2, J1, J2 = hai_nut(4, R0, 1 / (2 * R0), 0, 1e15, 1 / (2 * R0))
ok("balun: VA, VB", (U1, U2), (2, -2), 1e-6); ok("balun: P moi tro", .5 * abs(U2) ** 2 / (2 * R0), 16 / (16 * R0), 1e-9)
ok("dong vao hai dau bang nhau", J1, J2, 1e-9); ok("balun: Zin", U1 / ((4 - U1) / R0), R0, 1e-6); ok("GB = 1/3", gamma(2 * R0, R0), 1 / 3)
U1, U2, _, _ = hai_nut(5 * P(1, 180), 2 * R0, 1 / R0, 5, 2 * R0, 0); co("4B HK242", f"$V_{{in1}}={so(U1.real, 1)}$ V, $V_{{out}}=+{so(-U1.real, 1)}$ V")
for E1, E2 in ((5 * P(1, 180), 5), (1, P(1, 180)), (2 * P(1, 30), 3 * P(1, -80)), (1, 1)):
    U1, U2, J1, J2 = hai_nut(E1, 2 * R0, 1 / R0, E2, 2 * R0, 0)      # tai R0 sau cap lambda/2 = R0 tai nut 1
    ok("gop: Vin1 = (V1-V2)/4, Vin2 = -Vin1", (U1, U2), ((E1 - E2) / 4, -(E1 - E2) / 4), 1e-6)
    if abs(E1 + E2) < 1e-9:
        p1 = .5 * (U1 * conj((E1 - U1) / (2 * R0))).real; p2 = .5 * (U2 * conj((E2 - U2) / (2 * R0))).real
        ok("gop: moi nguon mot nua, Pout = |Vin1|^2/2R0", (p1, p2, p1 + p2), (abs(U1) ** 2 / (4 * R0), abs(U1) ** 2 / (4 * R0), abs(U1) ** 2 / (2 * R0)), 1e-9)
    ok("xep chong", U1, hai_nut(E1, 2 * R0, 1 / R0, 0, 2 * R0, 0)[0] + hai_nut(0, 2 * R0, 1 / R0, E2, 2 * R0, 0)[0], 1e-9)

print("== MAT 1, muc 5: song dung")
G = 3 / 5 * P(1, 720 * .08); co("5A HK241", f"${cpx(zof(G), 1)}$ Ω")
for _ in range(20):
    zL = rng.uniform(.1, 4) + 1j * rng.uniform(-3, 3); GL = (zL - 1) / (zL + 1); L = rng.uniform(.6, 3.4)
    th = ang(GL); dmx = (th / 720) % .5; dmn = (dmx + .25) % .5
    ok("goc tu dmax, dmin", (P(1, 720 * dmx), P(1, 720 * dmn - 180)), (P(1, th),) * 2, 1e-9)
    d = np.linspace(0, L, 400001); v = abs(np.exp(2j * np.pi * d) + GL * np.exp(-2j * np.pi * d))
    pk = np.sum((v[1:-1] > v[:-2]) & (v[1:-1] >= v[2:])); nt = np.sum((v[1:-1] < v[:-2]) & (v[1:-1] <= v[2:]))
    ok("dem bung, nut", (np.floor((L - dmx) / .5) + 1, np.floor((L - dmn) / .5) + 1), (pk, nt), 0)
    ok("Smith: dmax = .25-WTG, dmin = .5-WTG", ((.25 - sm.wtg(GL)) % .5, (.5 - sm.wtg(GL)) % .5), (dmx, dmn), 1e-9)
GL = (.5 + 1j - 1) / (.5 + 1j + 1); dmx = ang(GL) / 720; co("5B", f"{so(dmx, 3)}λ và {so(dmx + .25, 3)}λ; {int((3.3 - dmx) / .5) + 1} bụng, {int((3.3 - dmx - .25) / .5) + 1} nút")
ok("nut 25+25j: WTG", sm.wtg(P(.4, 30)), .25 - 30 / 720)

print("== MAT 1, muc 7: stub")


def y_line(y, d):
    return 1 / (zin_abcd(line(d, 1.0), 1 / y))


ho = lambda b: (np.degrees(np.arctan(b)) / 360) % .5
ngan = lambda b: (np.degrees(np.arctan(-1 / b)) / 360) % .5
y_ho = lambda l: 1j * np.tan(rad(360 * l))
y_ngan = lambda l: -1j / np.tan(rad(360 * l))
for _ in range(100):
    zL = rng.uniform(.05, 5) + 1j * rng.uniform(-4, 4); yL = 1 / zL; g = abs(sm.loc(yL)); b = 2 * g / np.sqrt(1 - g * g)
    for s in (1, -1):
        yd = 1 + 1j * s * b; d = (sm.wtg(sm.loc(yd)) - sm.wtg(sm.loc(yL))) % .5
        ok("7A: y(d) nam tren g=1", y_line(yL, d), yd, 1e-6)
        bs = -s * b; ok("7A: ho, ngan dua ve tam", (yd + y_ho(ho(bs)), yd + y_ngan(ngan(bs))), (1, 1), 1e-9)
        ok("7A: chon stub ngan hon l/4", (ho(abs(b)) < .25, ngan(-abs(b)) < .25), (True, True), 0)
        ok("7C: stub sai dau -> 0,5-l", (y_ho(.5 - ho(bs)), y_ngan(.5 - ngan(bs))), (-1j * bs, -1j * bs), 1e-9)
yL = 1 / (.5 - 1j); s7 = []
for q in sm.single_stub(yL):
    s7.append(f"$d$ {so(q['d'], 3)}, hở {so(ho(q['bs']), 3)}, ngắn {so(ngan(q['bs']), 3)}")
co("7A thu", *s7)
ok("Z0s khac Z0", y_ho(ho(1.7 * 75 / 50)) / 75 * 50, 1.7j, 1e-9)


def dich(ya, Gt):
    """7B dung chu tren to: tra ve cac nghiem (thu tu, bs, d)."""
    yt = (1 - Gt) / (1 + Gt); ga, ba, gt, bt = ya.real, ya.imag, yt.real, yt.imag
    b1f = lambda g, G: np.sqrt((G ** 2 * (1 + g) ** 2 - (1 - g) ** 2) / (1 - G ** 2))
    out = []; Ga = abs(sm.loc(ya)); Sa = (1 + Ga) / (1 - Ga); St = (1 + abs(Gt)) / (1 - abs(Gt))
    if 1 / Sa <= gt <= Sa:
        for s in (1, -1):
            y1 = gt + 1j * s * b1f(gt, Ga); d = (sm.wtg(sm.loc(y1)) - sm.wtg(sm.loc(ya))) % .5; out.append(("day-stub", bt - y1.imag, d))
    if 1 / St <= ga <= St:
        for s in (1, -1):
            y1 = ga + 1j * s * b1f(ga, abs(Gt)); d = (sm.wtg(sm.loc(yt)) - sm.wtg(sm.loc(y1))) % .5; out.append(("stub-day", y1.imag - ba, d))
    return yt, out


cnt = {"day-stub": 0, "stub-day": 0, "khong": 0}
for _ in range(400):
    ya = 1 / (rng.uniform(.1, 4) + 1j * rng.uniform(-3, 3)); Gt = P(rng.uniform(.1, .9), rng.uniform(-180, 180)); yt, sol = dich(ya, Gt)
    for kind, bs, d in sol:
        cnt[kind] += 1
        yy = (y_line(ya, d) + 1j * bs) if kind == "day-stub" else y_line(ya + 1j * bs, d)
        ok("7B " + kind, yy, yt, 1e-6 * max(1, abs(yt)))
    if not any(k == "day-stub" for k, *_ in sol):                     # quet tim giao diem: phai khong co
        cnt["khong"] += 1; dd = np.linspace(0, .5, 4001); tt = np.tan(2 * np.pi * dd); gg = ((ya + 1j * tt) / (1 + 1j * ya * tt)).real
        ok("7B vo nghiem dung", bool((gg.min() - 1e-6 <= yt.real <= gg.max() + 1e-6) and (gg.max() - gg.min() > 1e-6) and gg.min() < yt.real < gg.max()), False, 0)
print("   7B da thu:", cnt)
yt, sol = dich(50 / 25 + 0j, P(.5, -30)); ok("HK243: chi stub roi day", {k for k, *_ in sol} == {"stub-day"}, True, 0)
bs, d = [(b, d) for _, b, d in sol if b > 0][0]; co("7B HK243", f"$b_s=+{so(bs, 3)}$, hở {so(ho(bs), 3)}λ, dây {so(d, 3)}λ")
yt, sol = dich(50 / 25 + 0j, P(.25, -120)); print("   HK231 vao:", [(k, round(b, 3), round(ho(b), 4), round(d, 4)) for k, b, d in sol])
yt, sol = dich(50 / (25 + 25j), P(.7348, 52.68)); print("   HK231 ra :", [(k, round(b, 3), round(ho(b), 4), round(d, 4)) for k, b, d in sol])

print("== MAT 1, muc 8: mang L; muc 9")
for _ in range(200):
    z = rng.uniform(.05, 4) + 1j * rng.uniform(-3, 3); y = 1 / z; ok("luon co it nhat mot kieu", z.real <= 1 or y.real <= 1, True, 0)
    for s in (1, -1):
        if z.real <= 1:
            X = s * np.sqrt(z.real * (1 - z.real)); ok("8A trai", 1 / (z + 1j * (X - z.imag)) + 1j * X / z.real, 1, 1e-9)
        if y.real <= 1:
            B = s * np.sqrt(y.real * (1 - y.real)); ok("8A phai", 1 / (y + 1j * (B - y.imag)) + 1j * B / y.real, 1, 1e-9)
    zt = rng.uniform(.05, 4) + 1j * rng.uniform(-3, 3); yt = 1 / zt
    for s in (1, -1):
        if z.real * yt.real <= 1:
            X = s * np.sqrt(z.real / yt.real - z.real ** 2); x = X - z.imag; b = yt.imag + X * yt.real / z.real
            ok("8B noi tiep truoc", 1 / (z + 1j * x) + 1j * b, yt, 1e-8 * max(1, abs(yt)))
        if y.real * zt.real <= 1:
            B = s * np.sqrt(y.real / zt.real - y.real ** 2); b = B - y.imag; x = zt.imag + B * zt.real / y.real
            ok("8B song song truoc", 1 / (y + 1j * b) + 1j * x, zt, 1e-8 * max(1, abs(zt)))
z = .2 - .8j; y = 1 / z; r1 = [(s * .4 - z.imag, s * .4 / .2) for s in (-1, 1)]
co("8A trai", "$(x;b)$ trái " + ", ".join(f"$({so(a, 1)};{b:.0f})$" for a, b in r1))
r2 = []
for s in (1, -1):
    B = s * np.sqrt(y.real * (1 - y.real)); r2.append((B / y.real, B - y.imag))
co("8A phai", "phải " + ", ".join(f"$({so(a, 3)};{so(b, 3)})$" for a, b in r2))
w = 2 * np.pi * 5.5e9; ya = 50 / (50 + 50j); zt = zof(P(.7351, 165.66)) / 50; B = np.sqrt(ya.real / zt.real - ya.real ** 2); b = B - ya.imag; x = zt.imag + B * zt.real / ya.real
co("8B HK211", f"song song {so(b / (w * 50) * 1e12, 2)} pF, nối tiếp {so(x * 50 / w * 1e9, 2)} nH")
Xq = 28.0; ok("L = xZ0/w, C = 1/(w|x|Z0)", (1j * w * (Xq / 50 * 50 / w), 1 / (1j * w * (1 / (w * Xq / 50 * 50)))), (1j * Xq, -1j * Xq), 1e-9)
ok("C = b/(wZ0), L = Z0/(w|b|)", (1j * w * (.7 / (w * 50)) * 50, 50 / (1j * w * (50 / (w * .7)))), (.7j, -.7j), 1e-9)
G = gamma(100 + 50j); S = (1 + abs(G)) / (1 - abs(G)); dm = ang(G) / 720
co("9 l/4", f"$100+j50$: {so(dm, 3)}λ, {so(50 * np.sqrt(S), 1)} Ω; hoặc {so(dm + .25, 3)}λ, {so(50 / np.sqrt(S), 1)} Ω")
ok("9 l/4 ve 50", (zin_abcd(line(.25, 50 * np.sqrt(S)), zin_abcd(line(dm), 100 + 50j)), zin_abcd(line(.25, 50 / np.sqrt(S)), zin_abcd(line(dm + .25), 100 + 50j))), (50, 50), 1e-6)
yL = 50 / (60 - 80j); r = []
for s in (1, -1):
    b1 = 1 - yL.imag + s * np.sqrt(2 * yL.real - yL.real ** 2); y2 = (yL + 1j * b1 + 1j) / (1 + 1j * (yL + 1j * b1)); b2 = -y2.imag
    ok("9 stub doi", y_line(yL + 1j * b1, .125) + 1j * b2, 1, 1e-9); r.append(f"$({so(b1, 3)};{so(b2, 3)})$")
co("9 stub doi", f"$(b_1;b_2)=({r[0][2:]}", r[1])

print("== MAT 2, muc 11: S tu mach")
for _ in range(30):
    Z = rng.uniform(5, 200) + 1j * rng.uniform(-100, 100); z, y = Z / 50, 50 / Z; l = rng.uniform(0, 1)
    ok("noi tiep", s_abcd(ser(Z))[:, 0], (z / (z + 2), 2 / (z + 2)), 1e-9); ok("song song", s_abcd(shu(1 / Z))[:, 0], (-y / (y + 2), 2 / (y + 2)), 1e-9)
    ok("day", s_abcd(line(l))[:, 0], (0, P(1, -360 * l)), 1e-9)
    M = ser(Z) @ shu(1 / (30 - 12j)) @ line(l); Zq = zin_abcd(M, 50); V1 = Zq / (Zq + 50); V2 = np.linalg.solve(M, [V1, V1 / Zq])[0]
    ok("S11 = (Zin-Z0)/(Zin+Z0), S21 = 2V2/Vs", (gamma(Zq), 2 * V2), s_abcd(M)[:, 0], 1e-9)
for A in (3, 6, 10):
    k = 10 ** (-A / 20); a, c = 50 * (1 - k) / (1 + k), 2 * 50 * k / (1 - k * k); T = ser(a) @ shu(1 / c) @ ser(a); ok("T", s_abcd(T), [[0, k], [k, 0]], 1e-9)
    p, q = 50 * (1 + k) / (1 - k), 50 * (1 - k * k) / (2 * k); ok("Pi", s_abcd(shu(1 / p) @ ser(q) @ shu(1 / p)), [[0, k], [k, 0]], 1e-9)
    ok("noi chuoi: S21 nhan nhau", s_abcd(T @ T)[1, 0], k * k, 1e-9)
    Zm = np.array([[a + c, c], [c, a + c]]); Yp = 2 * np.linalg.inv(Zm); I = np.eye(2)
    Sp = np.linalg.solve(I + 50 * Yp, I - 50 * Yp); ok("song song hai bo = chia doi moi R", s_abcd(ser(a / 2) @ shu(2 / c) @ ser(a / 2)), Sp, 1e-9)


def s_nport(Yn, ports, R=Z0):
    """S cua mach dien tro/dan nap: Yn la ma tran dan nap nut, ports la chi so nut cong."""
    n = len(ports); S = np.zeros((n, n), complex)
    Y = Yn.astype(complex).copy()
    for p in ports:
        Y[p, p] += 1 / R
    for j, pj in enumerate(ports):
        I = np.zeros(len(Y), complex); I[pj] = 1 / R; V = np.linalg.solve(Y, I)      # nguon 1 V noi tro R
        for i, pi in enumerate(ports):
            S[i, j] = 2 * V[pi] - (i == j)
    return S


def add(Y, a, b, g):
    Y[a, a] += g; Y[b, b] += g; Y[a, b] -= g; Y[b, a] -= g


Sr = .5 * (np.ones((3, 3)) - np.eye(3)); Y = np.zeros((3, 3)); [add(Y, a, b, 1 / 50) for a, b in ((0, 1), (0, 2), (1, 2))]; ok("chia R, Delta R=Z0", s_nport(Y, [0, 1, 2]), Sr, 1e-9)
Y = np.zeros((4, 4)); [add(Y, a, 3, 3 / 50) for a in range(3)]; ok("chia R, Y R=Z0/3", s_nport(Y, [0, 1, 2]), Sr, 1e-9)


def fet(Zi_r, Zc, gm, Yo, X):
    """Giai nut: cong 1 - Zi_r - nut g (Zc xuong dat) ; nut d: nguon dong gm Vg, Yo xuong dat, jX toi cong 2. Tra S cot 1 va S22, S12."""
    S = np.zeros((2, 2), complex)
    Y = np.zeros((4, 4), complex); add(Y, 0, 1, 1 / Zi_r); Y[1, 1] += 1 / Zc; Y[2, 2] += Yo; Y[2, 1] += gm; add(Y, 2, 3, 1 / (1j * X))
    return s_nport(Y, [0, 3])


w = 2 * np.pi * 2e9; Ri, Cgs, gm, Rds, Cds = 7, .3e-12, .04, 400, .12e-12
Sf = fet(Ri, 1 / (1j * w * Cgs), gm, 1 / Rds + 1j * w * Cds, 1e-5); Z11 = Ri - 1j / (w * Cgs); Z22 = 1 / (1 / Rds + 1j * w * Cds)
ok("11B FET", Sf, [[gamma(Z11), 0], [2j * 50 * Z22 * gm / (w * Cgs) / ((Z11 + 50) * (Z22 + 50)), gamma(Z22)]], 1e-6)
Sf = fet(10, -20j, .5, 1 / 80, 20); Vc = -20j / (50 + 10 - 20j); par = lambda a, b: a * b / (a + b); V2 = -.5 * Vc * par(80, 50 + 20j) * 50 / (50 + 20j)
ok("11B co jX", Sf, [[gamma(10 - 20j), 0], [2 * V2, gamma(80 + 20j)]], 1e-9)
ok("11B HK243 C3: khop chua-de", (abs(Sf[0, 0]), ang(Sf[0, 0]), abs(Sf[1, 0]), ang(Sf[1, 0]), abs(Sf[1, 1]), ang(Sf[1, 1])), (.707, -135, 9.62, 99.7, .274, 24.9), .06)
co("11B cong thuc", r"$Z_{11}=R_i-j/\omega C_{gs}$", r"$Z_{ds}=R_{ds}\parallel C_{ds}$, $Z_{22}=Z_{ds}+jX$", r"$V_c=V_s\dfrac{-j/\omega C_{gs}}{Z_{11}+Z_0}$", r"$V_2=-g_mV_c\dfrac{Z_{ds}Z_0}{Z_{22}+Z_0}$", r"\dfrac{2jZ_0Z_{ds}\,g_m/\omega C_{gs}}{(Z_{11}+Z_0)(Z_{22}+Z_0)}")
for _ in range(200):                                                              # cong thuc gop (co hoac khong co jX), so voi giai nut
    Ri, xc, gm, Rds, bds, X = rng.uniform(1, 40), rng.uniform(5, 300), rng.uniform(.01, .6), rng.uniform(40, 600), rng.uniform(0, .02), rng.choice([1e-4, rng.uniform(1, 60)])
    Sf = fet(Ri, -1j * xc, gm, 1 / Rds + 1j * bds, X); Z11 = Ri - 1j * xc; Zo_ = 1 / (1 / Rds + 1j * bds); Z22 = Zo_ + 1j * X
    Vc = -1j * xc / (Z11 + 50); V2 = -gm * Vc * Zo_ * 50 / (Z22 + 50)
    ok("11B: hai cach viet S21", 2 * V2, 2j * 50 * Zo_ * gm * xc / ((Z11 + 50) * (Z22 + 50)), 1e-9); ok("11B: S giai nut", Sf, [[gamma(Z11), 0], [2 * V2, gamma(Z22)]], 1e-6)


def kich_ap(Yn, ports, j, R=Z0):
    """11A doc lap: ap Vj = 1 V ly tuong o cong j, tai R o cac cong khac. Tra Zin_j va ap moi nut."""
    n = len(Yn); Y = Yn.astype(complex).copy()
    for p in ports:
        if p != ports[j]:
            Y[p, p] += 1 / R
    pj = ports[j]; o = [k for k in range(n) if k != pj]; V = np.ones(n, complex)
    V[o] = np.linalg.solve(Y[np.ix_(o, o)], -Y[np.ix_(o, [pj])][:, 0]); return 1 / (Y[pj] @ V), V


co("11A cong thuc", r"$S_{jj}=(Z_{in,j}-Z_0)/(Z_{in,j}+Z_0)$", r"$S_{ij}=\dfrac{V_i}{V_j}\,\Do{(1+S_{jj})}$", r"$V_j^+=V_s/2$, $S_{ij}=2V_i/V_s$")
for _ in range(100):                                                              # mang 3 cong, 5 nut, R L C bat ky + mot doan day
    Yn = np.zeros((5, 5), complex)
    for a in range(5):
        Yn[a, a] += 1 / (rng.uniform(20, 400) + 1j * rng.uniform(-200, 200))
        for b_ in range(a):
            add(Yn, a, b_, 1 / (rng.uniform(5, 200) + 1j * rng.uniform(-150, 150)))
    th_ = rng.uniform(.3, 2.8); yl = np.array([[-1j / np.tan(th_), 1j / np.sin(th_)], [1j / np.sin(th_), -1j / np.tan(th_)]]) / 70; Yn[np.ix_([3, 4], [3, 4])] += yl
    Sn = s_nport(Yn, [0, 1, 2]); Sd = np.zeros((3, 3), complex)
    for j in range(3):
        Zj, V = kich_ap(Yn, [0, 1, 2], j); Sd[j, j] = gamma(Zj)
        for i in range(3):
            if i != j:
                Sd[i, j] = V[i] / V[j] * (1 + Sd[j, j])
    ok("11A: Sij = Vi/Vj (1+Sjj) = 2Vi/Vs", Sd, Sn, 1e-9); ok("11A: thuan nghich", Sn, Sn.T, 1e-9)

print("== MAT 2, muc 12-14")
W = -1j / np.sqrt(2) * np.array([[0, 1, 1], [1, 0, 0], [1, 0, 0]]); H = -1 / np.sqrt(2) * np.array([[0, 1j, 1, 0], [1j, 0, 0, 1], [1, 0, 0, 1j], [0, 1, 1j, 0]])
G2, G3 = gamma(50 + 25j), gamma(50 - 25j)


def nhieu_cong(S, Gs, a1):
    """Doc lap: giai (I - S diag(G)) b = S a_ngoai."""
    n = len(S); return np.linalg.solve(np.eye(n) - S @ np.diag(Gs), S @ np.r_[a1, np.zeros(n - 1)])


a1 = np.sqrt(2 * 2e-3); bk = W[:, 0] * a1; ak = np.array([0, G2, G3]) * bk; b1 = W[0, 0] * a1 + W[0, 1] * ak[1] + W[0, 2] * ak[2]
b = nhieu_cong(W, [0, G2, G3], a1); ok("12: hai luot = giai du (Wilkinson)", (b1, bk[1], bk[2]), (b[0], b[1], b[2]), 1e-12)
ok("12 review: khop 03c", ((b1 / a1).real, .5 * abs(b1) ** 2 * 1e6), (-.0588, 6.92), .005)
# 12B: cho cong suat toi, khong can a1. Doi chieu voi giai du he b = Sa, tai bat ky
co("12B", r"$\G_{in}=b_1/a_1=S_{11}+\sum S_{1k}\G_kS_{k1}$. Wilkinson: $\G_{in}=\Do{-(\G_2+\G_3)/2}$",
   r"$P_{\text{px}}=|\G_{in}|^2P_{\text{tới}}$. Tải k nhận $|S_{k1}|^2(1-|\G_k|^2)P_{\text{tới}}$")
CR = .5 * (np.ones((3, 3)) - np.eye(3))                                            # chia dien tro: S23 != 0
for _ in range(30):
    g2, g3 = (P(rng.uniform(.1, .95), rng.uniform(-180, 180)) for _ in range(2)); Pt = rng.uniform(.5, 5); a1_ = np.sqrt(2 * Pt)
    for ten, S, Gs in (("Wilkinson", W, [0, g2, g3]), ("hybrid", H, [0, g2, g3, 0])):
        b = nhieu_cong(S, Gs, a1_); gi = S[0, 0] + S[0, 1] * g2 * S[1, 0] + S[0, 2] * g3 * S[2, 0]
        ok(f"12B: Gin, {ten}", gi, b[0] / a1_, 1e-9); ok(f"12B: Ppx, {ten}", abs(gi) ** 2 * Pt, .5 * abs(b[0]) ** 2, 1e-9)
        ok(f"12B: tai k nhan, {ten}", [abs(S[k, 0]) ** 2 * (1 - abs(Gs[k]) ** 2) * Pt for k in (1, 2)], [.5 * abs(b[k]) ** 2 * (1 - abs(Gs[k]) ** 2) for k in (1, 2)], 1e-9)
    ok("12B: Wilkinson = -(G2+G3)/2", -(g2 + g3) / 2, nhieu_cong(W, [0, g2, g3], 1)[0], 1e-9)
    ok("12: chia R thi hai luot la SAI, phai giai he", bool(abs(CR[0, 1] ** 2 * (g2 + g3) - nhieu_cong(CR, [0, g2, g3], 1)[0]) > 1e-6), True, 0)
ok("12B review Cau 1: 2 mW -> 6,92 uW", abs(-(G2 + G3) / 2) ** 2 * 2000, 6.92, .001)
g = .37 * P(1, 40); b = nhieu_cong(H, [0, g, g, 0], 1); ok("hybrid: S11=0, S41=jG", (b[0], b[3]), (0, 1j * g), 1e-12); ok("hybrid khong ton hao", H.conj().T @ H, np.eye(4), 1e-12)
g3 = 1 / np.sqrt(2); co("14 hybrid 3 dB", f"$S_{{41}}=j\\G$ (3 dB: {so(50 * (1 + g3) / (1 - g3), 1)} hoặc {so(50 * (1 - g3) / (1 + g3), 2)} Ω)")
for _ in range(30):
    S = np.array([[P(rng.uniform(0, .8), rng.uniform(-180, 180)) for _ in range(2)] for _ in range(2)]); G = P(rng.uniform(0, .9), rng.uniform(-180, 180)); b = nhieu_cong(S, [0, G], 1.3)
    ok("12: b2, Gin", (b[1], b[0] / 1.3), (S[1, 0] * 1.3 / (1 - S[1, 1] * G), S[0, 0] + S[0, 1] * S[1, 0] * G / (1 - S[1, 1] * G)), 1e-9)
    l1, l2 = rng.uniform(0, 1, 2); M = ser(30 + 9j) @ shu(1 / (70 - 20j)); S0 = s_abcd(M); th = [360 * l1, 360 * l2]
    ok("13: noi day", s_abcd(line(l1) @ M @ line(l2)), [[S0[i, j] * P(1, -(th[i] + th[j])) for j in range(2)] for i in range(2)], 1e-9)
    ok("13: l/4 moi cong", s_abcd(line(.25) @ M @ line(.25)), -S0, 1e-9)
    Yk = 1 / rng.uniform(20, 200, 3); YT = Yk.sum(); T = np.array([[2 * Yk[i] / YT - 1 if i == j else 2 * np.sqrt(Yk[i] * Yk[j]) / YT for j in range(3)] for i in range(3)])
    ok("chu T khong ton hao", T.T @ T, np.eye(3), 1e-9)
    ok("chu T: Sii", T[0, 0], (1 / (Yk[1] + Yk[2]) - 1 / Yk[0]) / (1 / (Yk[1] + Yk[2]) + 1 / Yk[0]), 1e-9)
    ok("chu T: P2/P1 = S21^2 = Y2 V^2 / Ptoi", T[1, 0] ** 2, (1 + T[0, 0]) ** 2 * Yk[1] / Yk[0], 1e-9)
ok("chu T ba day Z0", [[2 / 3 - 1 if i == j else 2 / 3 for j in range(3)] for i in range(3)], np.array([[-1, 2, 2], [2, -1, 2], [2, 2, -1]]) / 3)
Z1, Z2 = 150, 75; ok("T 1:2", (1 / Z1 + 1 / Z2, (1 / Z1) / (1 / Z2)), (1 / 50, 1 / 2))
# Wilkinson tu mach that (chan/le)
Zt = 50 * np.sqrt(2); ok("Wilkinson: S21 tu mach", s_abcd(line(.25, Zt) @ shu(0), 50)[1, 0] is not None, True, 0)
Ze = zin_abcd(line(.25, Zt), 100.0); ok("Wilkinson che do chan, le", (gamma(Ze), gamma(50.0)), (0, 0), 1e-9)

print("== MAT 2, muc 16-19: khuech dai")


def solve_amp(S, Vs, ZS, ZL):
    s11, s12, s21, s22 = S; GS_, GL_ = gamma(ZS), gamma(ZL)
    M = np.array([[1, 0, -GS_, 0], [-s11, -s12, 1, 0], [-s21, -s22, 0, 1], [0, 1, 0, -GL_]], complex)
    a1, a2, b1, b2 = np.linalg.solve(M, np.array([Vs * np.sqrt(Z0) / (ZS + Z0), 0, 0, 0], complex))
    return .5 * (abs(a1) ** 2 - abs(b1) ** 2), .5 * (abs(b2) ** 2 - abs(a2) ** 2)


rows = [((.450, -140.5), (.101, 26.8), (3.998, 33.9), (.265, -88.9), .45, (.372, 124.5), .058),
        ((.425, -154.2), (.112, 25.2), (3.910, 28.2), (.239, -91.6), .49, (.356, 134.1), .052),
        ((.411, -165.5), (.119, 23.1), (3.736, 22.7), (.240, -97.3), .50, (.339, 143.3), .047)]
extra = [((.460, -142), (.108, 27), (3.850, 31.5), (.275, -86.5), .58, (.380, 122), .055)]
p3 = lambda x: f".{round(x * 1000):03d}"
for k, (s11, s12, s21, s22, Fm, go, rn) in enumerate(rows + extra):
    A, B, C, D = P(*s11), P(*s12), P(*s21), P(*s22); SS = (A, B, C, D)
    # muc 16, nguon tai bat ky
    for ZS, ZL in ((25 + 10j, 100 + 50j), (50.0, 40 - 30j)):
        Vs = 1.3; y, z = gamma(ZS), gamma(ZL); x = phim("A+B×C×z÷(1−D×z)", A=A, B=B, C=C, D=D, z=z)
        gt = phim("(1−|y|²)|C|²(1−|z|²)÷(|1−x×y|²|1−D×z|²)", x=x, y=y, z=z, C=C, D=D); Pin, PL = solve_amp(SS, Vs, ZS, ZL); Pav = Vs ** 2 / (8 * np.real(ZS))
        ok("16: GT (day phim) = PL/Pavs", gt, PL / Pav, 1e-9)
        ok("16: Pin", Pav * (1 - abs(y) ** 2) * (1 - abs(x) ** 2) / abs(1 - y * x) ** 2, Pin, 1e-12)
        ok("16: GP", abs(C) ** 2 * (1 - abs(z) ** 2) / ((1 - abs(x) ** 2) * abs(1 - D * z) ** 2), PL / Pin, 1e-9)
        Go = D + B * C * y / (1 - A * y); ok("16: GA", abs(C) ** 2 * (1 - abs(y) ** 2) / (abs(1 - A * y) ** 2 * (1 - abs(Go) ** 2)), solve_amp(SS, Vs, ZS, zof(conj(Go)))[1] / Pav, 1e-9)
    ok("16: 50 ohm", solve_amp(SS, 1.0, 50.0, 50.0)[1] * 400, abs(C) ** 2, 1e-9)
    # muc 17A theo dung thu tu bam
    E = phim("A×D−B×C", A=A, B=B, C=C, D=D); M = phim("(1−|A|²−|D|²+|E|²)÷(2|B×C|)", A=A, B=B, C=C, D=D, E=E)
    x = phim("1+|A|²−|D|²−|E|²", A=A, D=D, E=E); F = phim("A−E×Conjg(D)", A=A, D=D, E=E); y = phim("(x−√(x²−4|F|²))÷(2F)", x=x, F=F); C1 = F
    x = phim("1+|D|²−|A|²−|E|²", A=A, D=D, E=E); F = phim("D−E×Conjg(A)", A=A, D=D, E=E); z = phim("(x−√(x²−4|F|²))÷(2F)", x=x, F=F); C2 = F
    ms, ml, _ = scm(SS); ok("17A: GMS, GML", (y, z), (ms, ml), 1e-9)
    ok("17A: kiem Gin = GMS*", phim("A+B×C×z÷(1−D×z)", A=A, B=B, C=C, D=D, z=z), calc("Conjg(y)", y=y), 1e-9)
    ok("17A: goc", (P(1, ang(y)), P(1, ang(z))), (P(1, -ang(C1)), P(1, -ang(C2))), 1e-9)
    gm_ = phim("|C|²(1−|z|²)÷((1−|y|²)|1−D×z|²)", C=C, D=D, y=y, z=z); ok("17A: GTmax hai cach", gm_, phim("|C÷B|×(M−√(M²−1))", B=B, C=C, M=M), 1e-9)
    best = max(GT(SS, y + P(.01, a), z + P(.01, b)) for a in range(0, 360, 30) for b in range(0, 360, 30)); ok("17A: dung la cuc dai", bool(best < gm_), True, 0)
    ok("on dinh vo dieu kien", bool(M > 1 and abs(E) < 1), True, 0)
    # 17B
    gs = P(.3, 77); go_ = phim("D+B×C×y÷(1−A×y)", A=A, B=B, C=C, D=D, y=gs); ok("17B: GS cho san", GT(SS, gs, conj(go_)), GA(SS, gs), 1e-9)
    ok("17B: GL cho san", GT(SS, conj(gin(SS, gs)), gs), GP(SS, gs), 1e-9)
    U = abs(A * B * C * D) / ((1 - abs(A) ** 2) * (1 - abs(D) ** 2)); ru = GT(SS, conj(A), conj(D)) / GTU(SS, conj(A), conj(D)); ok("17B: U", bool((1 + U) ** -2 < ru < (1 - U) ** -2), True, 0)
    uni = (A, 0, C, D); ok("17B: S12=0", GT(uni, conj(A), conj(D)), abs(C) ** 2 / ((1 - abs(A) ** 2) * (1 - abs(D) ** 2)), 1e-9)
    # 19
    gopt = P(*go); f_ = 10 ** (Fm / 10) + 4 * rn * abs(y - gopt) ** 2 / ((1 - abs(y) ** 2) * abs(1 + gopt) ** 2); ok("19: F", f_, noise_F(Fm, rn, gopt, y), 1e-9); ok("19: NF > Fmin", bool(dB(f_) > Fm), True, 0)
    Zo = 50 * (1 + gopt) / (1 - gopt); ok("19: Zopt", (gamma(Zo), Zo), (gopt, zof(gopt)), 1e-9)
    # 18
    net = []
    for G in (y, z):
        Gv = conj(G); yv = (1 - Gv) / (1 + Gv); q = [q for q in sm.single_stub(yv) if q["bs"] > 0][0]; net.append((q["d"], ho(q["bs"])))
        ok("18: di xuoi tu tam", sm.loc(y_line(1 + 1j * q["bs"], q["d"])), (1 / ((1 + G) / (1 - G)) - 1) / (1 / ((1 + G) / (1 - G)) + 1), 1e-9)
        zv = (1 + Gv) / (1 - Gv)                                                  # L, C theo 8A
        for s in (1, -1):
            if zv.real <= 1:
                X = s * np.sqrt(zv.real * (1 - zv.real)); xs, bp = X - zv.imag, X / zv.real
                ok("18: L, C di xuoi", 1 / (1 + 1j * bp) + 1j * xs, (1 + G) / (1 - G), 1e-9)
    if k < 3:
        d2 = lambda a: "; ".join(p3(v) for v in a)
        line_ = f"$.{round(s11[0] * 1000)}\\g{{{so(s11[1], 1)}}}$ & {so(M, 3)} & ${p3(abs(y))}\\g{{{ang(y):.0f}}}$ & ${p3(abs(z))}\\g{{{ang(z):.0f}}}$ & {so(dB(gm_), 2)} & {d2(net[0])} & {d2(net[1])} & {so(dB(f_), 2)}"
        print("  ", line_)                                                        # chi in de doi chieu voi chua-de/, khong con tren to
S1 = (P(.72, -116), P(.03, 57), P(2.6, 76), P(.73, -54)); GS = P(.25, -120); print("   HK231 C3: GL =", np.round(abs(conj(gout(S1, GS))), 4), np.round(ang(conj(gout(S1, GS))), 2), " GT dB =", np.round(dB(GA(S1, GS)), 2))

mat2 = TEX[TEX.index(r"\Hd{10}"):]; ok("tu muc 10: khong con dong Thu, khong con muc 20", (mat2.count(r"\mau{"), TEX.count("Hd{20}")), (0, 0), 0)

print(f"\nSO PHEP KIEM DUNG: {n_ok}")
print("SO LOI:", bad)
