"""Count exact periodic-box states against continuum DOS integrals.

Fixed inputs: isotropic parabolic mass 0.2 me, two spin states, 100 nm box,
energy window 0.1 eV. Outputs: checked counts, shape figure, JSON. This models
neither scattering nor nonequilibrium occupation; state counts are capacities.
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
Q = 1.602176634e-19
HBAR = 6.62607015e-34 / (2 * math.pi)
ME = 9.1093837139e-31
C0 = HBAR**2 / (2 * ME * Q) * 1e18
C = C0 / .2
G, L, ENERGY = 2, 100., .1
K = math.sqrt(ENERGY / C)
radius = K * L / (2 * math.pi)
limit = math.ceil(radius)
counts = []
for dimension in [1, 2, 3]:
    integers = itertools.product(range(-limit, limit + 1), repeat=dimension)
    exact = G * sum(sum(n * n for n in state) <= radius**2
                    for state in integers)
    ball_volume = {1: 2, 2: math.pi, 3: 4 * math.pi / 3}[dimension]
    continuum = G * L**dimension / (2 * math.pi)**dimension * ball_volume * K**dimension
    relative = abs(exact / continuum - 1)
    assert relative < .03
    counts.append(dict(dimension=dimension, exact_finite_box_states=exact,
                       continuum_states=continuum, relative_error=relative))

sheet_dos = G / (4 * math.pi * C)
sheet_density = sheet_dos * .05
band_t, period = .1, .5
mass_bottom = C0 / (band_t * period**2)
result = dict(mass_fraction=.2, box_length_nm=L, window_eV=ENERGY,
              spin_degeneracy=G, exact_vs_continuum=counts,
              sheet_dos_per_eV_nm2=sheet_dos,
              sheet_density_mu_minus_edge_50meV_per_cm2=sheet_density * 1e14,
              cosine_band_bottom_mass_in_me=mass_bottom,
              cosine_band_inflection_velocity_ms=2 * band_t * period * Q * 1e-9 / HBAR,
              independent_checks_passed=True)
(ROOT / 'dos-checks.json').write_text(json.dumps(result, indent=2), 'utf-8')

plt.rcParams.update({'text.color': '#e3e7eb', 'axes.labelcolor': '#e3e7eb',
                     'xtick.color': '#abb8c6', 'ytick.color': '#abb8c6',
                     'axes.edgecolor': '#abb8c6', 'font.size': 11,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(2, 1, figsize=(8, 7), facecolor='#192029')
for ax in axes:
    ax.set_facecolor('#192029')
theta = np.linspace(0, math.pi, 501)
axes[0].plot(theta / math.pi, 2 * (1 - np.cos(theta)),
             label='Energy / hopping energy', color='#8acbd1')
axes[0].plot(theta / math.pi, 2 * np.sin(theta),
             label='Slope / (hopping energy × period)', color='#e8bb82')
axes[0].plot(theta / math.pi, np.cos(theta),
             label='Inverse mass / bottom inverse mass', color='#b5be8c')
axes[0].axhline(0, color='#abb8c6', linewidth=.6)
axes[0].set(xlabel='Bloch wave number × period / π',
            ylabel='Separate normalized quantities')
axes[0].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
x = np.linspace(.025, 4, 501)
for y, label, color in [(x**.5, '3D: square root', '#8acbd1'),
                         (np.ones_like(x), '2D: constant', '#e8bb82'),
                         (x**-.5, '1D: inverse square root', '#b5be8c')]:
    axes[1].plot(x, y, label=label, color=color)
axes[1].set(xlabel='Energy above threshold / reference energy',
            ylabel='DOS / its value at reference energy', ylim=(0, 4))
axes[1].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
fig.tight_layout(pad=2)
fig.savefig(ROOT / 'assets/mass-dos.svg', facecolor=fig.get_facecolor())
print(json.dumps(result, indent=2))
