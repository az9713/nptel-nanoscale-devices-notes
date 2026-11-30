LECTURES 33–34 · WHAT A PROBE MEASURES AND WHAT CONFINEMENT ADDS

# Contact voltage, heat, and real subbands

A nonequilibrium distribution is not a local Fermi function, and a thin conductor has a transverse spectrum rather than zero thickness.

Source spine: [L33: Voltage Drop in Ballistic Conductor](https://www.youtube.com/watch?v=vzhaugdeoVw) and [L34: 1D and 2D Realistic Conductors](https://www.youtube.com/watch?v=UrQUBAvLNCY). Both official caption texts were read in full. The source's symmetric contact picture is retained as a controlled special case; probe coupling, heat conservation and subband sums specify its range of validity.

## Two measurements that a resistance alone cannot predict

Take a clean channel between reservoirs whose electrochemical potentials differ by 0.1 eV. A weak probe coupled equally to left- and right-moving states reads their midpoint in linear response. An energy filter in the same channel can nevertheless send most of the dissipated heat to one reservoir. Meanwhile, a 5 nm transverse confinement with mass $0.2m_e$ raises the lowest available subband by 75.2 meV. Predicting charge, current, probe voltage and heat therefore requires more than a scalar resistance.

## 1. The channel distribution can have two steps [L33 15:09](https://www.youtube.com/watch?v=vzhaugdeoVw&t=909s)

In a uniform ideal ballistic channel, right-moving incident states retain the source distribution $f_S(E)$ and left-moving states retain $f_D(E)$. For equal directional capacities the direction-averaged occupation is $f_{\rm av}=(f_S+f_D)/2$. At zero temperature with $\mu_S>\mu_D$, it equals one below $\mu_D$, one half between the two potentials, and zero above $\mu_S$.

That double-step distribution is not a single zero-temperature Fermi function at the arithmetic mean. It is also generally not a single finite-temperature Fermi function. Matching the integral of density to one fitted Fermi function can assign a charge-equivalent potential, but it does not reproduce every energy-resolved occupation or a probe with arbitrary spectral coupling.

For small symmetric bias, Taylor expansion does give $[f(E,\mu+qV/2)+f(E,\mu-qV/2)]/2=f(E,\mu)+O(V^2)$. Thus a midpoint interpretation is useful in linear response under symmetric weighting. Beyond that limit, retain the directional distribution or state precisely which matching procedure defines an effective potential. Failure of local equilibration, rather than small physical size by itself, is the reason one local quasi-Fermi level can fail.

## 2. Define voltage through a probe condition [L33 10:57](https://www.youtube.com/watch?v=vzhaugdeoVw&t=657s)

An ideal weak voltage probe is a reservoir whose electrochemical potential $\mu_P$ adjusts until its net charge current vanishes. In linear response at common temperature, let $a$ and $b$ be positive conductance weights coupling it to source- and drain-injected populations. Its current is proportional to $a(\mu_P-\mu_S)+b(\mu_P-\mu_D)$. Setting it to zero yields

$$\mu_P=\frac{a\mu_S+b\mu_D}{a+b}.$$

Equal couplings give the midpoint; unequal directional or energy-selective couplings give another value. Two identical noninvasive symmetric probes at different positions in a uniform ideal ballistic segment therefore read no interior electrochemical difference, while differences occur between the reservoirs and those probes. This is the operational content of the familiar half-drop-at-each-contact picture.

It is not a universal statement about the spatial electrostatic potential $\phi(x)$. A static electric field can exchange kinetic and potential energy while conserving an electron's total energy. Ballistic transport requires absence of relevant scattering, not a spatially flat potential. To calculate band bending and the actual electric field, solve electrostatics with charge and geometry. Nor does zero probe current guarantee zero energy current if the probe is held at a fixed temperature. Specifying both thermal and electrical probe conditions matters.

The retained L33 captions motivate absence of interior voltage drop from conservation of electron energy and then construct a midpoint channel Fermi level. These notes restrict that construction to the symmetric electrochemical measurement model; total-energy conservation alone does not prove a vanishing electric field. [Büttiker's four-terminal formulation](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.57.1761) treats voltage terminals as physical parts of the transport problem, making this measurement dependence explicit.

## 3. Account for contact heat by conserving energy [L33 04:23](https://www.youtube.com/watch?v=vzhaugdeoVw&t=263s)

Let $K(E)=\sum_n\mathcal T_n(E)$ count spin-excluded transmitted orbital channels. For elastic two-terminal transport define net particle flow and total-energy flow from source to drain as

$$J_N=\frac2h\int K(E)(f_S-f_D)\,dE,\qquad J_E=\frac2h\int E K(E)(f_S-f_D)\,dE,\qquad I=qJ_N.$$

The energy reference can be chosen arbitrarily if all chemical potentials use that same reference. Heat deposited in a reservoir is incoming energy minus its electrochemical work per incoming particle. Consequently the heat powers deposited in the drain and source reservoirs are

$$P_D=J_E-\mu_DJ_N,\qquad P_S=\mu_SJ_N-J_E,\qquad P_D+P_S=(\mu_S-\mu_D)J_N=IV.$$

A common shift of $E,\mu_S,\mu_D$ leaves both heat powers unchanged. This gauge check catches a common mistake: identifying $J_E$ itself with heat. The source term includes the hole left by a departing electron; counting only the energy of the arriving electron misses that contribution.

At zero temperature and constant $K$ throughout the bias interval, the mean transmitted energy is $(\mu_S+\mu_D)/2$. Both reservoirs then absorb $IV/2$, recovering the source's symmetric illustration. With energy-dependent transmission, the mean need not be the midpoint. A filter centered near $\mu_S$ sends a larger heat fraction to the drain. At nonzero temperature thermoelectric terms can even cool one reservoir while the sum still equals electrical power under equal-temperature operation.

The lab integrates a Gaussian transmission centered at 0.08 eV inside the 0 to 0.1 eV bias window. It sends about 79% of total heat to the drain while preserving the exact power balance. The experimental study [Lee and colleagues, “Heat dissipation in atomic-scale junctions” (2013)](https://www.nature.com/articles/nature12183) reports asymmetric electrode heating associated with energy-dependent transmission. This connection extends the lecture's contact-heating argument without implying that every ballistic conductor divides heat equally.

No lattice heating inside a perfectly elastic ideal channel is needed for this reservoir dissipation. Inelastic electron–phonon coupling within the channel changes that spatial picture. Elastic impurity scattering can increase electrical resistance while leaving the ultimate energy relaxation to other locations. Identifying resistance with heat generation at each scattering site therefore requires a local equilibration assumption.

## 4. Finite thickness produces a family of dispersions [L33 27:13](https://www.youtube.com/watch?v=vzhaugdeoVw&t=1633s)

Model a thin sheet with a separable effective-mass Hamiltonian, hard walls at $z=0,t$, and free in-plane motion. With confinement mass $m_z$ and in-plane isotropic mass $m_\parallel$, the transverse wave functions are $\chi_n(z)=\sqrt{2/t}\sin(n\pi z/t)$ and thresholds

$$E_n=E_c+\epsilon_n,\quad \epsilon_n=\frac{\pi^2\hbar^2n^2}{2m_zt^2},\quad E_n(k_x,k_y)=E_n+\frac{\hbar^2(k_x^2+k_y^2)}{2m_\parallel},\quad n=1,2,\ldots.$$

Each discrete transverse level becomes a continuous in-plane subband. The lowest threshold lies above the unconfined edge; there is no hard-wall $n=0$ state. Two subbands can have states at the same total energy with different in-plane kinetic energies and orthogonal transverse wave functions. This is multiple state capacity, not permission to put more than one electron into the same complete spin-resolved state.

The hard-wall model is a controlled approximation. Finite barriers allow penetration, triangular inversion potentials give different eigenvalues, and atomic monolayers may require a microscopic band model rather than a bulk effective-mass box. “2D” means that the relevant low-energy motion is restricted to a limited transverse spectrum; the thickness need not literally be zero or universally one atomic spacing. Resolve subbands when their spacing is comparable to occupied kinetic energies, thermal width or broadening.

For independent isotropic subbands with two spins, the sheet DOS and smooth orbital modes are

$$g_{2D}^{\rm total}(E)=\sum_n\frac{g_{v,n}m_{\parallel,n}}{\pi\hbar^2}\Theta(E-E_n),\qquad M(E)\approx\frac W{\pi\hbar}\sum_n g_{v,n}\sqrt{2m_{\parallel,n}(E-E_n)}\,\Theta(E-E_n).$$

At zero temperature the density is $n_s=\sum_n[g_{v,n}m_{\parallel,n}/(\pi\hbar^2)](\mu-E_n)\Theta(\mu-E_n)$. At finite temperature replace each kinetic-energy difference by $k_BT\ln[1+e^{(\mu-E_n)/(k_BT)}]$. The DOS becomes a staircase while the modes add square-root onsets. Their shapes differ because current depends on velocity as well as state capacity.

## 5. A wire counts pairs of transverse quantum numbers [L34 20:03](https://www.youtube.com/watch?v=UrQUBAvLNCY&t=1203s)

A rectangular wire with widths $W_y,W_z$ has thresholds $E_{ij}=E_c+\pi^2\hbar^2[i^2/(m_yW_y^2)+j^2/(m_zW_z^2)]/2$, with positive integers $i,j$. Each threshold starts a 1D longitudinal branch $E=E_{ij}+\hbar^2k_x^2/(2m_x)$. For equivalent valley multiplicity $g_v$, $M(E)=g_v\sum_{ij}\Theta(E-E_{ij})$ when spin remains in $G_0$.

With ideal unit transmission the finite-temperature linear conductance has an especially simple exact form:

$$G=G_0\sum_{ij}g_v\int_{E_{ij}}^\infty(-\partial_Ef)\,dE=G_0\sum_{ij}g_v f(E_{ij},\mu).$$

Thus a sharp orbital threshold contributes a thermally rounded step between zero and one conductance quantum. Unequal spin energies should be summed with $q^2/h$ per spin-resolved branch. Mode mixing or nonideal transmission restores the energy integral; one cannot keep the simple Fermi factor after replacing a unit step with an arbitrary transmission resonance.

Valley degeneracy counts distinct equivalent extrema in reciprocal space, often at different wave vectors. Overlap of two curves on a projected band plot does not by itself define an equivalent valley or guarantee a multiplicity. Confinement can split valleys through anisotropic masses and boundary physics, so a single bulk $g_v$ multiplier can cease to apply. Keep transverse indices, spin and valley labels separate before simplifying.

![A flat transmission divides reservoir heat equally while an energy filter favors the drain; finite-temperature wire conductance rounds subband thresholds](../assets/subband-heat.svg)

Left: exact energy-current accounting at zero temperature for two transmission spectra. Right: ideal wire branches with the displayed box thresholds; their conductance is the sum of Fermi occupations at the thresholds. The right plot illustrates 1D transport branches, whereas the density example in the text sums 2D sheet subbands. Both use the same chosen threshold list for comparison.

## 6. Worked subband calculation and solved exercises

**A 5 nm sheet with two occupied confinement levels**

With $m_z=m_\parallel=0.2m_e$ and $t=5$ nm, the first thresholds above the unconfined edge are 0.07521, 0.30082, 0.67685 and 1.20330 eV. At zero temperature and $\mu-E_c=0.35$ eV, only the first two are occupied. Their kinetic-energy intervals are 0.27479 and 0.04918 eV. The density is $m_\parallel[(0.27479+0.04918)q]/(\pi\hbar^2)$, about $2.71\times10^{17}$ m⁻² for one valley. The factors of $q$ convert the displayed eV intervals to joules. Replacing the two subbands by a single band loses the second contribution and incorrectly places the first onset.

**Does doubling thickness double the number of low subbands?**

Every hard-wall threshold scales as $t^{-2}$, so doubling thickness divides each threshold by four. At fixed chemical potential the number of occupied thresholds is $\lfloor t\sqrt{2m_z(\mu-E_c)}/(\pi\hbar)\rfloor$ away from exact onsets. Its leading large-count behavior is proportional to thickness, but the exact number changes in steps. At fixed total sheet density the chemical potential also moves, so the fixed-potential count is not automatically the fixed-density answer.

**What would an unequal probe read?**

If a weak linear-response probe has weights $a=3b$, then $\mu_P=(3\mu_S+\mu_D)/4$. It reads one quarter of the total electrochemical difference below the source, not one half. This does not violate current conservation: the weighted exchange currents into the floating probe cancel. It demonstrates why an unspecified “channel voltage” cannot substitute for a measurement model.

**Check the heat formula under an energy-origin shift**

Replace every energy by $E+C$. The energy current changes to $J_E+CJ_N$ while $\mu_i$ changes to $\mu_i+C$. In $P_D=J_E-\mu_DJ_N$ and $P_S=\mu_SJ_N-J_E$, the added terms cancel. A calculation that predicts different heat after shifting the zero of energy has counted total energy as heat or omitted reservoir work.

**Compute the room-temperature conductance staircase of a square wire**

Take a hard-wall wire 5 nm × 5 nm with isotropic mass $0.2m_e$, one valley and ideal transmission, at 300 K. The basic confinement energy is $\pi^2\hbar^2/(2mW^2)=75.21$ meV, so $E_{ij}-E_c=75.21(i^2+j^2)$ meV. The lowest thresholds are 0.15041 eV for $(1,1)$, 0.37603 eV for both $(1,2)$ and $(2,1)$, and 0.60165 eV for $(2,2)$. The square cross section makes $(1,2)$ and $(2,1)$ exactly degenerate.

Section 5's exact result is $G=G_0\sum_{ij}f(E_{ij},\mu)$. For $\mu-E_c=0.2$ eV, the first branch contributes $f=1/[1+e^{-0.0496/0.02585}]=0.8719$, and each of the degenerate pair contributes 0.0011. The total is $G=0.8741G_0=67.73$ μS. Although $\mu$ lies 49.6 meV above the first threshold, about $1.9k_BT$, the first branch is still 12.8% short of a full conductance quantum. For $\mu-E_c=0.40$ eV, $G=2.433G_0$: the degenerate pair opens together, so the measured step has height two, not one. A direct numerical integral of the thermal kernel over each branch reproduces the summed Fermi factors to $10^{-6}$.

Design judgment: if the goal is to resolve single steps, break the symmetry. A 5 nm × 6 nm cross section moves the pair to 0.2841 and 0.3531 eV, a splitting of 68.9 meV or $2.67k_BT$ at 300 K. That splitting produces two separate but still thermally rounded steps at room temperature. Sharp quantized plateaus additionally require $k_BT$ much smaller than the spacing, which is why the plateau experiments of the earlier modes module were done at low temperature.

**Derive the heat split for a narrow energy filter**

Let the transmission be nonzero only in a narrow interval around $E_0$, with $\mu_D<E_0<\mu_S$, and work at zero temperature so that $f_S-f_D=1$ there. Every transmitted electron then carries energy $E_0$, so $J_E=E_0J_N$. Section 3's heat powers become $P_D=(E_0-\mu_D)J_N$ and $P_S=(\mu_S-E_0)J_N$. Their sum is $(\mu_S-\mu_D)J_N=IV$, and the drain fraction is

$$\frac{P_D}{IV}=\frac{E_0-\mu_D}{\mu_S-\mu_D}.$$

With the opening window $\mu_D=0$ and $\mu_S=0.1$ eV, a filter at 0.08 eV sends 80% of the heat to the drain and 20% to the source. A filter at 0.05 eV recovers the equal split. A filter at 0.02 eV reverses the asymmetry to 20% and 80%. A filter at $E_0=\mu_S$ sends all heat to the drain. The lab's Gaussian filter centered at 0.08 eV gave about 79% rather than 80% because its finite width and the finite temperature spread the transmitted energies.

The equal split of the symmetric ballistic picture is therefore a property of flat transmission across the window, not of ballistic transport. The formula also exposes its own limit. At nonzero temperature with $E_0$ outside the window, for example slightly above $\mu_S$, the source term $\mu_S-E_0$ is negative and the source reservoir is cooled. That is the thermoelectric regime of the later energy-filtering module, where equal reservoir temperatures can no longer be assumed.

The [subband and heat lab](../scripts/subband_heat_lab.py) compares direct thermal-kernel quadrature with the exact summed-Fermi-factor conductance, checks sheet populations independently, and verifies contact energy conservation for flat and filtered transmission. [The receipt](../subband-heat-checks.json) records all assumptions and results.

Provenance: official L33–34 captions, timestamp links, original figures and tests. Electrochemical probe and equal-heat qualifications are explicit explanatory corrections to unrestricted readings of the captions. No audiovisual or independent expert review claimed. [Course contents](../index.html)

[Next module](module-35-37.html) · [Markdown source](module-33-34.md) · [Source coverage](../source-map.html)
