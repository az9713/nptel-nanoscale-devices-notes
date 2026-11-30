"""Check well quantization and periodic bands using independent discretization.

Inputs are the explicit SI constants and nm/eV teaching geometry below.
Outputs are numeric JSON and a reproducible SVG. No network or user files read.
The model is one scalar noninteracting electron, constant mass, periodic cells.
"""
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
MASS = 9.1093837139e-31
C = HBAR**2 / (2 * MASS * Q) * 1e18  # eV nm^2
A, B, U = 1.0, 0.5, 1.0  # nm, nm, eV
D = A + B


def segment(energy, potential, width):
    k = np.emath.sqrt((energy - potential) / C)
    if abs(k) < 1e-10:
        return np.array([[1., width], [0., 1.]])
    cosine = np.cos(k * width)
    sine = np.sin(k * width)
    return np.array([[cosine, sine / k], [-k * sine, cosine]])


def trace_half(energy):
    matrix = segment(energy, U, B) @ segment(energy, 0, A)
    assert abs(np.linalg.det(matrix) - 1) < 1e-8
    value = np.trace(matrix) / 2
    assert abs(value.imag) < 1e-8
    return float(value.real)


def bisect(function, low, high):
    flo = function(low)
    for _ in range(65):
        mid = (low + high) / 2
        if function(mid) * flo > 0:
            low, flo = mid, function(mid)
        else:
            high = mid
    return (low + high) / 2


grid = np.linspace(0, 3, 6001)
values = np.array([trace_half(e) for e in grid])
edges = []
for target in [-1, 1]:
    shifted = values - target
    for index in range(len(grid) - 1):
        if shifted[index] * shifted[index + 1] < 0:
            root = bisect(lambda e: trace_half(e) - target,
                          grid[index], grid[index + 1])
            edges.append((root, target))
edges.sort()


def finite_difference_lowest(k, points):
    dx = D / points
    x = np.arange(points) * dx
    potential = np.where(x < A - 1e-12, 0., U)
    hopping = C / dx**2
    matrix = np.diag(2 * hopping + potential).astype(complex)
    matrix += np.diag(np.full(points - 1, -hopping), 1)
    matrix += np.diag(np.full(points - 1, -hopping), -1)
    matrix[0, -1] = -hopping * np.exp(-1j * k * D)
    matrix[-1, 0] = -hopping * np.exp(1j * k * D)
    return float(np.linalg.eigvalsh(matrix)[0])


first_pair = edges[:2]
checks = []
for edge, target in first_pair:
    k = math.acos(target) / D
    coarse = finite_difference_lowest(k, 150)
    fine = finite_difference_lowest(k, 300)
    assert abs(fine - edge) < abs(coarse - edge)
    assert abs(fine - edge) < 5e-5
    checks.append(dict(transfer_edge_eV=edge, cosine_target=target,
                       finite_difference_150_eV=coarse,
                       finite_difference_300_eV=fine))

width = 5.0
energies = [C * (n * math.pi / width)**2 for n in [1, 2, 3]]
x = np.linspace(0, 1, 2001)
for n in [1, 2, 3]:
    density = 2 * np.sin(n * math.pi * x)**2
    assert abs(np.trapezoid(density, x) - 1) < 1e-12
result = dict(kinetic_coefficient_eV_nm2=C,
              infinite_well_width_nm=width,
              first_three_infinite_well_energies_eV=energies,
              kp_parameters=dict(well_nm=A, barrier_nm=B, barrier_eV=U),
              edges_below_3eV=edges, independent_checks=checks,
              all_assertions_passed=True)
(ROOT / 'confinement-checks.json').write_text(
    json.dumps(result, indent=2), encoding='utf-8')

plt.rcParams.update({'text.color': '#e3e7eb', 'axes.labelcolor': '#e3e7eb',
                     'xtick.color': '#abb8c6', 'ytick.color': '#abb8c6',
                     'axes.edgecolor': '#abb8c6', 'font.size': 11,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(2, 1, figsize=(8, 7), facecolor='#192029')
for ax in axes:
    ax.set_facecolor('#192029')
for n, color in [(1, '#8acbd1'), (2, '#e8bb82'), (3, '#b5be8c')]:
    axes[0].plot(x, 2 * np.sin(n * math.pi * x)**2,
                 label=f'n = {n}', color=color)
axes[0].set(xlabel='Position / well width',
            ylabel='Well width × probability density',
            title='Normalized hard-wall states: nodes depend on the state')
axes[0].title.set_color('#e3e7eb')
axes[0].legend(facecolor='#192029', labelcolor='#e3e7eb', loc='lower right')
axes[1].plot(grid, values, color='#8acbd1', linewidth=1.3)
axes[1].axhspan(-1, 1, color='#829f72', alpha=.18)
for y in [-1, 1]:
    axes[1].axhline(y, color='#e8bb82', linestyle='--', linewidth=1)
axes[1].set(xlim=(0, 3), ylim=(-2.5, 2.5), xlabel='Energy (eV)',
            ylabel='Half trace F(E)',
            title='Periodic-cell spectrum: propagating states require |F| ≤ 1')
axes[1].title.set_color('#e3e7eb')
fig.tight_layout(pad=2)
fig.savefig(ROOT / 'assets/confinement-bands.svg', facecolor=fig.get_facecolor())
print(json.dumps(result, indent=2))
