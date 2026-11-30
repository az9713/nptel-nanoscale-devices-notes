"""Lecture 1 check: free-flight statistics and scaling arithmetic.

Model: independent scattering events at a constant rate 1/lambda per traveled
distance (the chapter's teaching model). No input. Writes scaling-checks.json.
Standard library only; the Monte Carlo uses a fixed seed.
"""
import json
import math
import random
from pathlib import Path

LAM = 100.0  # nm, the chapter's illustrative mean free path
rng = random.Random(20261130)
N = 400_000


def survival_mc(lengths, rates):
    """Fraction of seeded trajectories with no event over each length.

    Each mechanism draws its own exponential first-event distance; the first
    event of any mechanism ends the zero-scattering history.
    """
    first = [min(rng.expovariate(r) for r in rates) for _ in range(N)]
    return {L: sum(x > L for x in first) / N for L in lengths}, first


# 1. Monte Carlo survival against exp(-L/lambda).
lengths = [10.0, LAM * math.log(2), 300.0]
mc, flights = survival_mc(lengths, [1 / LAM])
survival = []
for L in lengths:
    exact = math.exp(-L / LAM)
    se = math.sqrt(exact * (1 - exact) / N)
    assert abs(mc[L] - exact) < 5 * se, (L, mc[L], exact)
    survival.append(dict(L_nm=L, monte_carlo=mc[L], closed_form=exact,
                         standard_error=se))
mean_flight = sum(flights) / N
assert abs(mean_flight - LAM) < 5 * LAM / math.sqrt(N)

# 2. RK4 integration of dP/dx = -P/lambda against the closed form.
def rk4(L, steps=2000):
    p, dx = 1.0, L / steps
    f = lambda y: -y / LAM
    for _ in range(steps):
        k1 = f(p); k2 = f(p + dx * k1 / 2); k3 = f(p + dx * k2 / 2); k4 = f(p + dx * k3)
        p += dx * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return p


ode = {L: rk4(L) for L in (10.0, 1000.0)}
assert abs(ode[10.0] - math.exp(-0.1)) < 1e-12
assert abs(ode[1000.0] / math.exp(-10) - 1) < 1e-9

# 3. Two independent mechanisms (Exercise 6): rates add.
lam1, lam2, L = 100.0, 50.0, 10.0
lam_c = 1 / (1 / lam1 + 1 / lam2)
mc2, flights2 = survival_mc([L], [1 / lam1, 1 / lam2])
p2 = math.exp(-L / lam_c)
assert abs(lam_c - 100 / 3) < 1e-12
assert abs(mc2[L] - p2) < 5 * math.sqrt(p2 * (1 - p2) / N)
assert abs(sum(flights2) / N - lam_c) < 5 * lam_c / math.sqrt(N)
assert abs(p2 - math.exp(-0.1) * math.exp(-0.2)) < 1e-15

# 4. Scaling arithmetic quoted in the chapter and Exercises 1, 3 and 5.
s_double = 1 / math.sqrt(2)
s_four = 1 / math.sqrt(4)
sites = round(10 / 0.1) * round(5 / 0.1) * round(2 / 0.1)
assert abs(s_double - 0.7071) < 1e-4 and s_four == 0.5 and sites == 100_000
growth = {tau: 2 ** (10 / tau) for tau in (1.5, 2.0)}
length_factor = {tau: growth[tau] ** -0.5 for tau in growth}
assert abs(growth[1.5] - 101.594) < 1e-3 and growth[2.0] == 32
assert abs(growth[1.5] / growth[2.0] - 3.1748) < 1e-4
assert abs(length_factor[1.5] - 0.09921) < 1e-5
assert abs(length_factor[2.0] - 0.17678) < 1e-5
years_1000 = 2 * math.log2(1000)
assert abs(years_1000 - 19.93) < 0.01

out = dict(model='Independent constant-rate scattering per distance; fixed-area similarity scaling',
           seed=20261130, samples=N, survival=survival,
           mean_free_flight_nm=dict(monte_carlo=mean_flight, model=LAM),
           rk4_survival=dict(L10=ode[10.0], L1000=ode[1000.0]),
           two_mechanisms=dict(lambda1_nm=lam1, lambda2_nm=lam2,
                               combined_nm=lam_c, P0_10nm=p2,
                               monte_carlo=mc2[L], mean_flight_mc=sum(flights2) / N),
           scaling=dict(s_double=s_double, s_four=s_four, box_sites=sites,
                        ten_year_growth=growth, ten_year_length_factor=length_factor,
                        years_for_1000x_at_2yr=years_1000),
           limits='Teaching model: no backscattering geometry, energy dependence or device transmission; '
                  'similarity scaling assumes fixed area and packing efficiency.')
print(json.dumps(out, indent=2))
Path(__file__).resolve().parents[1].joinpath('scaling-checks.json').write_text(
    json.dumps(out, indent=2) + '\n', encoding='utf-8')
