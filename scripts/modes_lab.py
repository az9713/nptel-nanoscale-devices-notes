"""Test mode counting, angular measures and transverse eigenvalue thresholds.

Inputs: mass 0.2 me, a 20 nm hard-wall transverse interval, one valley, two
spin states in the separate conductance prefactor. Outputs: exact mode counts,
finite-difference eigenvalue checks, angular dwell check, numeric JSON and SVG.
"""
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
Q, H, ME = 1.602176634e-19, 6.62607015e-34, 9.1093837139e-31
HB = H / (2 * math.pi)
MASS = .2 * ME
C = HB**2 / (2 * MASS * Q) * 1e18
W, ENERGY = 20., .1
thresholds = C * (np.arange(1, 30) * math.pi / W)**2
exact_count = int(np.sum(thresholds < ENERGY))
continuum = W / math.pi * math.sqrt(ENERGY / C)
assert 0 <= continuum - exact_count < 1
points = 300
dx = W / (points + 1)
hopping = C / dx**2
matrix = np.diag(np.full(points, 2 * hopping))
matrix += np.diag(np.full(points - 1, -hopping), 1)
matrix += np.diag(np.full(points - 1, -hopping), -1)
numeric = np.linalg.eigvalsh(matrix)
assert int(np.sum(numeric < ENERGY)) == exact_count
assert np.max(np.abs(numeric[:8] / thresholds[:8] - 1)) < .001
theta = np.linspace(-math.pi / 2 + 1e-8, math.pi / 2 - 1e-8, 200001)
state_mean_cosine = np.trapezoid(np.cos(theta), theta) / (theta[-1] - theta[0])
event_dwell_in_L_over_v = np.trapezoid(np.cos(theta) / np.cos(theta), theta) / np.trapezoid(np.cos(theta), theta)
assert abs(state_mean_cosine - 2 / math.pi) < 1e-8
assert abs(event_dwell_in_L_over_v - math.pi / 2) < 2e-8
wy, wz = 20., 15.
cross_section_modes = sum(C * math.pi**2 * ((ny / wy)**2 + (nz / wz)**2) < ENERGY
                          for ny in range(1, 30) for nz in range(1, 30))
out = dict(mass_fraction=.2, width_nm=W, energy_above_unconfined_edge_eV=ENERGY,
           spin_convention='Orbital mode count excludes spin; current uses 2q/h.',
           first_thresholds_eV=thresholds[:8].tolist(),
           finite_difference_thresholds_eV=numeric[:8].tolist(),
           exact_orbital_modes=exact_count, continuum_orbital_modes=continuum,
           angular_population_mean_cosine=state_mean_cosine,
           injection_weighted_dwell_in_L_over_v=event_dwell_in_L_over_v,
           rectangle_cross_section_nm=[wy, wz],
           rectangle_exact_modes=cross_section_modes,
           rectangle_continuum_modes=wy * wz * ENERGY / (4 * math.pi * C),
           conductance_at_unit_transmission_S=2 * Q**2 / H * exact_count,
           all_checks_passed=True)
(ROOT / 'modes-checks.json').write_text(json.dumps(out, indent=2), 'utf-8')

plt.rcParams.update({'text.color': '#e3e7eb', 'axes.labelcolor': '#e3e7eb',
                     'xtick.color': '#abb8c6', 'ytick.color': '#abb8c6',
                     'axes.edgecolor': '#abb8c6', 'font.size': 11,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(2, 1, figsize=(8, 7), facecolor='#192029')
for ax in axes:
    ax.set_facecolor('#192029')
energy = np.linspace(0, .3, 2001)
counts = np.sum(energy[:, None] > thresholds[None, :], axis=1)
axes[0].plot(energy, counts, label='Exact hard-wall transverse count', color='#8acbd1')
axes[0].plot(energy, W * np.sqrt(energy / C) / math.pi,
             label='Wide-channel continuum count', color='#e8bb82', linestyle='--')
axes[0].set(xlabel='Energy above unconfined edge (eV)', ylabel='Orbital modes; spin excluded')
axes[0].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
epsilon = np.linspace(.01, 4, 1001)
axes[1].plot(epsilon, epsilon**-.5, color='#8acbd1', label='1D DOS / reference DOS')
axes[1].plot(epsilon, epsilon**.5, color='#e8bb82', label='Speed / reference speed')
axes[1].plot(epsilon, np.ones_like(epsilon), color='#b5be8c', label='Their normalized product')
axes[1].set(xlabel='Energy above one subband threshold / reference energy',
            ylabel='Separate dimensionless normalizations', ylim=(0, 4))
axes[1].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
fig.tight_layout(pad=2)
fig.savefig(ROOT / 'assets/modes-counting.svg', facecolor=fig.get_facecolor())
print(json.dumps(out, indent=2))
