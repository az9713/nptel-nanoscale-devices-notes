LECTURES 58B–60 · QUANTUM DOTS AND ELECTRONIC STRUCTURE

# Discrete states, charging, and the density functional

Close the loop from a few accessible orbitals to a self-consistent device—and ask where those orbitals come from.

Source and conventions. Complete official captions of L58–60 were read sequentially. The preceding module covers L58's Peltier discussion; this one covers its entire quantum-dot transition, all of L59, and L60 through its course summary. Energies are in joules in symbolic formulas unless stated otherwise. $N$ is an electron number, not volume density; dot DOS $D(E)$ therefore has units states per joule and includes spin when specified. Return to the course's electron-flux current $I=qJ_N$, positive source to drain for electron motion; this is opposite the signed physical charge current used in the thermoelectric module.

## 1. A dot has no freely propagating internal direction [L58 21:20](https://www.youtube.com/watch?v=tZBwlUlqwmI&t=1280s)

A quantum dot confines motion in all three directions. Its isolated one-particle spectrum is discrete, unlike the free-direction continua of a quasi-2D film or quasi-1D wire. A semiconductor island and a contacted molecule can both realize this structure, although their electronic Hamiltonians and surface chemistry differ. Molecular orbitals extend over the molecule; they are not assigned to one atom merely because atomic orbitals were used to construct a basis.

For a spin-independent independent-particle orbital, two electrons of opposite spin can occupy the same spatial orbital. HOMO denotes the highest occupied molecular orbital and LUMO the lowest unoccupied one for the specified reference charge state. An open-shell reference requires spin-resolved care; adding an electron changes which orbitals are occupied. Coupling to contacts gives finite lifetimes and broadens the isolated lines, and strong hybridization can invalidate a picture of intact molecular levels.

The caption's midpoint “Fermi level” diagram is a useful symmetric reference, not a general theorem about finite systems. At zero temperature an isolated system with integer $N$ remains at that charge for chemical potentials between its removal and addition energies. No state need exist at $\mu$, so $f(\mu)=1/2$ does not force $\mu$ to the midpoint of the HOMO–LUMO gap. A small system can still be treated with rigorous statistical mechanics; discreteness, ensemble choice and interactions are the issues, not an inability to use statistics with few particles.

Define ionization energy and electron affinity through many-body ground-state energies referenced to an electron at vacuum: $\mathrm{IP}=E(N-1)-E(N)$ and $\mathrm{EA}=E(N)-E(N+1)$. Their difference is the fundamental addition/removal gap. Identifying them with minus the HOMO and LUMO orbital energies is an additional approximation; ordinary approximate Kohn–Sham orbital gaps generally do not equal that many-body gap. A metal's work function is vacuum energy minus its electrochemical potential. Contact-induced dipoles, image screening and bonding can all change alignment relative to the isolated molecule.

## 2. Distinguish filling energy from electrostatic charging [L59 07:44](https://www.youtube.com/watch?v=0eTdK6MNUbM&t=464s)

When a bulk contact and dot equilibrate, their electrochemical potentials agree. The large reservoir can exchange a few electrons with negligible change of its internal chemical potential; the dot can respond strongly. This reservoir approximation is different from the interface-state phenomenon also called Fermi-level pinning. A fractional mean dot electron number may result from ensemble probabilities or a hybridized wave function; it does not require a charge measurement of an isolated electron to yield a fractional elementary charge.

First hold the dot Hamiltonian fixed and vary a filling chemical potential $\mu_{\rm fill}$. Then $N=\int D(E)f(E-\mu_{\rm fill})dE$. Differentiating at fixed DOS and temperature gives

$$\chi_N=\frac{\partial N}{\partial\mu_{\rm fill}}=\int D(E)(-\partial_Ef)\,dE,\qquad C_Q=q^2\chi_N.$$

At zero temperature for a smooth or broadened DOS, $C_Q=q^2D(\mu)$. At finite temperature it samples a thermal window, not a point. For an exactly isolated discrete spectrum it is distributional at zero temperature; the smooth differential approximation fails between individual charging events. The L58 caption near its final quantum-capacitance manipulation contains a product $\delta N D$ wording; the dimensionally correct local relation, clearly restated in L59, is $\delta\mu_{\rm fill}=\delta N/D$.

Now let the extra negative charge change the electrostatic potential as well. For an effective geometric capacitance $C_{\rm ES}>0$, adding electrons raises their repulsive potential-energy cost by $\delta U_{\rm ES}=q^2\delta N/C_{\rm ES}$. A local linearized electrochemical increment has two contributions:

$$\delta\mu_{\rm ec}=q^2\left(\frac1{C_Q}+\frac1{C_{\rm ES}}\right)\delta N,
\qquad \frac1{C_{\rm total}}=\frac1{C_Q}+\frac1{C_{\rm ES}}.$$

This series law explains why a tiny geometric separation does not guarantee an arbitrarily large measured capacitance when accessible states are scarce. The DOS must be for the whole dot if $N$ is a whole-dot number; using a bulk DOS per unit volume without multiplying by volume is dimensionally wrong. With DOS10 states/eV, $C_Q=q\times10=1.602$aF, because converting states/eV into states/J brings a factor $1/q$. For $C_{\rm ES}=1$aF the series value is0.616aF, and a small0.1-electron mean change costs about26.0meV electrochemically.

Within the rigid-spectrum approximation, electrostatic charging shifts the orbital landscape and local vacuum energy together; filling at a fixed spectrum changes occupancy and the filling chemical potential. Real interactions can reshape the spectrum, so this separation is a model. In an explicit DOS-population calculation, filling is already represented by the energy-dependent occupations. Adding an additional $q^2\delta N/C_Q$ rigid shift obtained from that same DOS can double count it. The source's combined “effective potential” can be used as a separately specified phenomenological hardness model, but should not silently be identified with a universal microscopic electrostatic shift.

## 3. Capacitive division sets an electrostatic reference, not a nonequilibrium Fermi function [L59 42:05](https://www.youtube.com/watch?v=0eTdK6MNUbM&t=2525s)

Model the source and drain interfaces by capacitances $C_S,C_D$, optionally adding $C_G$ to a gate. Charge conservation gives $-q\Delta N=C_S(\phi-V_S)+C_D(\phi-V_D)+C_G(\phi-V_G)$ after suitable neutral-reference offsets have been subtracted. Therefore, with $C_\Sigma=C_S+C_D+C_G$,

$$\phi=\frac{C_SV_S+C_DV_D+C_GV_G-q\Delta N}{C_\Sigma},\qquad U_{\rm ES}=-q\phi.$$

At $V_S=0$ with no gate and initially fixed dot charge, the Laplace shift is $U_L=-q\eta V_{DS}$, $\eta=C_D/(C_S+C_D)$. Equal capacitances give $\eta=1/2$; $C_S\gg C_D$ gives $\eta\to0$, pinning the dot electrostatic reference near source. Adding electrons contributes $+q^2\Delta N/C_\Sigma$ to the orbital energy. A gate adds both a voltage lever arm and geometric capacitance. Distances influence capacitances, but an atomically small interface is not automatically a literal parallel-plate capacitor.

With positive drain bias, $\mu_D=\mu_S-qV_{DS}$. For a rigid neutral spectrum, a level initially $\Delta>0$ above source enters the source edge when $q\eta V_{DS}\approx\Delta$; a level $\Delta_H>0$ below source reaches the drain edge when $q(1-\eta)V_{DS}\approx\Delta_H$. Thus symmetric division gives comparable voltage lever arms, while source-pinned division strongly favors one edge. These thresholds assume weak broadening and ignore charge feedback; orbital alignment, not the labels HOMO/LUMO alone, decides which resonance carries current.

The L59 diagrams label a dot “Fermi level” between biased contacts. In a conducting dot with two different reservoir distributions there is generally no single equilibrium Fermi function for the dot. The meaningful quantities are its energy levels, their nonequilibrium occupation, and its electrostatic reference. Capacitance symmetry also does not force equal tunnel escape rates: capacitive coupling and electronic hybridization are distinct inputs.

## 4. Solve the contact–dot continuity assignment [L60 09:38](https://www.youtube.com/watch?v=rqaZevuODsk&t=578s)

In the source's simple population model, define reservoir-imposed target populations $N_S(U)=\int D(E-U)f_S(E)dE$ and $N_D(U)=\int D(E-U)f_D(E)dE$. These are occupations of the dot DOS under separate reservoir filling, not the macroscopic numbers of electrons in the contacts. Let escape/injection rates be $r_i=1/\tau_i$, taken energy independent. The net source-to-dot current is $q r_S(N_S-N)$ and dot-to-drain current is $q r_D(N-N_D)$.

Microscopically, for a noninteracting orbital with occupation $p$ per spin, injection and extraction combine as $r_i[f_i(1-p)-(1-f_i)p]=r_i(f_i-p)$. This Pauli-blocked difference explains the compact rate law; the separately named “contact current” and “molecule current” are bookkeeping components, not independent conserved steady currents. Equate the two net currents to solve the homework omitted algebra in the lecture:

$$N=\frac{r_SN_S+r_DN_D}{r_S+r_D}=\frac{\tau_DN_S+\tau_SN_D}{\tau_S+\tau_D},
\qquad I=q\frac{r_Sr_D}{r_S+r_D}(N_S-N_D)=\frac q{\tau_S+\tau_D}(N_S-N_D).$$

Symmetric rates yield the average population. If $r_D\to0$, current vanishes and source determines the occupation; if the rates are identical and both reservoirs identical, $N=N_S=N_D$ and current is zero. In the narrow-level, high-positive-bias limit with two spin states, $N_S\to2,N_D\to0$, so $I\to2q r_Sr_D/(r_S+r_D)$ provided both spin occupations are independently allowed. Strong Coulomb blockade can prohibit simultaneous occupancy and changes this result.

Energy-dependent rates require solving the occupation separately at each energy before integrating; one cannot generally extract one pair of constants from the integral. A coherent broadened resonant level is more fully described by $\mathcal T(E)=\Gamma_S\Gamma_D/[(E-\epsilon)^2+(\Gamma_S+\Gamma_D)^2/4]$ with spin in $2q/h$, and its occupation has spectral weights $\Gamma_i/(\Gamma_S+\Gamma_D)$. If rates and widths represent the same physical coupling, use $\Gamma_i=\hbar r_i$ consistently. Arbitrary independent rate and linewidth parameters describe only a phenomenological population model.

## 5. Charge feedback makes the current implicit [L60 20:23](https://www.youtube.com/watch?v=rqaZevuODsk&t=1223s)

The source's essential catch is that $N$ depends on the shifted spectrum while its energy depends on $N$. A transparent electrostatic closure is $U=U_L+\alpha(N-N_0)$ with $\alpha=q^2/C_\Sigma$ and reference equilibrium population $N_0$. Write the rate-weighted population integral as $F(U)$. The task is to solve the scalar residual $R(N)=N-F[U_L+\alpha(N-N_0)]=0$, then evaluate current at the same root. Reusing the uncharged current while updating charge separately would not be self-consistent.

For a rigid DOS, constant reservoir weights and repulsive $\alpha>0$, $F'(U)\leq0$ because raising levels lowers occupation. Therefore $R'(N)=1-\alpha F'(U)\geq1$, so the scalar root is unique within this model. This provides a useful bracketing strategy and excludes spurious hysteresis due purely to a bad solver. Naive fixed-point iteration can nevertheless oscillate when $|\alpha F'|>1$. Damping, a bracketed root solver, or a properly checked Newton step is needed; “iterate until equal” is not a convergence guarantee. Nonrigid spectra, attractive feedback or extra state variables can change uniqueness.

The lab chooses a spin-included Lorentzian level, bare energy80meV, DOS width2meV, a200meV-per-electron repulsive charging slope, symmetric capacitive lever arm, and unequal rate inputs. It solves31 biases, checks equal source and drain currents, and independently relaxes the time-dependent population equation from a displaced initial value. Its linewidth and rates are deliberately independent phenomenological inputs and are not claimed as one coherent resonant-level realization. A realistic Coulomb-blockade calculation instead uses many-body charge states and transition rates; Kondo physics, inelastic vibrations and strong correlations need further methods.

![Self-consistent dot current versus bias and exactly overlapping interacting and density-matched noninteracting site populations for a Hubbard dimer](../assets/dot-density.svg)

Left: the declared mean-field dot population model, including electrostatic feedback. Right: a separate exact two-site, two-electron calculation illustrates density matching: interacting and auxiliary noninteracting systems share a density after their effective potentials are adjusted. The dimer is a controlled conceptual check, not a material DFT calculation.

## 6. The many-electron problem behind a guessed band structure [L60 24:45](https://www.youtube.com/watch?v=rqaZevuODsk&t=1485s)

Until now we supplied the dispersion, masses, orbital energies or DOS. Density-functional theory addresses the earlier electronic-structure problem. For fixed nuclei in the Born–Oppenheimer approximation, the nonrelativistic electronic Hamiltonian is

$$\hat H=\sum_i\left[-\frac{\hbar^2}{2m_e}\nabla_i^2+v_{\rm ext}(\mathbf r_i)\right]+\sum_{i<j}\frac{q^2}{4\pi\epsilon_0|\mathbf r_i-\mathbf r_j|}.$$

The electron–nucleus attraction is in $v_{\rm ext}$; fixed nucleus–nucleus energy is an additive term when comparing total structures. Treating nuclei as fixed is an approximation based on separated electronic/nuclear motion, not a claim that nuclei literally cannot move. Phonons and nonadiabatic effects lie beyond this fixed-geometry problem. Only treating valence electrons also requires an appropriate core or pseudopotential approximation.

The exact state is an antisymmetric many-electron wave function $\Psi(\mathbf r_1\sigma_1,\ldots,\mathbf r_N\sigma_N)$ with3N spatial arguments and spin. A simple product of individual electron functions, as suggested by the caption's introductory sketch, is not a general interacting fermion state; even a single determinant imposes antisymmetry and still misses general correlation. The density is the marginal $n(\mathbf r)=N\sum_{\{\sigma\}}\int|\Psi(\mathbf r\sigma_1,\mathbf r_2\sigma_2,\ldots)|^2d\mathbf r_2\cdots d\mathbf r_N$, with $\int n=N$. It depends on three spatial coordinates, but finding its exact energy functional remains a many-body problem rather than a free elimination of computational difficulty.

## 7. What the density theorems actually guarantee [L60 36:41](https://www.youtube.com/watch?v=rqaZevuODsk&t=2201s)

A functional maps an entire function to a scalar, for example $n(\mathbf r)\mapsto\int v(\mathbf r)n(\mathbf r)d\mathbf r$. In the original nondegenerate ground-state setting, Hohenberg–Kohn uniqueness says the ground-state density determines the external potential up to an additive constant, for fixed interaction and particle number. Consequently it determines the Hamiltonian and ground-state properties in principle. Degenerate states require care; the theorem is not a recipe for extracting all excited-state spectra from one approximate density.

The uniqueness argument is short and revealing. Suppose two distinct potentials $v,v'$ with nondegenerate ground states $\Psi,\Psi'$ shared one density. The strict variational inequalities give $E<E'+\int(v-v')n$ and $E'<E+\int(v'-v)n$. Adding would yield $E+E'<E+E'$, a contradiction. Additive constants are excluded because they shift energies without changing states. This proof assumes the ordinary nondegenerate hypotheses; it should not be applied unmodified at degeneracy.

A general constrained-search formulation defines $F[n]=\min_{\Psi\to n}\langle\Psi|\hat T+\hat W_{ee}|\Psi\rangle$. Then $E_v[n]=F[n]+\int v_{\rm ext}n$ is minimized over admissible densities of the correct particle number to obtain the ground-state energy. The kinetic contribution is part of $F[n]$; it is not independent of density. Ground state means the lowest-energy state for a specified Hamiltonian, which may include an applied external field. The primary [1964 Hohenberg–Kohn paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.136.B864) establishes the density foundation; its publisher abstract was inspected, while the variational argument is explicitly supplied here.

## 8. Kohn–Sham moves the unknown into exchange and correlation [L60 50:15](https://www.youtube.com/watch?v=rqaZevuODsk&t=3015s)

Introduce an auxiliary noninteracting system with the same target density. Its orbitals give $n=\sum_i f_i|\phi_i|^2$, with spin occupations counted once. Split the universal functional as $F=T_s+E_H+E_{\rm xc}$, where $T_s$ is the noninteracting kinetic functional, $E_H=(q^2/8\pi\epsilon_0)\iint n(\mathbf r)n(\mathbf r')/|\mathbf r-\mathbf r'|\,d\mathbf r\,d\mathbf r'$ is the classical Hartree energy, and $E_{\rm xc}$ contains exchange, correlation and the difference of interacting and auxiliary kinetic energies. Varying at fixed $N$ yields

$$\left[-\frac{\hbar^2}{2m_e}\nabla^2+v_{\rm ext}+v_H[n]+v_{\rm xc}[n]\right]\phi_i=\epsilon_i\phi_i,\qquad v_{\rm xc}=\frac{\delta E_{\rm xc}}{\delta n}.$$

The Hartree term alone is not an exact reduction of interacting electrons to independent ones. Exchange follows antisymmetry and produces a same-spin exchange hole; its energy is negative relative to the Hartree reference, so calling it merely an extra classical repulsion is misleading. Correlation describes effects beyond the chosen mean-field/reference state and involves both same- and opposite-spin pairs. Opposite-spin electrons can have nonzero pair probability at coincident positions despite Coulomb suppression; Pauli exclusion itself restricts identical spin coordinates, not every pair.

One first guesses a density, builds the Hartree and exchange–correlation potentials, solves occupied orbitals, rebuilds density, mixes or updates it, and tests density, energy and normalization residuals. Solving the eigenproblem once is insufficient because its potential depends on the resulting density. The Hartree potential follows Poisson's equation with specified boundaries; $E_{\rm xc}$ needs a functional. LDA uses a local uniform-electron-gas reference; GGA additionally uses density gradients. Neither name guarantees accuracy for a molecule's charge gap, interface alignment or a strongly correlated dot.

The primary [1965 Kohn–Sham paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.140.A1133) introduces self-consistent equations including exchange and correlation; its publisher abstract was inspected. With the exact functional and applicable representability assumptions, the ground-state density mapping is exact in principle. Practical approximations enter through the chosen functional, basis, cores, numerical resolution and treatment of nuclei. Ground-state Kohn–Sham eigenvalues are auxiliary quantities; using them directly as exact transport resonances or many-body addition energies requires separate justification. An open biased device also needs reservoir embedding and nonequilibrium transport, beyond the ground-state theorem.

## 9. A small exact density experiment and solved exercises

The companion lab exactly diagonalizes the six two-electron Fock states of a Hubbard dimer with hopping $t=1$, on-site repulsion $U=4$ and site energies $+\Delta v/2,-\Delta v/2$. Fermionic hopping signs are explicit. For every interacting left-site density $n_L$, an auxiliary two-electron noninteracting dimer has $n_L=1-\Delta v_s/\sqrt{\Delta v_s^2+4t^2}$. Inverting this relation produces an effective potential with the same density. The interacting and auxiliary wave functions need not agree. Hellmann–Feynman independently checks $\partial E_0/\partial\Delta v=n_L-1$ against finite differences.

**Obtain the dot population for unequal contact rates**

Take $r_S=3r_D$, $N_S=1.6$, $N_D=0.2$. Continuity yields $N=(3\times1.6+0.2)/4=1.25$. Both net currents are $1.05q r_D$. Using an arithmetic mean0.9 would violate continuity: rate weights matter. If the spectrum depends on this population, these target populations must be recomputed at the self-consistent energy.

**Why is a charge gap not a small differential capacitance formula?**

Between discrete addition thresholds, a zero-temperature isolated dot can have fixed integer population while its allowed reservoir chemical potential varies. A differential smooth-DOS approximation gives zero response there, whereas the next electron costs a finite addition energy involving level spacing and charging. One should use finite differences of many-body energies or charge-state probabilities rather than divide by a nonexistent smooth point DOS.

**Does the exact density make an approximate orbital gap exact?**

No. The existence of a density functional is a ground-state statement. An auxiliary independent-particle spectrum can reproduce the density while its excitation and addition-energy differences differ from those of the interacting system. The dimer demonstrates density matching without identifying the two Hamiltonians; it does not calculate a continuum exchange–correlation functional.

**Find the conduction onsets for both bias polarities with asymmetric capacitances**

Use Section 3 with no gate, $V_S=0$, $C_S=3$ aF and $C_D=1$ aF, so $\eta=C_D/(C_S+C_D)=0.25$. Ignore charge feedback and broadening. Put the LUMO $\Delta=0.1$ eV above $\mu_S$ and the HOMO $\Delta_H=0.2$ eV below it. A level conducts once it lies between $\mu_S$ and $\mu_D$.

For positive $V_{DS}$, $\mu_D=\mu_S-qV_{DS}$ and every level falls by $q\eta V_{DS}$. The LUMO reaches $\mu_S$ when $\eta V_{DS}=\Delta/q$, at 0.4 V. The HOMO reaches $\mu_D$ when $(1-\eta)V_{DS}=\Delta_H/q$, at 0.2667 V. The HOMO therefore conducts first, at +0.267 V. For negative bias, write $V_{DS}=-|V|$: now $\mu_D=\mu_S+q|V|$ and the levels rise by $q\eta|V|$. The LUMO enters the window when $(1-\eta)|V|=\Delta/q$, at 0.1333 V. The HOMO reaches $\mu_S$ when $\eta|V|=\Delta_H/q$, at 0.8 V. Conduction starts at −0.133 V through the LUMO.

The onsets differ by a factor of two between polarities, and different orbitals carry the first current. With symmetric capacitances, $\eta=0.5$, both polarities start at 0.2 V through the LUMO. Capacitive asymmetry alone can therefore make a molecule with symmetric tunnel rates rectify. A designer who wants a symmetric current–voltage curve has to equalize the electrostatic coupling of the two contacts, not only their tunnel rates. A brute-force scan of the window conditions over 1000 biases reproduces all four thresholds. Charge feedback, which adds $q^2\Delta N/C_\Sigma$ once current flows, shifts each onset and is omitted here.

**Show that the rate and coherent high-bias currents agree, then add strong Coulomb blockade**

Take $\Gamma_S=1$ meV and $\Gamma_D=0.25$ meV with $\Gamma_i=\hbar r_i$, so $r_S=1.519\times10^{12}$ s⁻¹ and $r_D=3.798\times10^{11}$ s⁻¹. Section 4's high-bias rate result for two independent spin states is $I=2qr_Sr_D/(r_S+r_D)=97.37$ nA. The coherent resonant-level transmission integrates over all energies to $\int\mathcal T\,dE=2\pi\Gamma_S\Gamma_D/(\Gamma_S+\Gamma_D)$. Multiplying by $2q/h$ gives $(2q/\hbar)\Gamma_S\Gamma_D/(\Gamma_S+\Gamma_D)$, which is the same 97.37 nA. When rates and widths describe the same coupling, the two models agree at high bias, where the whole Lorentzian lies inside the window. Their populations relax with the time $1/(r_S+r_D)=0.527$ ps.

Now forbid double occupancy, the strong-blockade limit mentioned in Section 4. The dot has three states: empty, one spin-up electron, one spin-down electron. At high bias the source fills the empty dot at rate $2r_S$, because either spin may enter, and the drain empties an occupied dot at rate $r_D$. Steady state requires $2r_SP_0=r_D(P_\uparrow+P_\downarrow)$ with $P_0+P_\uparrow+P_\downarrow=1$, which gives

$$I=qr_D(P_\uparrow+P_\downarrow)=\frac{2qr_Sr_D}{2r_S+r_D}=54.09\ \mathrm{nA}.$$

This is 0.556 of the noninteracting value. A direct null-space solution of the three-state rate matrix gives the same current. The interaction leaves each contact rate unchanged. It removes the configurations in which a second electron could enter while the first is still present. The blockade factor depends on the rate asymmetry: if $r_S\gg r_D$, the dot is almost always occupied and the current tends to $qr_D$, half of the noninteracting $2qr_D$. The result also shows that a measured current cannot be mapped to $\Gamma_S$ and $\Gamma_D$ without first knowing which charge states are allowed.

**Invert the dimer density to its Kohn–Sham potential and compare the gaps**

For two electrons on two sites with hopping $t$ and no interaction, the bonding orbital of $\begin{pmatrix}\Delta v_s/2&-t\\-t&-\Delta v_s/2\end{pmatrix}$ has left-site weight $(1-\Delta v_s/\sqrt{\Delta v_s^2+4t^2})/2$. Double occupancy gives the formula of Section 9, $n_L=1-\Delta v_s/\sqrt{\Delta v_s^2+4t^2}$. Set $y=1-n_L$ and solve: $\Delta v_s=2ty/\sqrt{1-y^2}$. Every density with $0<n_L<2$ has exactly one such potential.

Now take the interacting dimer with $t=1$, $U=4$ and $\Delta v=1$. In the singlet basis of doubly occupied left, doubly occupied right and the one-per-site singlet, the Hamiltonian is $\begin{pmatrix}U+\Delta v&0&-\sqrt2t\\0&U-\Delta v&-\sqrt2t\\-\sqrt2t&-\sqrt2t&0\end{pmatrix}$. Its ground state has $E_0=-0.8595$ and $n_L=0.9363$. A noninteracting dimer at the same $\Delta v=1$ would give $n_L=0.5528$. The repulsion suppresses double occupancy and keeps the density close to one per site. The inversion formula gives $\Delta v_s=0.1277$, about 0.128 of the true $\Delta v$, so the auxiliary system needs a much weaker site asymmetry to reproduce the same density. A finite-difference derivative of $E_0$ equals $n_L-1$ to $10^{-6}$, which checks the density by Hellmann–Feynman.

The auxiliary system matches the density exactly, but its orbital gap is $\sqrt{\Delta v_s^2+4t^2}=2.004t$. The interacting system's lowest excitation is a triplet at $0.8595t$ above the ground state, and its first singlet excitation lies $4.285t$ above it. The Kohn–Sham gap matches neither. This is the third worked check above in numbers: an exact density does not make the auxiliary spectrum an exact excitation spectrum. In this dimer, which can be solved exactly, the difference comes entirely from the interaction $U$, the part that an approximate exchange–correlation functional must model.

[The reproducible lab](../scripts/dot_dft_lab.py) and [receipt](../dot-dft-checks.json) retain the31 self-consistent dot points, independent population relaxation,41 exact interacting/auxiliary density comparisons, and finite-difference energy derivative checks. The Lorentzian integral is transformed to an infinite-tail angular quadrature, with a separate finite-range adaptive-integral comparison and its stated truncation tolerance.

## 10. Reassemble the course [L60 56:38](https://www.youtube.com/watch?v=rqaZevuODsk&t=3398s)

The closing lecture retraces a connected modeling chain: scaling motivates quantum states; confinement and periodicity determine spectra; DOS and modes count distinct aspects of those spectra; reservoirs supply Fermi occupations; coupling supplies transmission, broadening and directional populations; conservation fixes current and heat. Real subbands, scattering and thermal averaging determine which simplifications survive. Electrostatics then closes the charge–potential feedback, with geometry and quantum capacitance competing for control. Strain changes bands and scattering; temperature introduces energy-selective heat and charge forcing; few-state dots make charging and self-consistency unavoidable. DFT moves one level earlier to compute electronic structure from a Hamiltonian.

A useful independent research exercise is to connect all three closures on one toy device: obtain a confinement spectrum from Schrödinger–Poisson, compute particle/heat moments from its transmission, and solve the charging root under two reservoir biases. Track which quantities are ground-state inputs, which are nonequilibrium occupations, and which are electrostatic boundary data. A solver that passes one closure does not automatically validate the others. All60 lectures now have authored topic coverage across the course reader; the retained QA records distinguish mathematical/numerical checks from the audiovisual and independent expert reviews that have not been performed.

Complete retained-caption source coverage through the end of L60, with worked continuities, explicit corrections and bounded research support. [Return to course contents](../index.html) · [Validation and limitations](https://github.com/az9713/nptel-nanoscale-devices-notes/blob/main/QA.md).
