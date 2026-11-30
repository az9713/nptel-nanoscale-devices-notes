LECTURES 15–16 · FERMI–DIRAC DISTRIBUTION AND EQUILIBRIUM

# Fermi statistics, charge, and equilibrium

A chemical potential sets occupation probabilities; particle counting and electrostatic consistency decide which chemical potential a material can sustain.

Source spine: [L15: Fermi–Dirac Distribution](https://www.youtube.com/watch?v=cSwaolCZf0M) and [L16: Fermi Function, General Model of Transport](https://www.youtube.com/watch?v=-35gufeLlrM). L16 closes the Fermi-function discussion; the transport model itself starts in L17. Both official caption texts were read in full. The finite-system enumeration, thermodynamic derivation and numerical checks are teaching extensions.

## Eight electrons, six orbitals, and a statistical trap

The recording uses six spatial orbitals with energies 1, 2, 3, 4, 5 and 6 eV, each admitting two opposite spins, and eight electrons. At zero temperature, fill the four lowest orbitals, giving total energy 20 eV. At an imposed total energy of 24 eV several configurations become possible. Does averaging those configurations give an exact Fermi function?

This small example exposes the distinction between a finite isolated system and a state exchanging particles and energy with a reservoir. We will solve the finite counting problem exactly, then derive the reservoir distribution and carry it into semiconductor charge and equilibrium.

## 1. Equilibrium, steady state, and a choice of ensemble [L15 04:40](https://www.youtube.com/watch?v=cSwaolCZf0M&t=280s)

An equilibrium electron population has no net driving imbalance among the connected reservoirs in the model. Microscopic transfers and reverse transfers can continue while balancing. A stationary nonequilibrium state can instead carry a constant current with time-independent average charge. A transient changes that charge, current or another state variable with time. Stability and a relaxation timescale determine whether a voltage change reaches a stationary state; this is an assumption to check rather than a definition of every electronic device.

A statistical ensemble specifies which constraints and probabilities define the state average. A microcanonical ensemble fixes particle number and total energy, assigning equal weights to the accessible microscopic states in its energy shell. A canonical ensemble fixes particle number and temperature while allowing energy exchange. A grand-canonical ensemble fixes temperature and chemical potential while allowing both particle and energy exchange.

A microscopic fermion state specifies occupied complete spin orbitals, each with occupation zero or one. A coarser spatial-orbital occupation can be zero, one or two and suppresses the spin label. Two different spin assignments can therefore belong to the same coarse occupation pattern. Treating all coarse patterns as equally probable would generally produce the wrong ensemble average.

## 2. Solve the lecture's finite counting example [L15 13:22](https://www.youtube.com/watch?v=cSwaolCZf0M&t=802s)

Let $n_j\in\{0,1,2\}$ denote the number of electrons in spatial orbital $j$, whose energy is $j$ eV for $j=1,\ldots,6$. The imposed constraints are $\sum_jn_j=8$ and $\sum_j jn_j=24$. A singly occupied orbital has two spin choices; an empty or doubly occupied orbital has one. Thus a coarse pattern has microscopic multiplicity $\prod_j\binom{2}{n_j}$.

The exact enumeration gives six coarse patterns and 30 complete spin-orbital states:

Occupations at energies 1–6 eVSpin multiplicity(1, 2, 2, 2, 1, 0)4(2, 1, 2, 1, 2, 0)4(2, 1, 2, 2, 0, 1)4(2, 2, 0, 2, 2, 0)1(2, 2, 1, 1, 1, 1)16(2, 2, 2, 0, 0, 2)1

For example, $(2,2,1,1,1,1)$ contains eight electrons with energy $2+4+3+4+5+6=24$ eV. Its four singly occupied orbitals give $2^4=16$ spin assignments. Weighting all 30 microstates equally, the mean occupations per complete spin state at the six energies are approximately $(0.93333,0.86667,0.70000,0.63333,0.50000,0.36667)$.

They are not exactly a grand-canonical Fermi function. A Fermi distribution fitted only to the same mean number and energy gives approximately $(0.91104,0.85038,0.75926,0.63639,0.49271,0.35022)$. The exact fixed constraints correlate occupations in this small system, while the noninteracting grand-canonical distribution factorizes. Ensemble equivalence is a useful large-system result under suitable conditions, not an exact identity for every six-level toy system.

The imposed 24 eV energy should not be labeled a 300 K prediction. At 300 K, $k_BT\approx0.025852$ eV, much smaller than this example's 1 eV orbital spacing. The matched grand-canonical mean for this truncated toy spectrum has $k_BT\approx1.69806$ eV. That parameter describes this artificial six-level calculation; it is not a temperature assigned to an actual semiconductor. This preserves the example's combinatorial purpose without importing an unsupported thermal scale.

## 3. Derive the occupation of one reservoir-coupled state [L15 10:45](https://www.youtube.com/watch?v=cSwaolCZf0M&t=645s)

For one noninteracting complete fermionic state of energy $E$, occupation $n$ can be zero or one. Define inverse temperature $\beta=1/(k_BT)$ for $T>0$, and chemical potential $\mu$, the reservoir's thermodynamic particle-exchange parameter. The grand-canonical weight is proportional to $e^{-\beta(E-\mu)n}$. The two possible weights sum to $Z_E=1+e^{-\beta(E-\mu)}$, which normalizes their probabilities.

The probability of occupation is the weight of $n=1$ divided by that sum:

$$f(E)=\Pr(n=1)=\frac{e^{-\beta(E-\mu)}}{1+e^{-\beta(E-\mu)}}=\frac{1}{1+e^{(E-\mu)/(k_BT)}}.$$

Because $n^2=n$ for zero-or-one occupation, its variance is $\langle n^2\rangle-\langle n\rangle^2=f(1-f)$. Deep occupied or empty states have small occupation fluctuations; states near one-half occupation fluctuate most. This does not mean that an individual measurement returns a fraction of an electron. The fraction describes an ensemble mean or repeated occupation probability.

[David Tong's quantum-gas notes](https://davidtong.org/pdfs/teaching/statistical-physics/statphys3.pdf) develop the density-of-states and ensemble framework behind this reduction. The essential assumptions here are independent fermionic states and exchange with a reservoir fixing $T$ and $\mu$. Strongly interacting dot energies can depend on total occupation, so the simple one-state factorization then requires modification.

## 4. Chemical potential and the thermal occupation window [L15 24:48](https://www.youtube.com/watch?v=cSwaolCZf0M&t=1488s) · [L16 02:17](https://www.youtube.com/watch?v=-35gufeLlrM&t=137s)

For fixed $\mu$, taking temperature to zero gives occupation one for $E<\mu$ and zero for $E>\mu$. At nonzero temperature, $f(\mu)=1/2$. This defines an energy at which the occupation function takes one half; an actual spectral state need not exist at that energy. In an ideal semiconductor, the chemical potential can lie in a band gap where the density of states is zero.

In a finite gapped system at exactly zero temperature, any chemical potential between the removal and addition thresholds can give the same ground-state particle number. One should not infer a unique physically occupied “half-filled Fermi state” in that interval. At finite temperature and fixed total number, $\mu$ generally changes with temperature to satisfy the number equation; plotting several curves at fixed $\mu$ is a different controlled comparison.

Differentiate the Fermi function to obtain the positive thermal response kernel

$$-\frac{df}{dE}=\frac{f(1-f)}{k_BT}=\frac{1}{4k_BT}\operatorname{sech}^2\!\left(\frac{E-\mu}{2k_BT}\right).$$

Its integral over the full energy axis is one because it is $f(-\infty)-f(+\infty)$. Its maximum is $1/(4k_BT)$. The interval over which $f$ falls from 0.9 to 0.1 has width $2k_BT\ln9\approx4.39445k_BT$, or 0.113605 eV at 300 K. This energy scale explains why low-bias response averages the spectrum over a finite window rather than evaluating a mathematically sharp Fermi edge at nonzero temperature.

For $x=(E-\mu)/(k_BT)\gg1$, $f=e^{-x}/(1+e^{-x})\approx e^{-x}$, the nondegenerate Boltzmann tail. Relative to the exact value, using $e^{-x}$ overestimates occupation by fraction $e^{-x}$. At $x=3$ the error is about 4.98%; at $x=5$ it is about 0.674%. A tail approximation needs a stated tolerance, especially when doping raises the chemical potential close to a conduction band.

## 5. Integrate occupations to obtain charge [L16 07:57](https://www.youtube.com/watch?v=-35gufeLlrM&t=477s)

Let $D_c(E)$ be a conduction-band density of states per volume and energy, and $D_v(E)$ its valence-band counterpart. With band edges $E_c$ and $E_v$, electron and hole number densities are

$$n=\int_{E_c}^{\infty}D_c(E)f(E)\,dE,\qquad p=\int_{-\infty}^{E_v}D_v(E)[1-f(E)]\,dE.$$

The products $D_cf$ and $D_v(1-f)$ are energy-resolved number densities. They are not total particle numbers until integrated and, when appropriate, multiplied by volume. An ideal gap contains no states even where the mathematical function $f$ is nonzero. In a nondegenerate intrinsic semiconductor, thermal population produces both conduction electrons and valence holes.

For a 2D subband with constant density $D_2$ above $E_1$, integrate the Fermi function directly. With $y=(E-\mu)/(k_BT)$ and antiderivative $-\ln(1+e^{-y})$, the result is

$$n_2=D_2k_BT\ln\!\left[1+e^{(\mu-E_1)/(k_BT)}\right].$$

For the previous module's $D_2=0.835463$ eV$^{-1}$nm$^{-2}$, $\mu-E_1=0.05$ eV, and 300 K, the occupation integral equals 0.05349046 eV. Multiplying by $D_2$ gives approximately 0.04469 nm$^{-2}$. This exceeds the fixed-chemical-potential zero-temperature value because the available spectrum begins at a finite lower threshold. If total density were fixed, chemical potential would adjust instead.

For 3D parabolic nondegenerate bands, integrating the Boltzmann tail against the square-root density gives $n=N_c e^{(\mu-E_c)/(k_BT)}$ and $p=N_v e^{(E_v-\mu)/(k_BT)}$. Here $N_c=g_c[m_c^*k_BT/(2\pi\hbar^2)]^{3/2}$ is the effective conduction-band state density; $N_v$ is the analogous positive-hole-mass expression. The Gaussian integral underlying these formulas is equivalent to $\int_0^\infty\sqrt\epsilon e^{-\epsilon/(k_BT)}d\epsilon=(\sqrt\pi/2)(k_BT)^{3/2}$. Degeneracy conventions and units must match the density-of-states derivation.

## 6. Doping changes a number constraint, not the Fermi formula [L16 18:04](https://www.youtube.com/watch?v=-35gufeLlrM&t=1084s)

In the simple donor model, an ionized donor supplies a conduction electron and remains positively charged. An ionized acceptor accepts an electron and is negatively charged, leaving a mobile hole description in the valence band. Let $N_D^+$ and $N_A^-$ denote the densities of ionized donors and acceptors. Bulk charge neutrality requires $n+N_A^-=p+N_D^+$. Ionization fractions, compensation, band parameters and temperature determine the chemical potential satisfying this equation.

N-type doping usually shifts the chemical potential upward relative to an intrinsic reference; p-type doping usually shifts it downward. This does not mean the valence band is exactly full or the conduction band exactly empty at finite temperature. Those are limiting approximations. Freeze-out, degenerate doping, impurity bands and substantial band-structure changes lie outside the simple fully ionized nondegenerate model.

Multiply the nondegenerate expressions for $n$ and $p$: the chemical potential cancels, giving $np=N_cN_v e^{-(E_c-E_v)/(k_BT)}\equiv n_i^2$. Setting $n=p$ for the intrinsic case and solving gives

$$\mu_i=\frac{E_c+E_v}{2}+\frac{k_BT}{2}\ln\frac{N_v}{N_c}.$$

The intrinsic chemical potential is therefore exactly midgap only when the effective state densities match in this model. The lecture's midgap picture is a useful symmetric approximation, not a general equality. Doping is likewise more than moving a marker in a band diagram: the number and electrostatic constraints determine where that marker can be.

### An explicitly illustrative neutrality estimate

Take fully ionized donors $N_D=10^{16}$ cm$^{-3}$, negligible acceptors, and specified intrinsic density $n_i=10^{10}$ cm$^{-3}$ at 300 K. If the nondegenerate model applies and $n\gg p$, neutrality gives $n\approx N_D$, then mass action gives $p\approx n_i^2/N_D=10^4$ cm$^{-3}$. The chemical-potential shift is $\mu-\mu_i=k_BT\ln(n/n_i)\approx0.35716$ eV. These chosen values illustrate the algebra; they are not a material-property claim for a particular semiconductor.

## 7. Equilibrium aligns electrochemical potential [L16 25:44](https://www.youtube.com/watch?v=-35gufeLlrM&t=1544s)

Consider two regions at the same temperature exchanging electrons elastically. For a coupled energy interval, a reciprocal microscopic transition factor $K(E)$ multiplies the forward population-and-vacancy factor $f_1(1-f_2)$ and reverse factor $f_2(1-f_1)$. Detailed balance requires their equality. If $K$ is nonzero, cancellation gives $f_1=f_2$, hence $\mu_1=\mu_2$ at the shared temperature.

This assumes matching energy references, accessible exchange states and reversible transition rates. If the regions are completely disconnected or the proposed exchange matrix element vanishes, a zero measured current alone cannot establish equality of chemical potentials. Thermodynamically, allowing particle exchange at fixed temperature and volume changes free energy by $(\mu_1-\mu_2)dN_1$, so equilibrium without an exchange constraint requires that difference to vanish.

The aligned quantity includes electrostatic energy. Band edges can bend across an equilibrium junction because electric potential varies, while electrochemical potential remains uniform. A flat Fermi-level line therefore does not imply a flat conduction-band edge, zero built-in field, or identical carrier densities in different regions.

Under bias, each large contact can retain its own equilibrium Fermi function even when the channel is far from global equilibrium. Reservoir Fermi functions are not limited to an infinitesimal applied voltage if the reservoirs themselves remain well thermalized. What generally fails is assigning the entire biased channel one global equilibrium Fermi function. The next transport model derives a contact-weighted channel occupation instead.

![Fermi functions at three temperatures and a comparison of exact finite-system occupation with grand-canonical occupations sharing its mean constraints](../assets/fermi-occupations.svg)

Figure 4. The upper panel varies temperature at fixed chemical potential. The lower panel reproduces the six-orbital example, distinguishing an exact fixed-energy and fixed-number ensemble from a grand-canonical mean. Equal average constraints do not force identical finite-system occupation probabilities.

## 8. Reproduce the finite ensemble and thermal integrals

[The Fermi laboratory](../scripts/fermi_lab.py) enumerates all ways of occupying eight of twelve complete spin orbitals, filters them to total energy 24 eV, and verifies both constraints for every retained microstate. It compares the exact occupations with a Fermi distribution whose two parameters match only mean number and energy. It also independently integrates the thermal response kernel and the constant-DOS Fermi population, checking the analytic expressions numerically. [The numeric receipt](../fermi-checks.json) records all results and assertions.

The enumeration models noninteracting fixed orbitals, not Coulomb charging. The thermal curves and number integrals assume equilibrium. No current is computed merely by multiplying state density by a Fermi function; directional flux and contact coupling are the remaining ingredients.

## Exercises with worked solutions

**1. Why are the six coarse 24 eV patterns not equally weighted?**

A singly occupied spatial orbital has two allowed spin assignments. A pattern with four singly occupied orbitals therefore represents sixteen complete states, while a pattern with only empty and doubly occupied orbitals represents one. Equal weighting applies to complete microstates under the assumed microcanonical ensemble, giving weights 16/30 and 1/30 for these examples, rather than 1/6 each.

**2. Derive the occupation variance and identify its maximum.**

For a fermionic state, $n=0$ or 1, so $n^2=n$. Thus variance is $f-f^2=f(1-f)$. Completing the square gives $f(1-f)=1/4-(f-1/2)^2$, with maximum 1/4 at half occupation. The fluctuation is a property of the ensemble, not an individual fractional-charge measurement.

**3. Show that an equilibrium Fermi level can lie where no state exists.**

Choose a gap with $D(E)=0$ over an interval containing $\mu$. The mathematical occupation function has value one half at $E=\mu$, but its energy-resolved population is $D(E)f(E)=0$ throughout that interval. States below and above the gap determine the total particle number. The chemical potential is a thermodynamic exchange parameter, not a guarantee of a physical level at that energy.

**4. Determine the intrinsic shift when Nᵥ/N꜀ = 4.**

The nondegenerate intrinsic relation gives $\mu_i-(E_c+E_v)/2=(k_BT/2)\ln4=k_BT\ln2$. At 300 K this is about 17.919 meV above midgap. A larger valence effective state density requires this upward shift to balance electron and hole concentrations.

**5. Why can band bending coexist with zero equilibrium current?**

The carrier density varies with local band-edge energy relative to a uniform electrochemical potential. Diffusive and field-driven tendencies balance in equilibrium. A built-in electrostatic field can therefore exist without a net particle current. The condition is uniform electrochemical potential among communicating regions, not uniform electrostatic potential.

**6. Hold the sheet density fixed and find the chemical potential at other temperatures.**

Section 5 computed the 2D density $n_2=D_2k_BT\ln[1+e^{(\mu-E_1)/(k_BT)}]$ at fixed chemical potential. A gated sheet more often fixes the density instead. Invert the formula: $\mu-E_1=k_BT\ln\!\left[e^{n_2/(D_2k_BT)}-1\right]$. The inversion is exact for the constant-DOS subband, with no Boltzmann approximation.

Fix $n_2=0.04469$ nm$^{-2}$, the Section 5 value at 300 K with $D_2=0.835463$ eV$^{-1}$nm$^{-2}$. The formula gives $\mu-E_1=53.49$ meV at 77 K, 50.00 meV at 300 K, 45.28 meV at 400 K and 30.79 meV at 600 K. The zero-temperature limit is $n_2/D_2=53.49$ meV, the filled-to-the-top answer; at 77 K, where $n_2/(D_2k_BT)\approx8.06$, the exponential is so large that the $-1$ is negligible. As temperature rises, thermal occupation above $\mu$ adds electrons, so $\mu$ must fall to keep the same number.

Now test the Boltzmann approximation $f\approx e^{-(E-\mu)/(k_BT)}$, which gives $n_2=D_2k_BTe^{(\mu-E_1)/(k_BT)}$ and $\mu-E_1=k_BT\ln[n_2/(D_2k_BT)]$. It predicts 18.80 meV at 300 K, 15.15 meV at 400 K and 1.76 meV at 600 K. The errors are 31.2, 30.1 and 29.0 meV, which are $1.21k_BT$, $0.87k_BT$ and $0.56k_BT$ at the three temperatures. The approximation fails because $\mu$ lies above the subband edge, where the occupation is not small. The error in energy stays near 30 meV while $k_BT$ grows, so the sheet becomes less degenerate in units of $k_BT$ as it is heated, but at every listed temperature the Boltzmann value of $\mu$ is wrong by more than half a thermal energy.

Caption self-review covers all L15–16, including the explicit six-level example and detailed-balance proof. Finite-ensemble equivalence, temperature assignment, intrinsic midgap approximation, occupation versus integrated number, and reservoir versus global equilibrium are qualified in the exposition. [Source ledger](../source-map.html) · [Markdown mirror](module-15-16.md)
