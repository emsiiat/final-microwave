"""Checks for 03a (definition of S, waves, power, dB)."""
import numpy as np
from snet import *

d = np.deg2rad
Z0 = 50.0

print("=== Bai mau 03a: slide chung Example 4 (tr. PDF 17) + nguon tu dat Vs = 2 V, Zs = 50 ===")
S = np.array([[0.15, 0.85 * np.exp(-1j * d(45))],
              [0.85 * np.exp(1j * d(45)), 0.2]])
Vs = 2.0
V1p = Vs / 2                       # matched source -> incident wave Vs/2
a1 = V1p / np.sqrt(Z0)
b1, b2 = S[0, 0] * a1, S[1, 0] * a1
V1m, V2m = b1 * np.sqrt(Z0), b2 * np.sqrt(Z0)
print(" V1+ =", pol(V1p), " V1- =", pol(V1m), " V1 =", pol(V1p + V1m))
print(" V2 = V2- =", pol(V2m), "(port 2 matched, a2 = 0)")
Pinc = abs(a1) ** 2 / 2; Pref = abs(b1) ** 2 / 2; Pl = abs(b2) ** 2 / 2
print(f" P_inc = {Pinc*1e3:.4f} mW, P_ref = {Pref*1e3:.4f} mW, P_load = {Pl*1e3:.4f} mW, P_lost = {(Pinc-Pref-Pl)*1e3:.4f} mW")
print(f" fractions: |S11|^2 = {abs(S[0,0])**2:.4f}, |S21|^2 = {abs(S[1,0])**2:.4f}, lost = {1-abs(S[0,0])**2-abs(S[1,0])**2:.4f}")
print(f" RL = {-db(S[0,0]):.2f} dB, IL = {-db(S[1,0]):.2f} dB")
# check against total V, I at port 1: I1 = (V1+ - V1-)/Z0, P = 0.5 Re{V1 I1*}
I1 = (V1p - V1m) / Z0
print(f" check P_net port1 = 0.5 Re(V1 I1*) = {0.5*np.real((V1p+V1m)*np.conj(I1))*1e3:.4f} mW (= P_inc - P_ref)")
print()

print("=== Exercise 4 (b),(c) (slide chung tr. PDF 27) ===")
S4 = np.array([[0.178 * np.exp(1j * d(90)), 0.6 * np.exp(1j * d(45)), 0.4 * np.exp(1j * d(45)), 0],
               [0.6 * np.exp(1j * d(45)), 0, 0, 0.3 * np.exp(-1j * d(45))],
               [0.4 * np.exp(1j * d(45)), 0, 0, 0.5 * np.exp(-1j * d(45))],
               [0, 0.3 * np.exp(-1j * d(45)), 0.5 * np.exp(-1j * d(45)), 0]])
print(f" (b) RL port 1 = {-db(S4[0,0]):.2f} dB")
print(f" (c) IL 2->4 = {-db(S4[3,1]):.2f} dB, phase of S42 = {np.degrees(np.angle(S4[3,1])):.1f} deg -> delay 45 deg")
print()

print("=== Slide thay Hieu tr. PDF 30: one-port (ADS), f = 10 kHz ===")
f = 10e3; w = 2 * np.pi * f
els = [("Z", 1, 2, 10), ("Z", 2, 3, 1j * w * 47e-6), ("Z", 3, 0, 1 / (1j * w * 50e-9)), ("Z", 3, 0, 180)]
S1 = smatrix(els, [1])
Zin = 10 + 1j * w * 47e-6 + 1 / (1 / 180 + 1j * w * 50e-9)
G = S1[0, 0]
print(" Zin =", cfmt(Zin, 3), " S11 =", cfmt(G), "=", pol(G), " VSWR =", f"{(1+abs(G))/(1-abs(G)):.3f}")
print()

print("=== dB conversions ===")
for x in (3.998, 0.85, 0.15, 1 / np.sqrt(2), 0.5):
    print(f" |S| = {x:.4f} -> {db(x):+.2f} dB")
print(f" RL = 10 dB -> |S11| = {10**(-10/20):.4f}, |S11|^2 = {10**(-1):.3f}")
print()

print("=== HK241 C2(b): S = 1/2 [[0,1,1],[1,0,1],[1,1,0]] ===")
S3 = 0.5 * (np.ones((3, 3)) - np.eye(3))
print(" column power =", col_power(S3), "-> fraction lost =", 1 - col_power(S3)[0])
print(f" |S21| = 0.5 -> {db(0.5):.2f} dB to each output; reciprocal: {is_reciprocal(S3)}")
