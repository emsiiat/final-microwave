"""Checks for 03e (relations with Z, Y, ABCD; cascading) - level B."""
import numpy as np
from snet import *

Z0 = 50.0


def abcd_series(Z):
    return np.array([[1, Z], [0, 1]], complex)


def abcd_shunt(Y):
    return np.array([[1, 0], [Y, 1]], complex)


def abcd_line(Zc, th):
    return np.array([[np.cos(th), 1j * Zc * np.sin(th)], [1j * np.sin(th) / Zc, np.cos(th)]], complex)


def abcd_to_s(M, Z0=50.0):
    A, B, C, D = M.ravel()
    den = A + B / Z0 + C * Z0 + D
    return np.array([[(A + B / Z0 - C * Z0 - D) / den, 2 * (A * D - B * C) / den],
                     [2 / den, (-A + B / Z0 - C * Z0 + D) / den]])


def s_to_abcd(S, Z0=50.0, slide_typo=False):
    """Pozar Table 4.2. Slide thay Hieu tr. 38 prints D with '- S12 S21' (typo)."""
    S11, S12, S21, S22 = S.ravel()
    A = ((1 + S11) * (1 - S22) + S12 * S21) / (2 * S21)
    B = Z0 * ((1 + S11) * (1 + S22) - S12 * S21) / (2 * S21)
    C = ((1 - S11) * (1 - S22) - S12 * S21) / (2 * S21) / Z0
    sgn = -1 if slide_typo else +1
    D = ((1 - S11) * (1 + S22) + sgn * S12 * S21) / (2 * S21)
    return np.array([[A, B], [C, D]])


def z_to_s(Z, Z0=50.0):
    E = np.eye(len(Z))
    return (Z - Z0 * E) @ np.linalg.inv(Z + Z0 * E)


def s_to_z(S, Z0=50.0):
    E = np.eye(len(S))
    return Z0 * (E + S) @ np.linalg.inv(E - S)


def cascade_s(SA, SB):
    """Hieu tr. 41: S of A followed by B."""
    DA = np.linalg.det(SA); DB = np.linalg.det(SB)
    den = 1 - SB[0, 0] * SA[1, 1]
    return np.array([[SA[0, 0] - SB[0, 0] * DA, SA[0, 1] * SB[0, 1]],
                     [SB[1, 0] * SA[1, 0], SB[1, 1] - SA[1, 1] * DB]]) / den


print("=== Bai mau 03e: Ex3.1 via ABCD (series R1, shunt 1/R3, series R2) ===")
k = 1 / np.sqrt(2); R = Z0 * (1 - k) / (1 + k); R3 = (Z0 ** 2 - R ** 2) / (2 * R)
M = abcd_series(R) @ abcd_shunt(1 / R3) @ abcd_series(R)
print(" ABCD =", np.round(M, 4).tolist())
print(f"  A = 1 + R/R3 = {1 + R/R3:.4f}; B = 2R + R^2/R3 = {2*R + R**2/R3:.4f}; C = 1/R3 = {1/R3:.6f}")
S = abcd_to_s(M)
print(" S from ABCD:"); print(mat(S))
print(" equals circuit:", np.allclose(S, smatrix([("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R)], [1, 2])))
print(" AD - BC =", np.round(np.linalg.det(M), 12), "(reciprocal -> 1)")
print(" back to ABCD (Pozar, D with +S12S21):", np.allclose(s_to_abcd(S), M))
print(" back to ABCD (slide tr. 38, D with -S12S21):", np.allclose(s_to_abcd(S, slide_typo=True), M),
      " D =", np.round(s_to_abcd(S, slide_typo=True)[1, 1], 4), "vs A =", np.round(M[0, 0], 4))
Zm = np.array([[R + R3, R3], [R3, R + R3]])
print(" Z matrix of T:", Zm.round(3).tolist(), " -> S:", np.allclose(z_to_s(Zm), S))
print()

print("=== Hieu Ex 2 (tr. 14): ABCD of Z1 - Y - Z2 ===")
Z1, Y, Z2 = 10 + 20j, 0.01 - 0.005j, 30 - 10j
M = abcd_series(Z1) @ abcd_shunt(Y) @ abcd_series(Z2)
Mf = np.array([[1 + Z1 * Y, Z1 + Z2 + Z1 * Z2 * Y], [Y, 1 + Z2 * Y]])
print(" product == formula:", np.allclose(M, Mf))
S = abcd_to_s(M)
print(" S from ABCD == circuit:", np.allclose(S, smatrix([("Z", 1, 3, Z1), ("Z", 3, 0, 1 / Y), ("Z", 3, 2, Z2)], [1, 2])))
print()

print("=== Hieu Ex 1 (tr. 12): ideal transformer 1:N, N = 2 ===")
N = 2.0
S = abcd_to_s(np.array([[1 / N, 0], [0, N]]))
print(mat(S)); print(" lossless", is_lossless(S), " reciprocal", is_reciprocal(S))
print(f" check: Z0/N^2 = {Z0/N**2} -> Gamma = {(Z0/N**2-Z0)/(Z0/N**2+Z0):.3f}")
print()

print("=== Line section (Hieu tr. 32) via ABCD ===")
for th in (np.pi / 2, np.pi, np.deg2rad(54)):
    print(f" theta = {np.degrees(th):.0f}: S =", [pol(x) for x in abcd_to_s(abcd_line(Z0, th)).ravel()])
print(" line with Zc = 100 on Z0 = 50, quarter wave:", [pol(x) for x in abcd_to_s(abcd_line(100, np.pi / 2)).ravel()])
print()

print("=== Hieu tr. 41 cascading formula vs circuit ===")
elsA = [("Z", 1, 3, 20 + 15j), ("Z", 3, 0, 80 - 30j), ("Z", 3, 2, 5)]
elsB = [("Z", 1, 0, 120), ("Z", 1, 2, 10 - 40j)]
SA = smatrix(elsA, [1, 2]); SB = smatrix(elsB, [1, 2])
Stot = smatrix([("Z", 1, 3, 20 + 15j), ("Z", 3, 0, 80 - 30j), ("Z", 3, 5, 5), ("Z", 5, 0, 120), ("Z", 5, 2, 10 - 40j)], [1, 2])
print(" formula == circuit:", np.allclose(cascade_s(SA, SB), Stot))
print(" ABCD product == circuit:", np.allclose(abcd_to_s(s_to_abcd(SA) @ s_to_abcd(SB)), Stot))
print()

print("=== HK221 C2(c): two 3 dB T attenuators (R0 = 75) in cascade and in parallel ===")
Z75 = 75.0
k = 1 / np.sqrt(2); R = Z75 * (1 - k) / (1 + k); R3 = (Z75 ** 2 - R ** 2) / (2 * R)
casc = [("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 4, R), ("Z", 4, 5, R), ("Z", 5, 0, R3), ("Z", 5, 2, R)]
par = [("Z", 1, 3, R), ("Z", 3, 0, R3), ("Z", 3, 2, R), ("Z", 1, 4, R), ("Z", 4, 0, R3), ("Z", 4, 2, R)]
Sc = smatrix(casc, [1, 2], Z75); Sp = smatrix(par, [1, 2], Z75)
print(" cascade:"); print(mat(Sc)); print(f"  S21 = {db(Sc[1,0]):.2f} dB")
print(" parallel:"); print(mat(Sp)); print(np.round(Sp, 4))
# by Y matrices: Y = Y0/(1-k^2) [[1+k^2, -2k], [-2k, 1+k^2]]; parallel -> 2Y
Y1 = (1 / Z75) / (1 - k ** 2) * np.array([[1 + k ** 2, -2 * k], [-2 * k, 1 + k ** 2]])
y = 2 * Y1 * Z75
Sy = (np.eye(2) - y) @ np.linalg.inv(np.eye(2) + y)
print("  via Y-add:", np.allclose(Sy, Sp), " y =", np.round(y, 4).tolist())
print(f"  |S11| = {abs(Sp[0,0]):.4f} (RL {-db(Sp[0,0]):.2f} dB), |S21| = {abs(Sp[1,0]):.4f} ({db(Sp[1,0]):.2f} dB), col power {col_power(Sp)[0]:.4f}")
print(f"  equivalent: same attenuator scaled to R0/2 = {Z75/2}: R1 = {R/2:.3f}, R3 = {R3/2:.3f}")
