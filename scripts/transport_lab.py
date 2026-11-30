"""Check rate balance against a noninteracting wide-band resonant level.

Inputs: declared energy-independent contact widths, temperatures, level energy
and reservoir chemical potentials. Outputs: state population, conserved current,
Landauer/rate identity, transient refinement and plotted occupancy/current window.
This excludes Coulomb blockade, energy-dependent self-energies and inelasticity.
"""
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
Q, H = 1.602176634e-19, 6.62607015e-34
HEV = H / Q
HBEV = HEV / (2 * math.pi)
KB = 8.617333262145e-5
GS, GD, LEVEL, MU_S, MU_D, TEMP, SPIN = .001, .0003, .05, .08, .02, 300., 2
WIDTH = GS + GD
E = np.linspace(-1, 1, 200001)


def fermi(energy, mu, temperature):
    exponent = np.clip((energy - mu) / (KB * temperature), -700, 700)
    return 1 / (1 + np.exp(exponent))


fs, fd = fermi(E, MU_S, TEMP), fermi(E, MU_D, TEMP)
occupation = (GS * fs + GD * fd) / WIDTH
denominator = (E - LEVEL)**2 + (WIDTH / 2)**2
dos = SPIN * WIDTH / (2 * math.pi * denominator)
transmission = GS * GD / denominator
population = np.trapezoid(dos * occupation, E)
rate_current = Q * np.trapezoid(dos * GS * GD / (HBEV * WIDTH) * (fs - fd), E)
landauer_current = SPIN * Q / HEV * np.trapezoid(transmission * (fs - fd), E)
assert math.isclose(rate_current, landauer_current, rel_tol=1e-12)
assert np.max(np.abs(GS * (fs - occupation) + GD * (fd - occupation))) < 1e-18
assert 0 < population < SPIN
peak = 4 * GS * GD / WIDTH**2
assert peak <= 1
assert math.isclose(float(np.max(transmission)), peak, rel_tol=1e-12)

# Independent RK4 refinement of the analytic master equation, times in ps.
rs, rd, source, drain = 2., .5, .8, .2
final = (rs * source + rd * drain) / (rs + rd)
exact_at_one = final * (1 - math.exp(-(rs + rd)))


def integrate(step):
    value, time = 0., 0.
    for _ in range(round(1 / step)):
        def flow(p):
            return rs * (source - p) + rd * (drain - p)
        a = flow(value)
        b = flow(value + step * a / 2)
        c = flow(value + step * b / 2)
        d = flow(value + step * c)
        value += step * (a + 2 * b + 2 * c + d) / 6
        time += step
    return value


coarse, fine = integrate(.1), integrate(.05)
assert abs(fine - exact_at_one) < abs(coarse - exact_at_one) / 10
out = dict(parameters_eV=dict(Gamma_source=GS, Gamma_drain=GD, level=LEVEL,
                              mu_source=MU_S, mu_drain=MU_D),
           temperature_K=TEMP, spin_degeneracy=SPIN,
           stationary_electron_population=population,
           current_from_rates_A=rate_current,
           current_from_Landauer_A=landauer_current,
           resonance_peak_transmission=peak,
           lifetime_ps=HBEV / WIDTH * 1e12,
           transient_example=dict(r_source_per_ps=rs, r_drain_per_ps=rd,
                                  f_source=source, f_drain=drain,
                                  stationary_occupation=final,
                                  relaxation_ps=1 / (rs + rd),
                                  source_flux_per_ps=rs * (source - final),
                                  exact_occupation_at_1ps=exact_at_one,
                                  rk4_step_01ps=coarse, rk4_step_005ps=fine),
           all_checks_passed=True)
(ROOT / 'transport-checks.json').write_text(json.dumps(out, indent=2), 'utf-8')

plt.rcParams.update({'text.color': '#e3e7eb', 'axes.labelcolor': '#e3e7eb',
                     'xtick.color': '#abb8c6', 'ytick.color': '#abb8c6',
                     'axes.edgecolor': '#abb8c6', 'font.size': 11,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(2, 1, figsize=(8, 7), facecolor='#192029')
for ax in axes:
    ax.set_facecolor('#192029')
axis = np.linspace(0, .1, 2001)
source_cold, drain_cold = fermi(axis, MU_S, 40), fermi(axis, MU_D, 40)
for values, label, color in [(source_cold, 'Source: 40 K', '#8acbd1'),
                              (drain_cold, 'Drain: 40 K', '#e8bb82'),
                              ((GS * source_cold + GD * drain_cold) / WIDTH,
                               'Weighted channel occupation', '#b5be8c')]:
    axes[0].plot(axis, values, label=label, color=color)
axes[0].set(xlabel='Energy (eV)', ylabel='Occupation per complete state')
axes[0].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
short_t = GS * GD / ((axis - LEVEL)**2 + (WIDTH / 2)**2)
axes[1].plot(axis, short_t, label='Transmission', color='#abb8c6')
axes[1].plot(axis, short_t * (fermi(axis, MU_S, TEMP) - fermi(axis, MU_D, TEMP)),
             label='Transmission × occupation difference: 300 K', color='#8acbd1')
axes[1].set(xlabel='Energy (eV)', ylabel='Dimensionless spectral current weight')
axes[1].legend(facecolor='#192029', labelcolor='#e3e7eb', fontsize=9)
fig.tight_layout(pad=2)
fig.savefig(ROOT / 'assets/transport-occupations.svg', facecolor=fig.get_facecolor())
print(json.dumps(out, indent=2))
