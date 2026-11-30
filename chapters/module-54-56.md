LECTURES 54–56 · GEOMETRY AND BAND STRUCTURE AS DESIGN VARIABLES

# Screening, confinement, and strained channels

Better gate control and faster injection require different masses, lengths, and boundary conditions to be kept separate.

All three complete official captions were read sequentially. The module follows geometric screening, double-gate thin-body charge control, quantization and valley splitting, strain engineering, and L56's transition to thermal forcing.

## Which silicon mass belongs in the confinement energy?

Consider a 5 nm hard-wall silicon film with its normal along a cubic valley axis. Use the lecture's illustrative longitudinal and transverse masses $m_l=0.9m_e$ and $m_t=0.19m_e$. Two valleys have the heavy mass normal to the interface and therefore lower confinement energies, while their in-plane transport mass is light. Heavy in the confined direction can thus coexist with fast in-plane injection. The words “heavy electrons” without an axis conceal the useful mechanism.

## 1. Distinguish Debye screening from geometrical drain control [L54 06:51](https://www.youtube.com/watch?v=iT8FBqGvxug&t=411s)

Linearizing the classical equilibrium carrier response around a neutral bulk gives $\nabla^2\delta\psi=\delta\psi/L_D^2$ away from a perturbing charge, with $L_D=\sqrt{\epsilon_s k_BT/[q^2(n_B+p_B)]}$. In an infinite uniform 3D medium the screened point-charge potential is $q_0e^{-r/L_D}/(4\pi\epsilon_sr)$. The exponential is an additional decay, not an exact radius beyond which the potential abruptly vanishes. Debye length scales as the inverse square root of mobile density; degenerate carriers require the appropriate compressibility in place of the Boltzmann response.

Geometrical screening instead concerns how gate boundaries intercept a drain-induced electrostatic perturbation. Thinner bodies and gates on more sides can reduce its penetration toward the source. Bulk, single-gate SOI, symmetric double-gate, fin and gate-all-around geometries therefore require different boundary problems; the number of gate faces alone does not determine a universal ranking independent of dimensions and dielectric properties. The source's channel-length-above-three-screening-lengths guideline is a design heuristic, not a sharp physical law.

A thin, approximately potential-uniform symmetric double-gate body gives an instructive scale. Integrating Laplace balance across film thickness $t_s$ and taking each oxide capacitance as $C_{\rm ox}$ yields $\epsilon_st_s\delta\psi_{xx}\approx2C_{\rm ox}\delta\psi$, hence $\lambda_{\rm geom}\approx\sqrt{\epsilon_st_s/(2C_{\rm ox})}$. Drain disturbances then decay approximately exponentially along the channel. This averaging assumes weak transverse variation; it fails in the ideal infinitely strong gate-coupling limit, where the exact transverse eigenmodes, such as the previous strip's scale $t_s/\pi$, must be retained.

## 2. Derive the tied-double-gate charge relation [L55 07:50](https://www.youtube.com/watch?v=wkiRza9V5QQ&t=470s)

In a symmetric double-gate ultrathin undoped film with tied equal gates, each gate images half the total semiconductor sheet charge. Assuming a nearly uniform classical potential through film thickness $t_s$, intrinsic volume density $n_i$, and nondegenerate statistics gives

$$Q_s=q t_s n_i(e^{-u_s}-e^{u_s}),\qquad V_G-V_{FB}=\psi_s-\frac{Q_s}{2C_{\rm ox}},\qquad u_s=\frac{q\psi_s}{k_BT}.$$

The thickness factor is essential when $n_i$ is in m⁻³; omitting it produces volume charge rather than sheet charge. Alternatively define an intrinsic sheet reference $N_i=t_sn_i$ explicitly. Undoped means no appreciable ionized-dopant depletion term, not zero mobile charge. Below inversion, when differential mobile charge is small, $d\psi_s/dV_G\approx1$ and gate control can approach the ideal body factor. Quantum capacitance, traps, asymmetric gates and finite transverse potential variation can all move it away from exactly one.

In strong electron accumulation the same model gives negative charge increasing with surface potential, with the two oxide capacitances in parallel for tied-gate charge control. Fully depleted SOI and partially depleted SOI describe depletion relative to film thickness and doping; their distinction is not simply a synonym for “small” versus “large” physical transistor. Buried oxide, back gate and body contacts determine additional boundary conditions.

## 3. Solve both confinement models [L54 23:14](https://www.youtube.com/watch?v=iT8FBqGvxug&t=1394s)

A classical wavelength estimate with mean 3D kinetic energy $3k_BT/2$ gives $\lambda=h/\sqrt{3m^*k_BT}$. Its numerical value depends on the effective mass, distribution and dimensionality; a universal 6 nm wavelength should not be inferred for every channel. More directly, compare transverse level spacing with thermal energy, occupied Fermi energy and lifetime broadening. Observable subband structure requires the relevant energy and length scales to be resolved.

A hard-wall film has $\epsilon_n=\pi^2\hbar^2n^2/(2m_yt_s^2)$, $n=1,2,\ldots$. In an inversion layer a locally triangular potential $V(y)=qFy$ with hard wall at $y=0$ gives a different spectrum. Set $\ell=[\hbar^2/(2m_yqF)]^{1/3}$ and $z=y/\ell-\epsilon/(qF\ell)$. Schrödinger's equation becomes the Airy equation. The decaying solution is $\operatorname{Ai}(z)$; the interface boundary requires its argument there to be a zero. Thus

$$\epsilon_n=a_n\left(\frac{\hbar^2}{2m_y}\right)^{1/3}(qF)^{2/3},\qquad \operatorname{Ai}(-a_n)=0,\quad a_1\approx2.3381.$$

Triangular levels scale as $m_y^{-1/3}F^{2/3}$, unlike the box's $m_y^{-1}t_s^{-2}$. Replacing one by the other can be useful for a rough estimate but is not an exact equivalence. The lab independently discretizes the triangular Hamiltonian at 350 and700 points and compares the first three eigenvalues with Airy zeros. A full inversion-layer calculation couples these wave functions and their charge densities back to Poisson.

## 4. Keep confinement, DOS, and transport masses separate [L55 30:50](https://www.youtube.com/watch?v=wkiRza9V5QQ&t=1850s)

Near each silicon conduction minimum, a parabolic ellipsoid has $E-E_v=\hbar^2(k_x^2/m_x+k_y^2/m_y+k_z^2/m_z)/2$ measured relative to its valley center. The constant-energy surfaces close to, rather than exactly at, the minimum are ellipsoids. Two valleys aligned normal to a (100)-type interface have $m_y=m_l$; four in-plane valleys have $m_y=m_t$. Rotating the wafer or channel requires transforming the tensor, not relabeling one scalar mass.

Normal heavy-mass valleys form the lower, twofold “unprimed” ladder. The four normal-light-mass valleys form a higher “primed” ladder. For our 5 nm box, first thresholds are about16.71 and79.16 meV. Higher unprimed levels can lie among primed levels, so a single ground-state comparison does not settle all populations. Every ladder, spin and valley multiplicity must be counted once.

For transport along $x$ with free in-plane width direction $z$, a subband's spin-included sheet DOS is $g_vm_{\rm DOS}/(\pi\hbar^2)$ with $m_{\rm DOS}=\sqrt{m_xm_z}$. Its orbital modes per width scale as $g_v\sqrt{2m_z(E-E_n)}/(\pi\hbar)$, while nondegenerate injection speed uses $m_x$. Confinement uses $m_y$. These three masses enter different measurements and need not be numerically equal.

For unconfined, equally populated six valleys with equal momentum-relaxation time, the bulk conductivity mass obeys $1/m_c=(1/3)(1/m_l+2/m_t)$. With the chosen masses it is about0.258$m_e$. This is a population-weighted inverse mass, not the arithmetic mean of six masses. Confinement changes valley populations; different relaxation times require weighting conductivities separately.

## 5. Separate valley repopulation from scattering changes [L56 05:02](https://www.youtube.com/watch?v=CvrP9lCeW9s&t=302s)

The source discusses in-plane biaxial tensile strain, for example thin silicon coherently grown on a suitably relaxed SiGe template with a larger in-plane lattice spacing. Strain modifies band-edge energies and can modify curvature. In the illustrated orientation it increases the separation between lower twofold and upper fourfold valleys. More electrons then occupy valleys with favorable in-plane transport mass. Absolute common energy shifts are less relevant to this repopulation than relative valley offsets.

A general linear deformation-potential description is $\Delta E_v=\Xi_d\operatorname{tr}\boldsymbol\varepsilon+\Xi_u\hat n_v^T\boldsymbol\varepsilon\hat n_v$, with strain tensor $\boldsymbol\varepsilon$, valley axis $\hat n_v$, and material parameters $\Xi_d,\Xi_u$. This explains why hydrostatic and axis-selective strain have different effects, without inferring a tensor change from an unscaled band cartoon alone. Effective mass is determined by the energy Hessian; an ellipsoid sketch at an unspecified energy does not uniquely measure it.

At fixed total sheet density, valley populations follow $n_v=\sum_n[g_vm_{{\rm DOS},v}k_BT/(\pi\hbar^2)]\ln[1+e^{(\mu-E_{vn})/(k_BT)}]$. The chemical potential must be solved after shifting the edges. Occupancies of the twofold and fourfold groups are not universally equal before strain: thickness, density, masses and temperature decide. Our lab shifts the upper valleys by a chosen50meV while holding masses, total density and all relaxation times fixed, isolating repopulation from other effects.

In a diffusive device, altered intervalley phonon scattering can change mobility as well as the conductivity mass. Increased valley separation can suppress some transitions when their energy and phonon occupation constraints no longer favor them. It does not make every scattering channel vanish. In an already ideal ballistic channel, suppressed channel scattering cannot further raise a unit transmission; changed injection statistics, masses and charge must explain any additional current change.

The source distinguishes global strain from a template affecting the whole channel and local stressors near source/drain. Neither strain sign nor a universal percentage gain transfers unchanged between nMOS, pMOS, channel orientations and stress tensors. The primary [Thompson and colleagues' strained-channel technology report](https://doi.org/10.1109/IEDM.2002.1175779) provides a concrete historical device example; its measured gains are not assumed for our model. [Peacock and Robertson's high-permittivity interface study](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.92.057601) likewise illustrates why band offsets and bonding matter alongside dielectric capacitance.

![Airy quantized levels in a triangular inversion potential and a fixed-density shift toward normal-axis valleys when upper valley edges rise](../assets/confinement-strain.svg)

Left: a triangular-well calculation with heavy normal mass and a specified field. Right: fixed-density multivalley populations before and after a chosen upper-valley shift; no change in masses or scattering is included. This separates state repopulation from a claimed microscopic strain-mobility calculation.

## 6. Introduce temperature as an independent forcing variable [L56 24:40](https://www.youtube.com/watch?v=CvrP9lCeW9s&t=1480s)

L56 then returns to $f_L-f_R$ in the transport integral. A voltage changes reservoir electrochemical potentials; temperature changes the occupation width. At fixed chemical potential, $\partial_Tf=(E-\mu)(-\partial_Ef)/T$. With $\delta\mu=\mu_L-\mu_R$ and $\delta T=T_L-T_R$, first-order expansion gives $f_L-f_R=(-\partial_Ef)[\delta\mu+(E-\mu)\delta T/T]$. This solves the source's simultaneous-voltage-and-temperature homework and fixes the sign before discussing Seebeck coefficients.

A nonzero energy-resolved forcing does not guarantee a nonzero integrated charge current: contributions above and below $\mu$ can cancel. Exact electron–hole symmetry gives such cancellation, but an intrinsic semiconductor is not automatically exactly symmetric in its transmission, masses and scattering. The next module derives the energy moments that decide charge and heat flow.

## 7. Solved checks

**Why can normal heavy valleys enhance in-plane transport?**

For the pair aligned along $y$, confinement uses $m_l$ so their threshold is low. Motion along $x$ uses $m_t$, so their thermal injection speed is large. Raising the other four valleys can favor this combination without assuming that every direction has become lighter. This is a tensor and occupancy effect.

**What changes when a box is twice as thick?**

Every box confinement threshold falls by four. A triangular well at unchanged field instead retains the same Airy energies; its parameter is field rather than a hard geometric width. Real devices can change both field and geometry, so separating these controls is necessary before comparing spectra.

**Translate a high-permittivity dielectric into equivalent oxide thickness**

A teaching dielectric with relative permittivity20 and physical thickness5nm has the same parallel-plate capacitance as silicon dioxide thickness $5(3.9/20)=0.975$nm. This equivalent oxide thickness says nothing by itself about tunneling barriers, interfaces or leakage; those are independent material inputs.

**Compare the two valley ladders in a triangular inversion well**

Take a uniform interface field $F=10^8$ V/m (1 MV/cm) and the two normal masses of Section 4. The Airy result $\epsilon_n=a_n(\hbar^2/2m_y)^{1/3}(qF)^{2/3}$, with $a_1=2.3381$ and $a_2=4.0879$, gives for the unprimed ladder ($m_y=m_l=0.9m_e$) $\epsilon_1=175.6$ meV and $\epsilon_2=306.9$ meV. For the primed ladder ($m_y=m_t=0.19m_e$) the lowest level is $\epsilon_1'=294.8$ meV. The length scales are $\ell=0.751$ nm and 1.261 nm, so the heavy-mass wave function sits closer to the interface.

Two comparisons follow. First, the ground-state splitting is $294.8-175.6=119.3$ meV, about $4.61k_BT$ at 300 K, against 62.45 meV for the 5 nm box of Section 4. Field confinement at 1 MV/cm therefore separates the ladders more strongly than this film, and it does so without any change in thickness. The splitting scales as $F^{2/3}$, so it grows as the gate drives more inversion charge. Second, the second unprimed level, 306.9 meV, lies above the first primed level. Population therefore cannot be computed from the two ground states alone. Every level below a few $k_BT$ above $\mu$ must be included with its multiplicity.

The assumption of a uniform field is the main limit. In real inversion the field decreases into the semiconductor as the electron charge is passed, and the wave functions must be solved with Poisson self-consistently. The triangular estimate is useful for scale and for the mass dependence $m_y^{-1/3}$, which is weaker than the box's $m_y^{-1}$.

**Size the body and oxide with the geometric screening length**

Section 1 gave $\lambda_{\rm geom}\approx\sqrt{\epsilon_st_s/(2C_{\rm ox})}$ for a symmetric double gate. Substituting $C_{\rm ox}=\epsilon_{\rm ox}/t_{\rm ox}$ gives

$$\lambda_{\rm geom}\approx\sqrt{\frac{\epsilon_s}{2\epsilon_{\rm ox}}\,t_st_{\rm ox}}.$$

The length depends on the product of the two thicknesses, weighted by the permittivity ratio. With $\epsilon_s/\epsilon_{\rm ox}=11.7/3.9=3$, $\lambda_{\rm geom}=\sqrt{1.5\,t_st_{\rm ox}}$. For $t_s=5$ nm and $t_{\rm ox}=1$ nm, $\lambda_{\rm geom}=2.74$ nm, and the source's three-length heuristic asks for $L\gtrsim8.22$ nm. For $t_s=10$ nm and $t_{\rm ox}=2$ nm, $\lambda_{\rm geom}=5.48$ nm and $L\gtrsim16.4$ nm. Halving both thicknesses halves the minimum length.

Two design judgments follow. Because only the product appears, a thinner oxide and a thinner body are interchangeable in this estimate; in practice oxide thinning is limited by tunneling and body thinning by variability and mobility loss. And a high-permittivity dielectric reduces $\lambda_{\rm geom}$ only through its equivalent oxide thickness, as the equivalent-oxide-thickness check above showed. Two caveats limit the formula. It averages the potential across the body, so as $t_{\rm ox}\to0$ it tends to zero, whereas the exact ideal-gate decay length stays at the strip scale $t_s/\pi=1.59$ nm for $t_s=5$ nm. For $t_s=5$ nm the formula already falls below that scale at $t_{\rm ox}\approx0.34$ nm, and the exact transverse mode takes over there. And the factor of three in the heuristic is a design convention, not a sharp limit.

**Which way does a temperature difference push electrons through one mode above the chemical potential?**

Section 6 gave $f_L-f_R=(-\partial_Ef)[\delta\mu+(E-\mu)\delta T/T]$. Let a single spin-degenerate mode open with unit transmission above an edge $E_c$, and define $x_c=(E_c-\mu)/(k_BT)$. Integrate both forcing terms over $E>E_c$. The voltage term gives $\delta\mu\int(-\partial_Ef)dE=\delta\mu\,f(x_c)$. The temperature term gives $k_B\delta T\,A(x_c)$, where integration by parts gives

$$A(x_c)=\int_{x_c}^{\infty}x\left(-\frac{df}{dx}\right)dx=x_cf(x_c)+\ln\!\left(1+e^{-x_c}\right),\qquad f(x)=\frac1{1+e^x}.$$

For $x_c=2$, $f=0.1192$ and $A=0.3653$. With $\delta\mu=0$ and the left reservoir hotter, the integrand is positive at every energy because every transmitted state lies above $\mu$. Electrons therefore flow from the hot reservoir to the cold one. No cancellation can occur, because the mode has no states below $\mu$ to send electrons the other way.

Zero current requires $\delta\mu=-k_B\delta T\,A/f$. The hot side's electrochemical potential must be lower by $k_BA/f$ per kelvin, that is $(k_B/q)A/f=264$ μV/K in voltage units, for $x_c=2$. The same ratio is 35.7 μV/K for $x_c=-2$, 119.5 μV/K for $x_c=0$ (exactly $2\ln2\,k_B/q$) and 517 μV/K for $x_c=5$. The open-circuit voltage per kelvin grows as the edge moves above $\mu$ because each transmitted electron carries more energy relative to $\mu$. The next module defines the Seebeck coefficient from this ratio with a declared current sign. A model with states on both sides of $\mu$ would need the full integral, and the result could cancel.

[The confinement/strain lab](../scripts/confinement_strain_lab.py) and [receipt](../confinement-strain-checks.json) retain grid refinement, Airy levels, valley populations, and the fixed-density equal-relaxation-time conductivity comparison. A larger realistic design prediction requires strain-dependent band and scattering inputs.

Complete L54–56 official caption reading, original Airy solution and multivalley lab, with model and source-access limits. No audiovisual or independent expert review claimed. [Course contents](../index.html)
