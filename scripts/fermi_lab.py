"""Exact finite-system enumeration versus a matched grand-canonical mean.

The six 1–6 eV orbitals and eight electrons reproduce the lecture's explicit
toy system. Spin orbitals are enumerated exactly; no room-temperature label
is assigned to its imposed 24 eV total energy. Independent quadrature checks
thermal response normalization and an analytic 2D particle-density integral.
"""
import itertools
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
KB = 8.617333262145e-5  # eV/K
energies = np.arange(1, 7, dtype=float)
spin_energies = np.repeat(energies, 2)
microstates = []
for indices in itertools.combinations(range(12), 8):
    if sum(spin_energies[list(indices)]) == 24:
        occupation = np.zeros(12)
        occupation[list(indices)] = 1
        microstates.append(occupation)
states = np.array(microstates)
assert np.all(states.sum(axis=1) == 8)
assert np.all(states @ spin_energies == 24)
exact = states.mean(axis=0).reshape(6, 2).mean(axis=1)
macro = {}
for state in states:
    key = tuple(int(x) for x in state.reshape(6, 2).sum(axis=1))
    macro[key] = macro.get(key, 0) + 1
assert macro[(2, 2, 1, 1, 1, 1)] == 16

# Fit only the two ensemble means, not each occupation independently.
lam, beta = 3., .6
for _ in range(20):
    f = 1 / (1 + np.exp(beta * energies - lam))
    variance = f * (1 - f)
    residual = np.array([2 * f.sum() - 8,
                         2 * np.dot(energies, f) - 24])
    jacobian = 2 * np.array([[variance.sum(), -np.dot(energies, variance)],
                            [np.dot(energies, variance),
                             -np.dot(energies**2, variance)]])
    correction = np.linalg.solve(jacobian, residual)
    lam, beta = np.array([lam, beta]) - correction
assert np.max(np.abs(residual)) < 1e-10
assert beta > 0

temperature = 300.
kt = KB * temperature
axis = np.linspace(-20 * kt, 20 * kt, 20001)
fermi = 1 / (1 + np.exp(axis / kt))
kernel = fermi * (1 - fermi) / kt
assert abs(np.trapezoid(kernel, axis) - 1) < 1e-8
density_axis = np.linspace(0, 2, 40001)
occupation = 1 / (1 + np.exp((density_axis - .05) / kt))
quadrature = float(np.trapezoid(occupation, density_axis))
analytic = kt * np.logaddexp(0, .05 / kt)
assert abs(quadrature - analytic) < 1e-8
out = dict(microstate_count=len(microstates), macrostate_count=len(macro),
           microcanonical_per_spin_occupations=exact.tolist(),
           grand_canonical_matched_occupations=f.tolist(),
           matched_beta_per_eV=beta, matched_mu_eV=lam / beta,
           matched_kT_eV=1 / beta, macrostate_example_weight=16,
           kT_300K_eV=kt, thermal_10_90_width_eV=2 * math.log(9) * kt,
           integrated_response_kernel=float(np.trapezoid(kernel, axis)),
           fermi_2D_occupation_integral_eV=analytic,
           independent_quadrature_eV=quadrature,
           all_checks_passed=True)
(ROOT / 'fermi-checks.json').write_text(json.dumps(out, indent=2), 'utf-8')

plt.rcParams.update({'text.color': '#e3e7eb', 'axes.labelcolor': '#e3e7eb',
                     'xtick.color': '#abb8c6', 'ytick.color': '#abb8c6',
                     'axes.edgecolor': '#abb8c6', 'font.size': 11,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(2, 1, figsize=(8, 7), facecolor='#192029')
for ax in axes:
    ax.set_facecolor('#192029')
x = np.linspace(-.2, .2, 501)
for t, color in [(100, '#b5be8c'), (300, '#8acbd1'), (600, '#e8bb82')]:
    axes[0].plot(x, 1 / (1 + np.exp(x / (KB * t))),
                 label=f'{t} K, fixed chemical potential', color=color)
axes[0].set(xlabel='Energy minus chemical potential (eV)',
            ylabel='Occupation per complete spin state', ylim=(-.03, 1.03))
axes[0].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
axes[1].plot(energies, exact, 'o-', color='#8acbd1',
             label='Exact fixed N = 8, total E = 24 eV')
axes[1].plot(energies, f, 's--', color='#e8bb82',
             label='Fermi occupations matched to mean N and E')
axes[1].set(xlabel='Toy orbital energy (eV)', ylabel='Mean occupation per spin',
            ylim=(-.03, 1.03))
axes[1].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
fig.tight_layout(pad=2)
fig.savefig(ROOT / 'assets/fermi-occupations.svg', facecolor=fig.get_facecolor())
print(json.dumps(out, indent=2))
