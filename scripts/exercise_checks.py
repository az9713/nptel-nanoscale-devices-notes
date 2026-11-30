"""Numerical checks for the solved exercises added on 2026-11-30.

Each block recomputes the numbers printed in one chapter's new solutions and
asserts them at the printed precision. Lecture 1's new numbers are checked in
scaling_lab.py. No input. Writes exercise-checks.json at the course root.
Requires numpy and scipy.
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy import integrate, optimize, special

q = 1.602176634e-19
h = 6.62607015e-34
hb = h / (2 * math.pi)
kB = 1.380649e-23
me = 9.1093837139e-31
eps0 = 8.8541878128e-12
G0 = 2 * q * q / h
R = {}


def close(value, target, rel=None, abs_=None):
    if abs_ is not None:
        assert abs(value - target) <= abs_, (value, target)
    else:
        assert abs(value - target) <= (rel or 5e-4) * abs(target), (value, target)
    return value


def F(j, eta):
    """Normalized Fermi-Dirac integral with 1/Gamma(j+1), j > -1."""
    f = lambda x: x ** j / (1 + math.exp(x - eta)) if x - eta < 700 else 0.0
    upper = max(eta, 0) + 60
    val = integrate.quad(f, 0, upper, limit=200)[0]
    return val / math.gamma(j + 1)


def Fm1h(eta):
    """F_{-1/2} via substitution x=t^2 to remove the endpoint singularity."""
    g = lambda t: 2 / (1 + math.exp(t * t - eta)) if t * t - eta < 700 else 0.0
    return integrate.quad(g, 0, math.sqrt(max(eta, 0) + 60), limit=200)[0] / math.gamma(0.5)


# ---- chapter blocks are appended below ----

# Lecture 2, Exercises 5-6.
kT = kB * 300
I1 = lambda V: 2 * q * kT / h * (math.log(2) - math.log1p(math.exp(-q * V / kT)))
G_edge = (I1(1e-3) / 1e-3) / G0
assert close(G_edge, 0.4952, rel=2e-4)
assert close(I1(1e-3) * 1e9, 38.37, rel=2e-4) and close(G0 * 1e-3 * 1e9, 77.48, rel=2e-4)
assert close(I1(0.1) * 1e6, 1.347, rel=5e-4) and close(I1(0.1) / (G0 * 0.1), 0.174, rel=3e-3)
assert close(2 * q * kT / h * math.log(2) * 1e6, 1.388, rel=5e-4)
# Large-eta limit: energy-independent open mode gives exactly G0*V.
eS, eD = 40.0, 40.0 - q * 1e-3 / kT
assert close(2 * q * kT / h * (math.log1p(math.exp(eS)) - math.log1p(math.exp(eD))), G0 * 1e-3, rel=1e-9)
m = 0.26 * me
v_rms = math.sqrt(3 * kT / m)
lam = v_rms * 1e-13
vd = q * 1e-13 * 1e6 / m
assert close(v_rms, 2.29e5, rel=2e-3) and close(lam * 1e9, 22.9, rel=2e-3)
assert close(1e-6 / lam, 43.7, rel=2e-3) and close(10e-9 / lam, 0.437, rel=2e-3)
assert close(vd, 6.76e4, rel=2e-3) and close(vd / v_rms, 0.295, rel=3e-3)
assert close(q * 1e-13 / m * 1e4, 676, rel=1e-3)
R['lecture-02'] = dict(edge_conductance_over_G0=G_edge, I_1mV_nA=I1(1e-3) * 1e9,
                       I_100mV_uA=I1(0.1) * 1e6, v_rms=v_rms, lambda_nm=lam * 1e9,
                       drift_1V_per_um=vd, mobility_cm2=q * 1e-13 / m * 1e4)

# Lecture 3, Exercise 6.
lam_dB = {}
for ratio in (1.0, 0.26):
    k = math.sqrt(2 * ratio * me * kT) / hb
    lam_dB[ratio] = 2 * math.pi / k * 1e9
assert close(kT / q * 1e3, 25.85, rel=2e-4)
assert close(lam_dB[1.0], 7.63, rel=1e-3) and close(lam_dB[0.26], 14.96, rel=1e-3)
E10 = {r: hb ** 2 * (2 * math.pi / 10e-9) ** 2 / (2 * r * me) / q * 1e3 for r in (1.0, 0.26)}
assert close(E10[1.0], 15.04, rel=1e-3) and close(E10[0.26], 57.85, rel=1e-3)
R['lecture-03'] = dict(lambda_dB_nm=lam_dB, energy_for_10nm_wavelength_meV=E10)

# Module 04-07, Exercise 6: first Kronig-Penney band width versus barrier width.
HB2M = hb ** 2 / (2 * me) / q * 1e18  # eV nm^2


def kp_F(E, a, b, U0=1.0):
    al, ka = math.sqrt(E / HB2M), math.sqrt((U0 - E) / HB2M)
    return (math.cos(al * a) * math.cosh(ka * b)
            + (ka ** 2 - al ** 2) * math.sin(al * a) * math.sinh(ka * b) / (2 * al * ka))


def first_band(b, a=1.0):
    grid = np.arange(1e-4, 0.5, 1e-5)
    vals = np.array([kp_F(E, a, b) for E in grid])
    inside = np.abs(vals) <= 1
    i0 = int(np.argmax(inside))
    i1 = i0 + int(np.argmax(~inside[i0:]))
    lo = optimize.brentq(lambda E: kp_F(E, a, b) - 1, grid[i0 - 1], grid[i0])
    hi = optimize.brentq(lambda E: kp_F(E, a, b) + 1, grid[i1 - 1], grid[i1])
    return lo, hi


bands = {b: first_band(b) for b in (0.5, 1.0, 1.5)}
widths = {b: (hi - lo) * 1e3 for b, (lo, hi) in bands.items()}
assert close(bands[0.5][0], 0.172551, rel=1e-5) and close(bands[0.5][1], 0.209902, rel=1e-5)
assert close(widths[0.5], 37.35, rel=3e-4) and close(widths[1.0], 3.724, rel=3e-4)
assert close(widths[1.5], 0.3718, rel=3e-4)
assert close(widths[0.5] / widths[1.0], 10.03, rel=5e-4) and close(widths[1.0] / widths[1.5], 10.02, rel=5e-4)
E_iso = optimize.brentq(lambda E: math.sqrt(E / HB2M) * math.tan(math.sqrt(E / HB2M) * 0.5)
                        - math.sqrt((1 - E) / HB2M), 0.1, 0.3)
kap = math.sqrt((1 - E_iso) / HB2M)
assert close(E_iso, 0.19076, rel=2e-5) and close(kap, 4.609, rel=2e-4)
assert close(math.exp(-kap * 0.5), 0.0998, rel=5e-4)
assert bands[1.5][0] < E_iso < bands[1.5][1]
R['module-04-07'] = dict(first_band_eV=bands, width_meV=widths, isolated_level_eV=E_iso,
                         kappa_per_nm=kap)

# Module 15-16, Exercise 6: fixed sheet density, temperature-dependent chemical potential.
D2 = 0.835463
n2 = D2 * kB * 300 / q * math.log1p(math.exp(0.05 / (kB * 300 / q)))
assert close(n2, 0.04469, rel=2e-4)
mu2 = {}
for T in (77, 300, 400, 600):
    kTe = kB * T / q
    x = n2 / (D2 * kTe)
    mu2[T] = dict(exact_meV=1e3 * kTe * math.log(math.expm1(x)), boltzmann_meV=1e3 * kTe * math.log(x))
assert close(n2 / D2 * 1e3, 53.49, rel=2e-4) and close(mu2[77]['exact_meV'], 53.49, rel=2e-4)
assert close(mu2[300]['exact_meV'], 50.00, rel=1e-6) and close(mu2[300]['boltzmann_meV'], 18.80, rel=3e-4)
assert close(mu2[400]['exact_meV'], 45.28, rel=2e-4) and close(mu2[600]['exact_meV'], 30.79, rel=3e-4)
assert close(mu2[600]['boltzmann_meV'], 1.76, rel=3e-3)
errs = {T: mu2[T]['exact_meV'] - mu2[T]['boltzmann_meV'] for T in (300, 400, 600)}
assert close(mu2[400]['boltzmann_meV'], 15.15, rel=5e-4)
assert close(errs[300], 31.2, rel=2e-3) and close(errs[400], 30.1, rel=2e-3) and close(errs[600], 29.0, rel=2e-3)
assert close(errs[300] / (kB * 300 / q * 1e3), 1.21, rel=3e-3) and close(errs[400] / (kB * 400 / q * 1e3), 0.87, rel=5e-3)
assert close(errs[600] / (kB * 600 / q * 1e3), 0.56, rel=5e-3) and min(errs[T] / (kB * T / q * 1e3) for T in errs) > 0.5
R['module-15-16'] = dict(n2_per_nm2=n2, mu_minus_E1=mu2)

# Module 17-20, Exercise 6: swap the contact rates.
rS, rD, fS, fD = 0.5e12, 2e12, 0.8, 0.2
fc = (rS * fS + rD * fD) / (rS + rD)
flux = rS * rD / (rS + rD) * (fS - fD)
assert close(fc, 0.32, rel=1e-12) and close(flux, 0.24e12, rel=1e-12)
assert close(q * flux * 1e9, 38.4522, rel=1e-5)
assert close(1 / (rS + rD) * 1e12, 0.4, rel=1e-12)
assert close(fc / flux * 1e12, 1.333, rel=3e-4) and close(0.68 / flux * 1e12, 2.833, rel=3e-4)
R['module-17-20'] = dict(occupation_swapped=fc, flux_per_s=flux, current_nA=q * flux * 1e9)

# Module 21-23, Exercise 6: integer part of the continuum count; width for five modes.
m = 0.2 * me
k = math.sqrt(2 * m * 0.1 * q) / hb
assert close(20e-9 * k / math.pi, 4.612, rel=2e-4) and close(k * 1e-9, 0.7245, rel=2e-4)
W5 = 5 * math.pi / k
assert close(W5 * 1e9, 21.68, rel=2e-4)
th22 = [(hb * n * math.pi / 22e-9) ** 2 / (2 * m) / q * 1e3 for n in range(1, 6)]
assert sum(E < 100 for E in th22) == 5 and math.floor(22e-9 * k / math.pi) == 5
assert close(th22[4], 97.12, rel=2e-4) and close(th22[3], 62.15, rel=2e-4)
assert close(th22[4] - th22[3], 34.96, rel=2e-4)
assert close(kB * 4.2 / q * 1e3, 0.362, rel=2e-3)
for Wn in np.linspace(5e-9, 60e-9, 551):
    exact = sum(1 for n in range(1, 200) if n * math.pi / Wn < k)
    assert exact == math.floor(Wn * k / math.pi)
R['module-21-23'] = dict(k_per_nm=k * 1e-9, W_five_modes_nm=W5 * 1e9, thresholds_22nm_meV=th22)

# Module 24-27, Exercise 5: recombination breaks position-independent flux.
L, Ld, W, n0, Dd = 200e-9, 200e-9, 1e-6, 1e15, 0.01
tau_r = Ld ** 2 / Dd
x = np.linspace(0, L, 4001)
prof = n0 * np.sinh((L - x) / Ld) / np.sinh(L / Ld)
resid = Dd * np.gradient(np.gradient(prof, x), x)[5:-5] - prof[5:-5] / tau_r
assert np.max(np.abs(resid)) < 1e-4 * n0 / tau_r
I0 = q * W * Dd * n0 / L
Isrc = I0 * (L / Ld) / math.tanh(L / Ld)
Idrn = I0 * (L / Ld) / math.sinh(L / Ld)
stored = W * n0 * Ld * (math.cosh(L / Ld) - 1) / math.sinh(L / Ld)
assert close(tau_r * 1e12, 4.0, rel=1e-12) and close(I0 * 1e6, 8.01, rel=2e-4)
assert close(Isrc * 1e6, 10.52, rel=2e-4) and close(Idrn * 1e6, 6.82, rel=5e-4)
assert close(Isrc / I0, 1.313, rel=2e-4) and close(Idrn / I0, 0.851, rel=3e-4)
assert close(stored / (W * n0 * L / 2), 0.924, rel=3e-4) and close(stored, 92.4, rel=3e-4)
assert close((Isrc - Idrn) / q, stored / tau_r, rel=1e-9)
assert close(stored / tau_r, 2.31e13, rel=2e-3)
# Exercise 6: two-length resistance extraction.
RB = h / (2 * q * q) / 4
R1, R2 = RB * 1.1, RB * 11
slope = (R2 - R1) / 990
icpt = R1 - slope * 10
assert close(R1, 3549.3, rel=1e-4) and close(R2, 35492.6, rel=1e-5)
assert close(slope, 32.27, rel=2e-4) and close(icpt, 3226.6, rel=1e-4)
assert close(h / (2 * q * q) / icpt, 4.0, rel=1e-9) and close(icpt / slope, 100.0, rel=1e-9)
icpt_x = icpt + 500
assert close(h / (2 * q * q) / icpt_x, 3.463, rel=3e-4) and close(icpt_x / slope, 115.5, rel=3e-4)
R['module-24-27'] = dict(I_source_uA=Isrc * 1e6, I_drain_uA=Idrn * 1e6, stored=stored,
                         R10=R1, R1000=R2, slope_ohm_per_nm=slope, intercept=icpt)

# Module 28-32, Exercise 5: nondegenerate ballistic apparent mobility.
m = 0.2 * me
mu_bal = lambda Lc: q * Lc / math.sqrt(2 * math.pi * m * kT)
assert close(mu_bal(100e-9) * 1e4, 2327, rel=3e-4) and close(mu_bal(10e-9) * 1e4, 232.7, rel=3e-4)
# independent route: Fermi-integral conductance / population at eta = -8
eta, Wc = -8.0, 1e-6
C = Wc * math.sqrt(2 * m) / (math.pi * hb)
Mbar = C * math.sqrt(kT) * math.sqrt(math.pi) / 2 * Fm1h(eta)
ns = m / (math.pi * hb ** 2) * kT * math.log1p(math.exp(eta))
mu_q = G0 * Mbar * 100e-9 / (q * ns * Wc)
assert close(mu_q, mu_bal(100e-9), rel=2e-3)
mu_app = 1 / (1 / mu_bal(100e-9) + 1 / 300e-4)
assert close(1 / (1 / mu_bal(10e-9) + 1 / 300e-4) * 1e4, 131.0, rel=5e-4)
assert close(mu_app * 1e4, 265.7, rel=3e-4) and close(100 * 300e-4 / mu_bal(100e-9), 12.89, rel=3e-4)
# Exercise 6: 3D ballistic conductor from density.
n3, A3 = 1e26, 100e-18
kF3 = (3 * math.pi ** 2 * n3) ** (1 / 3)
M3 = A3 * kF3 ** 2 / (4 * math.pi)
assert close(kF3, 1.436e9, rel=3e-4) and close(M3, 16.41, rel=3e-4)
assert close(G0 * M3 * 1e3, 1.271, rel=3e-4) and close(1 / (G0 * M3), 786.6, rel=3e-4)
assert close(G0 * M3 * 20e-9 / A3, 2.54e5, rel=2e-3) and close(G0 * M3 * 200e-9 / A3, 2.54e6, rel=2e-3)
exact3 = sum(1 for a in range(1, 40) for b in range(1, 40)
             if (a * math.pi / 10e-9) ** 2 + (b * math.pi / 10e-9) ** 2 < kF3 ** 2)
assert exact3 == 13
R['module-28-32'] = dict(mu_bal_100nm_cm2=mu_bal(100e-9) * 1e4, mu_app_cm2=mu_app * 1e4,
                         kF=kF3, modes_continuum=M3, modes_hardwall=exact3, R_ohm=1 / (G0 * M3))

# Module 33-34, Exercise 5: square-wire conductance staircase.
e1 = (math.pi * hb / 5e-9) ** 2 / (2 * m) / q
thr = sorted(e1 * (i * i + j * j) for i in range(1, 6) for j in range(1, 6))
fermi = lambda E, mu_, kTe: 1 / (1 + math.exp((E - mu_) / kTe))
kTe = kB * 300 / q
Gw = lambda mu_: sum(fermi(E, mu_, kTe) for E in thr)
assert close(thr[0], 0.15041, rel=1e-4) and close(thr[1], 0.37603, rel=1e-4) and thr[1] == thr[2]
assert close(thr[3], 0.60165, rel=1e-4)
assert close(Gw(0.2), 0.8741, rel=2e-4) and close(G0 * Gw(0.2) * 1e6, 67.73, rel=2e-4)
assert close(fermi(thr[0], 0.2, kTe), 0.8719, rel=2e-4) and close(Gw(0.4), 2.433, rel=3e-4)
# kernel quadrature check of the summed Fermi factor
Gk = sum(integrate.quad(lambda E: 1 / (4 * kTe) / math.cosh((E - 0.2) / (2 * kTe)) ** 2, Et, Et + 2)[0]
         for Et in thr[:4])
assert close(Gk, Gw(0.2), rel=1e-6)
e56 = lambda i, j: (math.pi * hb) ** 2 / (2 * m) / q * (i * i / 25e-18 + j * j / 36e-18)
assert close(e56(1, 2), 0.2841, rel=3e-4) and close(e56(2, 1), 0.3531, rel=3e-4)
assert close((e56(2, 1) - e56(1, 2)) * 1e3, 68.9, rel=2e-3) and close((e56(2, 1) - e56(1, 2)) / kTe, 2.67, rel=2e-3)
# Exercise 6: delta filter heat split.
muS, muD = 0.1, 0.0
for E0, share in ((0.08, 0.8), (0.02, 0.2), (0.05, 0.5), (0.1, 1.0)):
    assert close((E0 - muD) / (muS - muD), share, rel=1e-12)
R['module-33-34'] = dict(thresholds_eV=thr[:6], G_over_G0_mu020=Gw(0.2), G_over_G0_mu040=Gw(0.4),
                         split_5x6_meV=(e56(2, 1) - e56(1, 2)) * 1e3)

# Module 35-37, Exercise 5: drain bias for saturation; rigid barrier versus drain lever arm.
kte = kT / q
assert close(kte * math.log(10) * 1e3, 59.5, rel=1e-3) and close(kte * math.log(100) * 1e3, 119.1, rel=1e-3)
assert close(math.exp(-0.2 / kte), 4.37e-4, rel=2e-3)
Isat = 10e-6
g_rigid = Isat / kte * math.exp(-0.2 / kte)
g_dibl = Isat * 0.05 / kte
gm = Isat * 0.55 / kte
assert close(g_rigid * 1e9, 169, rel=3e-3) and close(1 / g_rigid / 1e6, 5.92, rel=2e-3)
assert close(g_dibl * 1e6, 19.34, rel=3e-4) and close(1 / g_dibl / 1e3, 51.7, rel=2e-3)
assert close(gm * 1e6, 212.7, rel=3e-4) and close(gm / g_rigid, 1260, rel=2e-3) and close(gm / g_dibl, 11.0, rel=1e-9)
# Exercise 6: nondegenerate error in the running barrier model (mu_S = 0, W = 1 um, 0.2 m_e).
m = 0.2 * me
C = 1e-6 * math.sqrt(2 * m) / (math.pi * hb)
Istar = 2 * q / h * C * kT ** 1.5 * math.sqrt(math.pi) / 2
assert close(Istar * 1e6, 208.2, rel=3e-4)
nd = {}
for vg in (0.2, 0.3, 0.45, 0.6):
    eta = -(0.30 - 0.55 * vg) / kte
    nd[vg] = dict(eta=eta, ratio=F(0.5, eta) / math.exp(eta), exact_A=Istar * F(0.5, eta),
                  boltzmann_A=Istar * math.exp(eta))
assert close(nd[0.45]['eta'], -2.031, rel=3e-4) and close(nd[0.6]['eta'], 1.160, rel=5e-4)
assert close(1 / nd[0.45]['ratio'] - 1, 0.045, rel=2e-2) and close(1 / nd[0.2]['ratio'] - 1, 0.00023, rel=2e-2)
assert close(1 / nd[0.3]['ratio'] - 1, 0.0019, rel=2e-2)
assert close(nd[0.6]['ratio'], 0.547, rel=2e-3)
assert close(g_dibl / g_rigid, 114.5, rel=1e-3)
assert close(nd[0.45]['exact_A'] * 1e6, 26.13, rel=3e-4) and close(nd[0.45]['boltzmann_A'] * 1e6, 27.32, rel=3e-4)
assert close(nd[0.6]['exact_A'] * 1e6, 363.5, rel=3e-4) and close(nd[0.6]['boltzmann_A'] * 1e6, 664.3, rel=3e-4)
assert close(1 / nd[0.6]['ratio'], 1.83, rel=2e-3)
R['module-35-37'] = dict(g_rigid_S=g_rigid, g_dibl_S=g_dibl, gm_S=gm, I_star_A=Istar, nondegenerate=nd)

# Module 38-40, Exercise 5: gradual-channel saturation versus ballistic injection ceiling.
vinj = math.sqrt(2 * kT / (math.pi * m))
Lx = 0.03 * 0.3 / (2 * vinj)
assert close(vinj, 1.203e5, rel=3e-4) and close(Lx * 1e9, 37.4, rel=2e-3)
assert close(Lx / 1e-6, 0.0374, rel=2e-3) and close(Lx / 20e-9, 1.87, rel=2e-3)
# Exercise 6: capacitor-divider swing and off-current penalty.
aG = 1 / (1 + 0.25 + 0.1)
S1, Sa = kte * math.log(10), kte * math.log(10) / aG
assert close(aG, 0.741, rel=1e-3) and close(Sa * 1e3, 80.4, rel=1e-3) and close(S1 * 1e3, 59.5, rel=1e-3)
assert close(0.3 / S1, 5.04, rel=1e-3) and close(0.3 / Sa, 3.73, rel=1e-3)
assert close(10 ** (0.3 / S1 - 0.3 / Sa), 20.26, rel=2e-4)
assert close((0.3 / S1 - 0.3 / Sa) * Sa * 1e3, 105.0, rel=1e-3)
assert close(kB * 360 / q * math.log(10) / aG * 1e3, 96.4, rel=1e-3)
R['module-38-40'] = dict(v_inj=vinj, crossover_length_nm=Lx * 1e9, alpha_G=aG, swing_mV=Sa * 1e3,
                         off_current_ratio=10 ** (0.3 / S1 - 0.3 / Sa))

# Module 41-43, Exercises 4-6: gm/I and charging; transit time; smooth velocity law.
Cox = 3.9 * eps0 / 2e-9
mu_n, Vov, Wd, vsat = 0.03, 0.5, 1e-6, 1e5
Isq = lambda Lc: Wd / (2 * Lc) * mu_n * Cox * Vov ** 2
assert close(Cox, 0.01727, rel=3e-4) and close(Isq(1e-6) * 1e6, 64.75, rel=2e-4)
assert close(math.log(10) / 0.070, 32.9, rel=1e-3) and 2 / Vov == 4.0
assert close(32.894 * 10e-9 * 1e6, 0.329, rel=1e-3) and close(4 * Isq(1e-6) * 1e6, 259.0, rel=1e-3)
assert close(math.log(10) / 0.070 / 4, 8.22, rel=1e-3)
assert close(1e-15 * 0.5 / 10e-9 * 1e9, 50.0, rel=1e-9) and close(1e-15 * 0.5 / Isq(1e-6) * 1e12, 7.72, rel=1e-3)
assert close((1e-15 * 0.5 / 10e-9) / (1e-15 * 0.5 / Isq(1e-6)), 6475, rel=1e-3)
t_tr = 4 / 3 * 1e-12 / (mu_n * Vov)
t_q = (2 / 3) * Wd * Cox * Vov * 1e-6 / Isq(1e-6)
xg = np.linspace(0, 1e-6, 200001)[:-1]
t_num = integrate.trapezoid(1 / (mu_n * Vov / (2e-6 * np.sqrt(1 - xg / 1e-6))), xg)
assert close(t_tr * 1e12, 88.9, rel=1e-3) and close(t_q, t_tr, rel=1e-12) and close(t_num, t_tr, rel=1e-4)
assert close(mu_n * Vov / 2e-6, 7500, rel=1e-12)
Ecrit = vsat / mu_n
dist = (Vov / (2e-6 * Ecrit)) ** 2 * 1e-6
assert close(Ecrit, 3.333e6, rel=2e-4) and close(dist * 1e9, 5.6, rel=1e-2)
smooth = {}
for Lc in (1e-6, 100e-9):
    a = Lc * vsat / mu_n
    Vs = a * (-1 + math.sqrt(1 + 2 * Vov / a))
    Ism = Wd * mu_n * Cox * (Vov * Vs - Vs * Vs / 2) / (Lc + mu_n * Vs / vsat)
    grid = np.linspace(0, Vov, 50001)
    Igrid = Wd * mu_n * Cox * (Vov * grid - grid ** 2 / 2) / (Lc + mu_n * grid / vsat)
    assert abs(grid[np.argmax(Igrid)] - Vs) < 2e-5
    smooth[Lc] = dict(V_sat=Vs, I=Ism, ratio=Ism / Isq(Lc))
assert close(smooth[1e-6]['V_sat'], 0.4673, rel=2e-4) and close(smooth[1e-6]['I'] * 1e6, 56.54, rel=2e-4)
assert close(smooth[1e-6]['ratio'], 0.873, rel=1e-3)
assert close(smooth[100e-9]['V_sat'], 1 / 3, rel=1e-9) and close(smooth[100e-9]['I'] * 1e6, 287.8, rel=2e-4)
assert close(smooth[100e-9]['ratio'], 4 / 9, rel=1e-9) and close(Isq(100e-9) * 1e6, 647.5, rel=2e-4)
assert close(Wd * Cox * Vov * vsat * 1e6, 863.3, rel=2e-4)
assert close(mu_n * Vov / (2 * 50e-9), 1.5e5, rel=1e-12) and close(1 - dist / 1e-6, 0.994, rel=1e-3)
assert close(smooth[100e-9]['I'] / smooth[1e-6]['I'], 5.09, rel=1e-3)
R['module-41-43'] = dict(Cox=Cox, transit_ps=t_tr * 1e12, saturating_region_nm=dist * 1e9,
                         smooth_velocity={str(k): v for k, v in smooth.items()})

# Module 44-49, Exercises 4-6 (m = 0.2 m_e, one valley, 300 K).
m = 0.2 * me
v0 = math.sqrt(2 * kT / (math.pi * m))
N2D = m * kT / (math.pi * hb ** 2)
inj = {}
for eta in (-3, 0, 2, 5, 10):
    r = F(0.5, eta) / F(0, eta)
    vF = math.sqrt(2 * eta * kT / m) if eta > 0 else None
    inj[eta] = dict(ratio=r, v_plus=v0 * r, n_s=N2D * F(0, eta),
                    zeroT=4 * vF / (3 * math.pi) if vF else None)
assert close(N2D, 2.160e16, rel=3e-4)
assert close(inj[-3]['v_plus'], 1.212e5, rel=5e-4) and close(inj[0]['v_plus'], 1.328e5, rel=5e-4)
assert close(inj[2]['v_plus'], 1.597e5, rel=5e-4) and close(inj[5]['v_plus'], 2.125e5, rel=5e-4)
assert close(inj[10]['v_plus'], 2.897e5, rel=5e-4)
assert close(inj[-3]['n_s'], 1.049e15, rel=5e-4) and close(inj[0]['n_s'], 1.497e16, rel=5e-4)
assert close(inj[2]['n_s'], 4.594e16, rel=5e-4) and close(inj[5]['n_s'], 1.081e17, rel=5e-4)
assert close(inj[10]['n_s'], 2.160e17, rel=5e-4)
assert close(inj[2]['zeroT'], 1.280e5, rel=5e-4) and close(inj[5]['zeroT'], 2.024e5, rel=5e-4)
assert close(inj[10]['zeroT'], 2.862e5, rel=5e-4)
assert close(inj[10]['v_plus'] / inj[10]['zeroT'] - 1, 0.012, rel=5e-2)
# 2026-11-30 separate review: wording now prints these two percentages directly.
assert close(inj[-3]['ratio'] - 1, 0.0071, rel=1e-2) and close(1 - inj[10]['zeroT'] / inj[10]['v_plus'], 0.012, rel=3e-2)
drain = {}
for u in (2, 4, 8, 12):
    drain[u] = dict(V=u * kte, degenerate=F(0.5, 5 - u) / F(0.5, 5), nondegenerate=F(0.5, -3 - u) / F(0.5, -3))
assert close(drain[2]['degenerate'], 0.507, rel=2e-3) and close(drain[4]['degenerate'], 0.178, rel=3e-3)
assert close(drain[8]['degenerate'], 0.0055, rel=1e-2) and close(drain[12]['degenerate'], 1.03e-4, rel=5e-3)
assert close(drain[2]['nondegenerate'], 0.137, rel=3e-3) and close(drain[4]['nondegenerate'], 0.0186, rel=3e-3)
assert close(drain[8]['nondegenerate'], 3.4e-4, rel=1e-2)
assert close(drain[4]['V'] * 1e3, 103.4, rel=5e-4) and close(drain[8]['V'] * 1e3, 206.8, rel=5e-4)
assert close(drain[12]['V'] * 1e3, 310.2, rel=5e-4)
I1 = 2 * q * kT / h * math.log1p(math.exp(2.0))
n1 = math.sqrt(2 * m * kT) / (2 * math.sqrt(math.pi) * hb) * Fm1h(2.0)
v1 = v0 * math.log1p(math.exp(2.0)) / Fm1h(2.0)
assert close(I1 * 1e6, 4.260, rel=3e-4) and close(2 * q * 2 * kT / h * 1e6, 4.006, rel=3e-4)
assert close(1 / (1 + math.exp(-2.0)), 0.881, rel=1e-3) and close(math.log1p(math.exp(2.0)), 2.127, rel=3e-4)
assert close(n1 * 1e-9, 0.1522, rel=5e-4) and close(v1, 1.747e5, rel=5e-4) and close(q * n1 * v1, I1, rel=1e-9)
assert close(Fm1h(2.0), 1.464, rel=5e-4)
R['module-44-49'] = dict(v0=v0, N2D=N2D, injection={str(k): v for k, v in inj.items()},
                         drain_fraction={str(k): v for k, v in drain.items()},
                         wire=dict(I_uA=I1 * 1e6, n1_per_nm=n1 * 1e-9, v_net=v1))

# Module 50-53, Exercises 4-6 (N_A = 1e23 m^-3, n_i = 1e16 m^-3, 300 K, eps_s = 11.7, 2 nm oxide).
vt = kT / q
es, NA, ni = 11.7 * eps0, 1e23, 1e16
pB = (NA + math.sqrt(NA ** 2 + 4 * ni ** 2)) / 2
nB = ni ** 2 / pB
phiB = vt * math.log(pB / ni)
Wmax = math.sqrt(2 * es * 2 * phiB / (q * NA))
QD = q * NA * Wmax
VTH = 2 * phiB + QD / Cox
CD = es / Wmax
mbody = 1 + CD / Cox
assert close(phiB, 0.4167, rel=2e-4) and close(Wmax * 1e9, 103.8, rel=3e-4)
assert close(QD, 1.663e-3, rel=3e-4) and close(VTH, 0.9297, rel=1e-4)
lab = json.loads(Path(__file__).resolve().parents[1].joinpath('mos-electrostatics-checks.json').read_text('utf-8'))
assert close(VTH, lab['threshold_approx_V'], rel=1e-9) and close(phiB, lab['phiB_V'], rel=1e-9)
assert close(CD, 9.98e-4, rel=3e-4) and close(mbody, 1.058, rel=3e-4)
assert close(mbody * vt * math.log(10) * 1e3, 63.0, rel=1e-3) and close(QD / Cox, 0.0963, rel=1e-3)
Fu = lambda u: pB * (math.exp(-u) + u - 1) + nB * (math.exp(u) - u - 1)
Qs = lambda psi: math.sqrt(2 * es * kT * Fu(psi / vt))
assert close(Qs(2 * phiB), math.sqrt(2 * q * es * NA * 2 * phiB), rel=1e-9)
assert close(Fu(2 * phiB / vt), (pB - nB) * 2 * phiB / vt, rel=1e-9)
inv = {}
for extra in (0, 3, 6):
    psi = 2 * phiB + extra * vt
    Qinv = Qs(psi) - math.sqrt(2 * q * es * NA * (psi - vt))
    inv[extra] = dict(psi=psi, Qs=Qs(psi), Qinv=Qinv, n_cm2=Qinv / q * 1e-4, VG=psi + Qs(psi) / Cox)
assert close(inv[0]['Qinv'], 2.60e-5, rel=2e-3) and close(inv[0]['n_cm2'], 1.62e10, rel=2e-3)
assert close(inv[3]['Qinv'], 4.45e-4, rel=2e-3) and close(inv[3]['n_cm2'], 2.78e11, rel=2e-3)
assert close(inv[6]['Qinv'], 4.36e-3, rel=2e-3) and close(inv[6]['n_cm2'], 2.72e12, rel=2e-3)
assert close(inv[3]['VG'], 1.036, rel=5e-4) and close(inv[6]['VG'], 1.345, rel=5e-4)
assert close(inv[6]['psi'] - inv[0]['psi'], 0.155, rel=1e-3) and close(inv[6]['VG'] - inv[0]['VG'], 0.415, rel=1e-3)
assert close(inv[3]['Qinv'] / inv[0]['Qinv'], 17.1, rel=2e-3) and close(inv[6]['Qinv'] / inv[3]['Qinv'], 9.80, rel=2e-3)
# Exercise 6: strip decay and body-thickness design.
assert close(10 / math.pi, 3.18, rel=2e-3) and close(math.exp(-2 * math.pi), 1.87e-3, rel=2e-3)
tmax = math.pi * 20 / (2 * math.log(100))
assert close(tmax, 6.82, rel=1e-3)
ratio = math.sinh(math.pi * 10 / tmax) / math.sinh(math.pi * 20 / tmax)
assert close(ratio, 0.0100, rel=1e-3)
assert close(math.sinh(math.pi * 10 / 10) / math.sinh(math.pi * 20 / 10), 0.0431, rel=1e-3)
assert close(math.exp(3), 20.1, rel=2e-3) and close(math.exp(1.5), 4.48, rel=1e-3)
assert math.exp(1.5) < inv[6]['Qinv'] / inv[3]['Qinv'] < inv[3]['Qinv'] / inv[0]['Qinv'] < math.exp(3)
R['module-50-53'] = dict(phiB=phiB, Wmax_nm=Wmax * 1e9, VTH=VTH, m=mbody, inversion={str(k): v for k, v in inv.items()},
                         t_max_nm=tmax)

# Module 54-56, Exercises 4-6.
a_n = -special.ai_zeros(3)[0]
Ftri = 1e8
airy = {mr: [an * (hb ** 2 / (2 * mr * me)) ** (1 / 3) * (q * Ftri) ** (2 / 3) / q * 1e3 for an in a_n]
        for mr in (0.9, 0.19)}
ell = {mr: (hb ** 2 / (2 * mr * me * q * Ftri)) ** (1 / 3) * 1e9 for mr in (0.9, 0.19)}
assert close(a_n[0], 2.3381, rel=2e-5)
assert close(airy[0.9][0], 175.6, rel=3e-4) and close(airy[0.9][1], 306.9, rel=3e-4)
assert close(airy[0.19][0], 294.8, rel=3e-4)
assert close(airy[0.19][0] - airy[0.9][0], 119.3, rel=5e-4) and close((airy[0.19][0] - airy[0.9][0]) / (kte * 1e3), 4.61, rel=1e-3)
assert airy[0.9][1] > airy[0.19][0]
assert close(ell[0.9], 0.751, rel=1e-3) and close(ell[0.19], 1.261, rel=1e-3)
box = {mr: (math.pi * hb / 5e-9) ** 2 / (2 * mr * me) / q * 1e3 for mr in (0.9, 0.19)}
assert close(box[0.19] - box[0.9], 62.45, rel=3e-4) and close(box[0.9], 16.71, rel=3e-4) and close(box[0.19], 79.16, rel=3e-4)
assert close(box[0.9] * 4, 66.85, rel=3e-4)
lam_g = lambda ts, tox: math.sqrt(es * ts / (2 * 3.9 * eps0 / tox))
assert close(lam_g(5e-9, 1e-9) * 1e9, 2.74, rel=1e-3) and close(3 * lam_g(5e-9, 1e-9) * 1e9, 8.22, rel=1e-3)
assert close(lam_g(10e-9, 2e-9) * 1e9, 5.48, rel=1e-3) and close(3 * lam_g(10e-9, 2e-9) * 1e9, 16.4, rel=2e-3)
assert close(lam_g(5e-9, 1e-9), math.sqrt(1.5 * 5e-9 * 1e-9), rel=1e-9)
assert close(5 / math.pi, 1.59, rel=2e-3)
# 2026-11-30 separate review: oxide thickness where sqrt(1.5 t_s t_ox) equals t_s/pi for t_s = 5 nm.
assert close((5 / math.pi) ** 2 / (1.5 * 5), 0.34, rel=1e-2)
therm = {}
for xc in (-2, 0, 2, 5):
    fx = 1 / (1 + math.exp(xc))
    Ax = xc * fx + math.log1p(math.exp(-xc))
    Aq = integrate.quad(lambda x: x / (4 * math.cosh(x / 2) ** 2), xc, 60)[0]
    assert close(Ax, Aq, rel=1e-8)
    therm[xc] = dict(f=fx, A=Ax, ratio=Ax / fx, uV_per_K=Ax / fx * kB / q * 1e6)
assert close(therm[2]['f'], 0.1192, rel=3e-4) and close(therm[2]['A'], 0.3653, rel=3e-4)
assert close(therm[2]['ratio'], 3.065, rel=3e-4) and close(therm[2]['uV_per_K'], 264, rel=2e-3)
assert close(therm[0]['ratio'], 2 * math.log(2), rel=1e-12) and close(therm[0]['uV_per_K'], 119.5, rel=5e-4)
assert close(therm[5]['uV_per_K'], 517, rel=1e-3) and close(therm[-2]['uV_per_K'], 35.7, rel=2e-3)
R['module-54-56'] = dict(airy_meV={str(k): v for k, v in airy.items()}, ell_nm={str(k): v for k, v in ell.items()},
                         lambda_geom_nm=dict(ts5_tox1=lam_g(5e-9, 1e-9) * 1e9, ts10_tox2=lam_g(10e-9, 2e-9) * 1e9),
                         thermal_forcing={str(k): v for k, v in therm.items()})

# Module 57-58, Exercises 4-6.
wker = lambda x: 1 / (4 * math.cosh(x / 2) ** 2)
step = {}
for xc in (0, 2):
    mj = [integrate.quad(lambda x: x ** j * wker(x), xc, 80)[0] for j in range(3)]
    Gs = G0 * mj[0]
    Ss = -kB / q * mj[1] / mj[0]
    Lor = mj[2] / mj[0] - (mj[1] / mj[0]) ** 2
    step[xc] = dict(m=mj, G=Gs, S=Ss, lorenz=Lor, kappa=Gs * 300 * Lor * (kB / q) ** 2,
                    ZT=mj[1] ** 2 / (mj[0] * mj[2] - mj[1] ** 2))
assert close(step[0]['m'][1], math.log(2), rel=1e-9) and close(step[0]['m'][2], math.pi ** 2 / 6, rel=1e-9)
assert close(step[2]['m'][0], 0.1192, rel=5e-4) and close(step[2]['m'][1], 0.3653, rel=5e-4) and close(step[2]['m'][2], 1.2465, rel=5e-4)
assert close(step[0]['S'] * 1e6, -119.5, rel=5e-4) and close(step[2]['S'] * 1e6, -264.1, rel=5e-4)
assert close(step[0]['lorenz'], 1.368, rel=5e-4) and close(step[2]['lorenz'], 1.064, rel=5e-4)
assert close(math.pi ** 2 / 3, 3.290, rel=2e-4)
assert close(step[0]['lorenz'] / (math.pi ** 2 / 3), 0.416, rel=1e-3) and close(step[2]['lorenz'] / (math.pi ** 2 / 3), 0.324, rel=2e-3)
assert close(step[0]['G'] * 1e6, 38.74, rel=2e-4) and close(step[2]['G'] * 1e6, 9.236, rel=2e-4)
assert close(step[0]['kappa'] * 1e12, 118.1, rel=5e-4) and close(step[2]['kappa'] * 1e12, 21.90, rel=5e-4)
assert close(step[0]['ZT'], 1.405, rel=1e-3) and close(step[2]['ZT'], 8.83, rel=1e-3)
m0f, m1f, m2f = 0.214097, 0.463124, 1.368514
Gf, Sf, kef = 16.5885e-6, 186.405e-6, 63.2973e-12
ZTel = m1f ** 2 / (m0f * m2f - m1f ** 2)
assert close(ZTel, 2.732, rel=5e-4) and close(Sf ** 2 * Gf * 300 / kef, ZTel, rel=1e-4)
assert close(Sf ** 2 * Gf * 300 / (kef + 50e-12), 1.526, rel=5e-4) and close(Sf ** 2 * Gf * 300 / (kef + 200e-12), 0.657, rel=1e-3)
assert close(Gf * Sf ** 2 / 4 * 1e12, 0.144, rel=1e-3)
# 2026-11-30 separate review: leak ratio and fractional ZT reductions printed in the solution.
assert close(50e-12 / kef, 0.79, rel=1e-2)
assert close(1 - Sf ** 2 * Gf * 300 / (kef + 50e-12) / ZTel, 0.44, rel=1e-2)
assert close(1 - Sf ** 2 * Gf * 300 / (kef + 200e-12) / ZTel, 0.76, rel=1e-2)
Pi_f = 55.9216e-3
assert close(Gf * 1e-3 * 1e9, 16.59, rel=5e-4) and close(Pi_f * Gf * 1e-3 * 1e9, 0.928, rel=1e-3)
assert close(Gf * 1e-6 * 1e12, 16.59, rel=5e-4) and close(Pi_f / 1e-3, 55.9, rel=1e-3)
assert close(Pi_f ** 2 * Gf / 2 * 1e9, 25.9, rel=2e-3) and close(Pi_f / kte, 2.16, rel=2e-3)
assert close(Sf * 300 * 1e3, Pi_f * 1e3, rel=1e-5)
assert close((math.pi ** 2 / 3) / step[0]['lorenz'], 2.4, rel=2e-2) and close((math.pi ** 2 / 3) / step[2]['lorenz'], 3.1, rel=2e-2)
assert close(step[0]['G'] / step[2]['G'], 4.2, rel=1e-2)
R['module-57-58'] = dict(step={str(k): v for k, v in step.items()}, filter_ZT=ZTel, Pmax_pW=Gf * Sf ** 2 / 4 * 1e12,
                         peltier_vs_joule=dict(I_nA=Gf * 1e-3 * 1e9, peltier_nW=Pi_f * Gf * 1e-3 * 1e9,
                                               joule_pW=Gf * 1e-6 * 1e12, Qmax_nW=Pi_f ** 2 * Gf / 2 * 1e9))

# Module 58-60, Exercises 4-6.
def onsets(eta, D_up=0.1, D_dn=0.2):
    pos = dict(LUMO=D_up / eta, HOMO=D_dn / (1 - eta))
    neg = dict(LUMO=D_up / (1 - eta), HOMO=D_dn / eta)
    return pos, neg


pos, neg = onsets(1 / (1 + 3))
assert close(pos['LUMO'], 0.4, rel=1e-12) and close(pos['HOMO'], 0.2667, rel=2e-4)
assert close(neg['LUMO'], 0.1333, rel=3e-4) and close(neg['HOMO'], 0.8, rel=1e-12)
pos5, neg5 = onsets(0.5)
assert min(pos5.values()) == min(neg5.values()) == 0.2
# brute-force check of the positive-bias HOMO/LUMO window conditions
for V in np.linspace(0.001, 1.0, 1000):
    eta = 0.25
    levels = (0.1 - eta * V, -0.2 - eta * V)  # relative to mu_S = 0; mu_D = -V
    inside = [(-V) < e < 0 for e in levels]
    assert inside[0] == (V > pos['LUMO']) and inside[1] == (V > pos['HOMO'])
    levels_n = (0.1 + eta * V, -0.2 + eta * V)  # V_DS = -V, mu_D = +V
    inside_n = [0 < e < V for e in levels_n]
    assert inside_n[0] == (V > neg['LUMO']) and inside_n[1] == (V > neg['HOMO'])
rS, rD = 1e-3 * q / hb, 0.25e-3 * q / hb
I_free = 2 * q * rS * rD / (rS + rD)
I_block = 2 * q * rS * rD / (2 * rS + rD)
T_int = 1e-3 * q * integrate.quad(lambda e: 1.0 * 0.25 / (e ** 2 + 1.25 ** 2 / 4), -np.inf, np.inf)[0]  # e in meV
assert close(2 * q / h * T_int, I_free, rel=1e-8)
assert close(rS, 1.519e12, rel=3e-4) and close(rD, 3.798e11, rel=3e-4)
assert close(I_free * 1e9, 97.37, rel=2e-4) and close(I_block * 1e9, 54.09, rel=2e-4)
assert close(1 / (rS + rD) * 1e12, 0.527, rel=1e-3) and close(I_block / I_free, 0.556, rel=1e-3)
# master-equation check of the blockade current: states 0, up, down
Mq = np.array([[-2 * rS, rD, rD], [rS, -rD, 0], [rS, 0, -rD]])
Pss = np.linalg.svd(Mq)[2][-1]
Pss = Pss / Pss.sum()
assert close(q * rD * (Pss[1] + Pss[2]), I_block, rel=1e-10)
dimer = {}
for dv in (1.0, 2.0):
    Hs = np.array([[4 + dv, 0, -math.sqrt(2)], [0, 4 - dv, -math.sqrt(2)], [-math.sqrt(2), -math.sqrt(2), 0]])
    wv, vv = np.linalg.eigh(Hs)
    c = vv[:, 0]
    nL = 2 * c[0] ** 2 + c[2] ** 2
    y = 1 - nL
    dvs = 2 * y / math.sqrt(1 - y * y)
    assert close(1 - dvs / math.sqrt(dvs ** 2 + 4), nL, rel=1e-12)
    dimer[dv] = dict(E0=wv[0], nL=nL, dv_s=dvs, ks_gap=math.sqrt(dvs ** 2 + 4), singlet_gap=wv[1] - wv[0],
                     triplet_gap=0 - wv[0], nL_noninteracting=1 - dv / math.sqrt(dv * dv + 4))
assert close(dimer[1.0]['nL'], 0.9363, rel=2e-4) and close(dimer[1.0]['dv_s'], 0.1277, rel=5e-4)
assert close(dimer[1.0]['nL_noninteracting'], 0.5528, rel=2e-4) and close(dimer[1.0]['E0'], -0.8595, rel=2e-4)
assert close(dimer[1.0]['ks_gap'], 2.004, rel=2e-4) and close(dimer[1.0]['singlet_gap'], 4.285, rel=2e-4)
assert close(dimer[1.0]['triplet_gap'], 0.8595, rel=2e-4)
assert close(dimer[2.0]['nL'], 0.8529, rel=2e-4) and close(dimer[2.0]['dv_s'], 0.2974, rel=3e-4)
assert close(dimer[1.0]['dv_s'] / 1.0, 0.128, rel=3e-3)
# Hellmann-Feynman check at dv = 1
def E0(dv):
    Hs = np.array([[4 + dv, 0, -math.sqrt(2)], [0, 4 - dv, -math.sqrt(2)], [-math.sqrt(2), -math.sqrt(2), 0]])
    return np.linalg.eigvalsh(Hs)[0]
assert close((E0(1 + 1e-5) - E0(1 - 1e-5)) / 2e-5, dimer[1.0]['nL'] - 1, rel=1e-6)
R['module-58-60'] = dict(onsets_eta025=dict(positive=pos, negative=neg), I_free_nA=I_free * 1e9,
                         I_blockade_nA=I_block * 1e9, dimer={str(k): v for k, v in dimer.items()})


print(json.dumps(R, indent=2, default=float))
Path(__file__).resolve().parents[1].joinpath('exercise-checks.json').write_text(
    json.dumps(R, indent=2, default=float) + '\n', encoding='utf-8')
