LECTURES 28–32 · CALCULATING MEASURABLE TRANSPORT

# Resistance, Fermi integrals, and mobility

A normalized special function turns thermal state counting into a controlled calculation; an apparent mobility remains a device extraction.

Source spine: [L28](https://www.youtube.com/watch?v=YzvCGlEA4AE), [L29](https://www.youtube.com/watch?v=1FMZOrpl4hA), [L30](https://www.youtube.com/watch?v=6qyV7N-cMT0), [L31](https://www.youtube.com/watch?v=wLkWLYSqJec), and [L32](https://www.youtube.com/watch?v=AoqjeNbtW2w). Their official captions were read sequentially. Explicit normalization, derivative domains, a scattering-law example and a counterexample to unrestricted mobility averaging extend the source calculation.

## Predict resistance from sheet density

A wide ballistic 2D channel has width 1 μm, sheet density $n_s=10^{16}$ m⁻², one isotropic valley and twofold spin degeneracy. At zero temperature, $k_F=\sqrt{2\pi n_s}=2.5066\times10^8$ m⁻¹, so its smooth orbital mode count is $Wk_F/\pi=79.79$. The ideal two-terminal conductance is about 6.182 mS and resistance 161.75 Ω. Fractional continuum counting is reasonable here because many transverse modes fit; a narrow few-mode channel needs the discrete sum.

At 300 K with effective mass $0.2m_e$, holding the same density requires a temperature-dependent chemical potential. Thermal broadening then changes the answer even if every incident mode still transmits perfectly. We will determine this chemical potential from the population rather than silently holding both density and chemical potential fixed.

## 1. Count a Fermi disk with one boundary convention [L29 06:19](https://www.youtube.com/watch?v=1FMZOrpl4hA&t=379s)

Use a large periodic sheet of area $A=LW$ for continuum state counting. Each wave vector occupies area $(2\pi/L)(2\pi/W)=(2\pi)^2/A$ in the full $k_x,k_y$ plane. With spin degeneracy $g_s=2$ and $g_v$ equivalent valleys, all states inside a disk of radius $k_F$ give

$$n_s=\frac{g_sg_v\pi k_F^2}{(2\pi)^2}=\frac{g_vk_F^2}{2\pi},\qquad \frac{M(E_F)}W\approx\frac{g_vk_F}{\pi}=\sqrt{\frac{2g_vn_s}{\pi}}.$$

The disk contains distinct traveling states with positive and negative wave vectors. An alternative hard-wall standing-wave calculation uses only the positive quadrant with spacings $\pi/L,\pi/W$. Both give the same leading continuum count; combining a full disk with positive-quadrant cell areas overcounts states. The geometric interpretation of a cell is state density in reciprocal space, not an impenetrable physical area occupied by an electron.

For equivalent valleys the density formula and the mode formula both carry valley multiplicity, so eliminating $k_F$ leaves a square root of $g_v$. If valley edges or masses differ, solve population and mode sums for each valley. The often-used single-valley formula is not invariant under arbitrary hidden degeneracy.

At zero temperature and ideal transmission, $G=G_0M(E_F)$ and $R=G_0^{-1}/M(E_F)$. A spin-degenerate single perfectly open mode has resistance $h/(2q^2)\approx12.906$ kΩ, and additional perfect modes conduct in parallel. This is not a universal lower bound on the conductance of a nonideal one-mode device: imperfect transmission can make its conductance arbitrarily small. Quantized plateaus require resolved thresholds and suitable contacts; thermal smearing and partial transmission round them.

## 2. Define the Fermi integral before using it [L30 05:50](https://www.youtube.com/watch?v=6qyV7N-cMT0&t=350s)

Write $x=(E-E_c)/(k_BT)$ for dimensionless energy and $\eta=(\mu-E_c)/(k_BT)$ for reduced chemical potential. They are different variables: $x$ is integrated over and $\eta$ is an argument of the answer. For real $j>-1$, use the normalized complete Fermi–Dirac integral

$$F_j(\eta)=\frac{1}{\Gamma(j+1)}\int_0^\infty\frac{x^j}{1+e^{x-\eta}}\,dx.$$

The normalization matters. Some tables omit $\Gamma(j+1)$; moving a formula between conventions changes its prefactor. Euler's gamma function satisfies $\Gamma(z+1)=z\Gamma(z)$, $\Gamma(1)=1$, $\Gamma(1/2)=\sqrt\pi$, and $\Gamma(3/2)=\sqrt\pi/2$. Thus $F_{1/2}=(2/\sqrt\pi)\int\sqrt{x}f\,dx$ and $F_{-1/2}=(1/\sqrt\pi)\int x^{-1/2}f\,dx$. The lower-limit singularity of the latter is integrable.

For $j>0$, differentiation under the integral and integration by parts give

$$\frac{dF_j}{d\eta}=-\frac{1}{\Gamma(j+1)}\int_0^\infty x^j\frac{\partial f}{\partial x}\,dx=\frac{j}{\Gamma(j+1)}\int_0^\infty x^{j-1}f\,dx=F_{j-1}.$$

The boundary term vanishes because $j>0$ at the lower limit and $f$ decays exponentially at infinity. This proves the identity needed here, $F_{1/2}'=F_{-1/2}$. Applying the same ordinary integral formula to $F_{-3/2}$ would diverge; identities for lower orders require an extended definition. At order zero, direct integration gives $F_0(\eta)=\ln(1+e^\eta)$ and $F_0'=1/(1+e^{-\eta})$. State the domain instead of treating the derivative rule as unrestricted formal manipulation.

When $\eta\ll-1$, expand the occupation as $e^{\eta-x}-e^{2(\eta-x)}+\cdots$. Integration yields $F_j=e^\eta-e^{2\eta}/2^{j+1}+\cdots$. The leading term is independent of order only because of gamma normalization. Nondegenerate statistics mean low occupancy of the relevant band states, not simply that dopant atoms are physically far apart. Gate-induced density, temperature, band structure and incomplete ionization can all change the statistical regime.

## 3. Derive the finite-temperature ballistic conductance [L29 19:35](https://www.youtube.com/watch?v=1FMZOrpl4hA&t=1175s)

For a wide 2D parabolic band, write $M(E)=C\sqrt{E-E_c}$ above its edge, with $C=g_vW\sqrt{2m^*}/(\pi\hbar)$. Suppose this spectrum is held fixed while taking the linear-response derivative. Since $-\partial f/\partial E=\partial f/\partial\mu$, the dimensionless thermal mode average becomes

$$\begin{aligned}\overline M&=\int_{E_c}^{\infty}M(E)(-\partial_E f)\,dE\\&=C\sqrt{k_BT}\frac{d}{d\eta}\int_0^\infty\frac{x^{1/2}}{1+e^{x-\eta}}\,dx\\&=C\sqrt{k_BT}\,\frac{\sqrt\pi}{2}F_{-1/2}(\eta),\qquad G_{\rm bal}=G_0\overline M.\end{aligned}$$

Both the integral and derivative bring powers of $k_BT$: $dE=k_BT\,dx$, the square root contributes $(k_BT)^{1/2}$, and $\partial_\mu=(k_BT)^{-1}\partial_\eta$. Their net factor is $(k_BT)^{1/2}$. Checking these powers prevents the dimensional error of treating differentiation with respect to a dimensionless argument as differentiation with respect to energy.

This result holds for any $\eta$ within the parabolic continuum model. Writing $C\sqrt{k_BT}$ as the mode function evaluated at kinetic energy $k_BT$ is an algebraic factorization, not an assumption that all electrons have exactly that energy. The Fermi integral retains the complete distribution. In the nondegenerate regime, the population has an exponential high-energy tail rather than a strict cutoff at one or two $k_BT$.

The equilibrium sheet population follows a separate integral with the constant spin-included DOS $g_{2D}=g_vm^*/(\pi\hbar^2)$:

$$n_s=g_{2D}k_BT F_0(\eta)=\frac{g_vm^*k_BT}{\pi\hbar^2}\ln(1+e^\eta).$$

At prescribed density invert this expression to obtain $\eta=\ln[\exp(n_s/(g_{2D}k_BT))-1]$, using stable numerical variants for very small or large arguments. At prescribed chemical potential, calculate density instead. An electrostatically gated device may require solving both charge and potential self-consistently; neither control condition should be assumed without specifying the circuit.

For the running example, the lab finds $\eta\approx-0.530$ and $G\approx3.398$ mS at 300 K, giving resistance about 294.3 Ω; the retained numerical receipt supplies the full values. The difference from the zero-temperature prediction is thermal redistribution at fixed density, rather than an added collision resistance. The chemical potential lies only about 0.530 $k_BT$ below the band edge, so replacing the thermal kernel by a delta function is poorly controlled.

![Normalized Fermi integral approaches the Boltzmann exponential only at negative reduced chemical potential; fixed-density ballistic conductance decreases with temperature in this parabolic model](../assets/fermi-transport.svg)

Left: exact normalized $F_{-1/2}$ versus its nondegenerate approximation. Right: direct fixed-density ballistic conductance in one parabolic 2D valley, normalized to its zero-temperature value. The model holds density, mass, width and ideal transmission fixed; it does not include temperature-dependent scattering or band shifts.

## 4. Average scattering with the modes that carry current [L31 19:32](https://www.youtube.com/watch?v=wLkWLYSqJec&t=1172s)

In the long diffusive limit, $G=G_0L^{-1}\int M(E)\lambda(E)W_T(E)dE$. Define a normalized positive mode-weighted distribution $p_M(E)=M(E)W_T(E)/\overline M$, provided $\overline M>0$. Then

$$\langle\lambda\rangle_M=\frac{\int\lambda M W_TdE}{\int M W_TdE},\qquad G_{\rm diff}=G_{\rm bal}\frac{\langle\lambda\rangle_M}{L}.$$

This is not the same as an unweighted arithmetic average of free paths or an occupation-weighted average over the entire electron gas. Transport weighs density, directionality and the response window. At zero temperature a smooth spectrum samples $\lambda(\mu)$; at finite temperature several energies can matter.

For an explicit model let $\lambda(E)=\lambda_0x^r$, with $\lambda_0$ energy-independent at the chosen temperature. In the nondegenerate regime, $MW_TdE$ is proportional to $x^{1/2}e^{-x}dx$. Thus

$$\langle\lambda\rangle_M=\lambda_0\frac{\Gamma(r+3/2)}{\Gamma(3/2)},\qquad r>-3/2.$$

For $r=0$ the average is exactly $\lambda_0$; for $r=1$ it is $3\lambda_0/2$. At arbitrary degeneracy and $r>-1/2$, integration by parts gives $\lambda_0\Gamma(r+3/2)F_{r-1/2}/[\Gamma(3/2)F_{-1/2}]$. More singular exponents require direct integrability and boundary checks rather than blindly extending that manipulation.

The lecture uses a constant-free-path acoustic-phonon example. Treat it as a specified effective scattering law, not a dimension-independent theorem about every acoustic phonon mechanism. Dispersion, dimensionality, deformation-potential coupling, temperature and screening determine the actual energy dependence. Since this source segment does not derive microscopic scattering rates, these notes retain $\lambda(E)$ as an input rather than inventing a material-specific value.

For constant $\lambda$, the finite-length factor $\lambda/(L+\lambda)$ can be pulled outside the thermal integral at any temperature. For energy-dependent $\lambda$, it generally cannot: averaging and the nonlinear transmission function do not commute.

## 5. Separate apparent mobility from a material parameter [L32 10:21](https://www.youtube.com/watch?v=AoqjeNbtW2w&t=621s)

Define a two-terminal apparent mobility by fitting the measured small-bias conductance to $G=q n_s\mu_{\rm app}W/L$. This definition gives

$$\mu_{\rm app}=\frac{GL}{qn_sW}=\frac{2qL}{hn_sW}\int M(E)\mathcal T(E)W_T(E)dE.$$

Its units are m²/(V·s). In the ballistic limit, $G$ is independent of $L$ at fixed width and spectrum, so $\mu_{\rm bal}\propto L$. A shorter ideal ballistic channel can have a smaller extracted mobility while retaining the same two-terminal conductance. That is a property of this extraction, not evidence of more microscopic scattering.

For a nondegenerate wide 2D gas, dividing the ballistic conductance by its population gives $\mu_{\rm bal}=qL/\sqrt{2\pi m^*k_BT}$. In a long diffusive gas, $\mu_{\rm diff}=\sigma_\square/(qn_s)$, which reduces under the usual parabolic relaxation-time assumptions to $q\tau_m/m^*$. Here $\tau_m$ is a momentum relaxation time; a transit time and a generic collision interval cannot be substituted without their angular conventions.

When $\lambda$ is constant over the relevant energies, $G=G_{\rm bal}\lambda/(L+\lambda)$ implies

$$\frac1{\mu_{\rm app}}=\frac1{\mu_{\rm bal}}+\frac1{\mu_{\rm diff}},\qquad \mu_{\rm diff}=\mu_{\rm bal}\frac\lambda L.$$

This reciprocal addition is exact for constant $\lambda$, and also for a single zero-temperature energy with a well-defined free path. It is not generally exact after separately averaging an energy-dependent free path. For two equally weighted energy groups with lengths 1 and 9 in common units, and channel length 3, the true mean of $L\lambda/(L+\lambda)$ is $(0.75+2.25)/2=1.5$. Inserting their average length 5 gives $15/8=1.875$, a 25% overestimate. A common positive mobility prefactor multiplies both numbers.

More generally $L\lambda/(L+\lambda)$ is concave in positive $\lambda$, so Jensen's inequality bounds the true average from above by the value at the mean. The retained L32 captions present reciprocal addition without this averaging qualification; the notes state the condition and give a reproducible counterexample. This is a limitation of the captioned formula's unrestricted interpretation, not a claim about unseen lecture annotations.

## 6. Resistance does not locate dissipation [L32 23:54](https://www.youtube.com/watch?v=AoqjeNbtW2w&t=1434s)

The source closes by returning to the original puzzle: a ballistic conductor has finite resistance without collisions inside the channel. The contacts inject different distributions and re-equilibrate the particles they absorb. For a transmitted electron at energy $E$ between $\mu_D$ and $\mu_S$, drain relaxation accounts for $E-\mu_D$ and the source-side hole accounts for $\mu_S-E$. Their sum is $\mu_S-\mu_D=qV$. Multiplying by net transfer rate gives $IV$.

The same total electrical power law therefore coexists with different spatial heat distributions. Elastic scattering changes momentum and transmission but does not necessarily transfer electron energy to the lattice at the scattering point. Contact heat, local electrostatic drop and a local electrochemical voltage probe are distinct observables. The next module develops their energy-resolved accounting and the real transverse subbands that modify the preceding ideal-dimensional formulas.

## 7. Solved exercises and computational checks

**Derive the density scaling and compare degeneracies**

For one valley, $G\propto W\sqrt{n_s}$ at zero temperature. Quadrupling density doubles conductance; it does not quadruple it. At fixed total density, changing from one to four equivalent valleys also doubles the continuum mode count because $M/W=\sqrt{2g_vn_s/\pi}$. These statements assume equivalent isotropic valleys, many modes, and no change in transmission.

**Evaluate a nondegenerate Fermi-integral error**

For $F_{-1/2}$ the expansion is $e^\eta-e^{2\eta}/\sqrt2+\cdots$. At $\eta=-3$, the first relative correction is approximately $-e^{-3}/\sqrt2=-3.52\%$. Thus merely placing the chemical potential three thermal energies below the edge does not make the exponential approximation exact. If percent accuracy matters, evaluate the integral or bound the next terms.

**Remove an integrable singularity before quadrature**

In $F_{-1/2}$ substitute $x=t^2$. Then $x^{-1/2}dx=2dt$, so $F_{-1/2}=(2/\sqrt\pi)\int_0^\infty[1+e^{t^2-\eta}]^{-1}dt$. This is smooth at the lower limit. The lab compares this formula with direct conductance-kernel quadrature and a centered derivative of $F_{1/2}$ at five reduced chemical potentials. Agreement tests normalization and the derivative identity through independently arranged expressions.

**A long channel with two free-path classes**

With equal current-window weights, $\lambda_1=20$ nm, $\lambda_2=200$ nm and $L=2$ μm, the exact mean transmission is $[20/2020+200/2200]/2=0.050405$. The long-channel approximation uses mean free path 110 nm and gives 0.055, about 9.12% larger. Even though the channel is 100 times the shorter free path, it is only ten times the longer one; assess the approximation over the conducting distribution rather than one representative number.

**Derive the nondegenerate ballistic mobility and evaluate it**

Section 5 stated $\mu_{\rm bal}=qL/\sqrt{2\pi m^*k_BT}$ without derivation. Start from its definition $\mu_{\rm app}=GL/(qn_sW)$ with ideal transmission. Section 3 gives $G_{\rm bal}=G_0C\sqrt{k_BT}(\sqrt\pi/2)F_{-1/2}(\eta)$ with $C=g_vW\sqrt{2m^*}/(\pi\hbar)$, and $n_s=[g_vm^*/(\pi\hbar^2)]k_BTF_0(\eta)$. In the nondegenerate limit both Fermi integrals reduce to $e^\eta$, which cancels, and so do $g_v$ and $W$:

$$\mu_{\rm bal}=\frac{2q^2}{h}\,\frac{\sqrt{2m^*}}{\pi\hbar}\,\frac{\sqrt\pi}{2}\,\frac{\pi\hbar^2}{m^*}\,\frac{L}{q\sqrt{k_BT}}=\frac{qL}{\sqrt{2\pi m^*k_BT}}.$$

The last step uses $h=2\pi\hbar$ and $\sqrt{2m^*}\sqrt\pi/(2\pi m^*)=1/\sqrt{2\pi m^*}$. The result is proportional to length and contains no scattering parameter.

For $m^*=0.2m_e$ at 300 K, $\mu_{\rm bal}=2327$ cm²/(V·s) at $L=100$ nm and 232.7 cm²/(V·s) at $L=10$ nm. A separate check evaluates $G_{\rm bal}L/(qn_sW)$ with the full Fermi integrals at $\eta=-8$ and agrees within 0.2%. Now combine it with a diffusive mobility of 300 cm²/(V·s) using the reciprocal rule, which is exact for constant $\lambda$: $\mu_{\rm app}=1/(1/2327+1/300)=265.7$ cm²/(V·s) at 100 nm. The implied backscattering length is $\lambda=L\mu_{\rm diff}/\mu_{\rm bal}=12.9$ nm, so this channel is diffusive and the 11% reduction from 300 comes from the contact term. At $L=10$ nm the same material gives $\mu_{\rm app}=1/(1/232.7+1/300)=131.0$ cm²/(V·s), 0.437 of the 300 cm²/(V·s) diffusive value, with no extra scattering. A short-channel mobility measurement that is lower than the long-channel value is therefore not, by itself, evidence of degraded material.

**A three-dimensional ballistic conductor has a length-dependent apparent conductivity**

L28 began from the classical forms $R=\rho L/A$ in 3D, $R=L/(\sigma_\square W)$ in 2D and $R=L/\sigma_{1D}$ in 1D, each with a supposedly length-independent material constant. Test the 3D case with a ballistic conductor. For one isotropic valley with two spins, the zero-temperature density is $n=k_F^3/(3\pi^2)$, and the continuum mode count derived in [module 21–23, Section 4](module-21-23.html#dimensions), is $M/A=k_F^2/(4\pi)$. Eliminating $k_F$ gives $G=G_0A(3\pi^2n)^{2/3}/(4\pi)$, which does not depend on $L$.

Take $n=10^{26}$ m⁻³ and a 10 nm × 10 nm cross section. Then $k_F=1.436\times10^9$ m⁻¹, $M\approx16.41$, $G=1.271$ mS and $R=786.6$ Ω. An experimenter who insists on $R=\rho L/A$ extracts $\sigma=GL/A=2.54\times10^5$ S/m at $L=20$ nm and $2.54\times10^6$ S/m at $L=200$ nm. The "material constant" changes by the factor of ten in length, which shows that the classical form does not apply to this conductor. The same argument holds in 1D and 2D, where $G$ again depends on mode count rather than length.

The continuum count is itself only an estimate in so small a cross section. Counting hard-wall pairs $(i\pi/10\,{\rm nm})^2+(j\pi/10\,{\rm nm})^2<k_F^2$ at the same $k_F$ gives 13 modes, not 16.41. Confinement also changes the relation between $n$ and $\mu$, so a precise prediction requires the subband sums of the next module.

The [Fermi transport lab](../scripts/fermi_transport_lab.py) retains [numerical values and assertions](../fermi-transport-checks.json). It verifies gamma normalization and the derivative identity with independent quadratures, solves the fixed-density example, and checks the mobility counterexample. The source's bottom-up transport perspective is developed in the primary [Purdue course notes](https://courses.edx.org/asset-v1%3APurdueX%2Bnano530x%2BT12016%2Btype%40asset%2Bblock/LNS_Notes_Combined.pdf); our explicit integral derivation fixes the convention used throughout this reader.

Provenance: complete official captions L28–32; caption self-review, with original derivations, numerical tests and exercises. No independent domain-expert or audiovisual review claimed. [Course contents](../index.html)

[Next module](module-33-34.html) · [Markdown source](module-28-32.md) · [Source coverage](../source-map.html)
