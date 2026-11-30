LECTURES 44–49 · LANDAUER TRANSPORT AT THE SOURCE BARRIER

# Ballistic injection and barrier charge

The reservoirs supply the velocity distribution. Electrostatics determines how that distribution fills the channel.

Source spine: L44–49, with exact links alongside the corresponding derivations. All six complete official captions were read sequentially, including the transition to MOS electrostatics at the end of L49. The source's nanowire homework is solved here as well as its two-dimensional injection model.

## What happens when the backward stream disappears?

Start with equal forward and backward populations at a source barrier. Increasing positive drain bias suppresses the backward population. At a rigid barrier the total mobile charge falls; at nearly fixed gate-controlled charge the barrier lowers so the source supplies additional electrons. Both situations can saturate net current without a bulk collision-limited velocity. Their different charge constraints also explain why two superficially similar normalized current curves can differ by a factor of two in their initial slope.

## 1. Specify the scattering framework and its approximations [L44 04:40](https://www.youtube.com/watch?v=SaKPdrIz6yo&t=280s)

For spin-degenerate elastic transport use $I_D=(2q/h)\int\sum_n\mathcal T_n(E)[f_S(E)-f_D(E)]dE$, with $q>0$ and $\mu_S-\mu_D=qV_{DS}$. Source and drain are maintained reservoirs, each with an internally relaxed distribution. Large contacts help justify that approximation, but equilibration also requires adequate relaxation and coupling to a circuit/thermal environment; particle number alone is not the entire criterion.

The course uses effective-mass bands, classical flight or backscattering pictures, and quantum state counting to build a semiclassical implementation of this framework. The Landauer formula itself is also a quantum-scattering result and can use transmission eigenvalues obtained from the Schrödinger equation or a Green function, as illustrated by [Büttiker’s phase-coherent conductance formulation](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.57.1761). Calling every use of it intrinsically classical would exclude interference and tunneling that the same formula can represent. It is our chosen transmission and electrostatic approximations that decide which quantum effects are retained.

A collisionless channel need not have perfect transmission if an abrupt interface or a quantum barrier reflects waves. Here “ideal ballistic MOSFET” additionally assumes unit transmission for accessible above-barrier modes, negligible source–drain tunneling below them, and suitable contacts. The L46 captions briefly say to set transmission to zero while writing the nonzero ballistic integral; the consistent ballistic choice is one, as the surrounding caption text also states.

The large-bias approximation $f_S-f_D\approx f_S$ is valid only over the energies weighted by transmitting modes when drain injection there is negligible. Deep below both chemical potentials, both occupations can equal one and their difference is zero even at a large bias. Merely increasing $\mu_S-\mu_D$ does not justify discarding $f_D$ over the entire energy axis.

The source-injection transmission ratio $F_+(L)/F_+(0)$ must refer to the flux originating in the specified source experiment, or to an excess population with appropriate drain boundary conditions. The total outgoing positive flux can also contain drain-origin particles after reflection. At near equilibrium, half the population moves in each direction because of directional symmetry, not because precisely half of all injected particles must backscatter. The earlier conserving two-stream derivation gives $\mathcal T=\lambda/(\lambda+L)$ with its defined backscattering length, and $\mathcal D=v_x^+\lambda/2$.

## 2. Derive the two averages in injection speed [L45 11:44](https://www.youtube.com/watch?v=EkibAhAj5WQ&t=704s)

At a fixed kinetic energy $\epsilon=E-E_b>0$ in an isotropic parabolic 2D subband, speed is $v(E)=\sqrt{2\epsilon/m^*}$. A right-moving population has angles $-\pi/2<\theta<\pi/2$. Uniform angular population averaging gives $v_x^+(E)=2v(E)/\pi$. The next average is over occupied states, with weight $g_{2D}(E)f(E)$, rather than over the small-signal Fermi response window.

$$v_+(\eta)=\frac{\int_{E_b}^\infty v_x^+(E)g_{2D}(E)f(E,\mu)dE}{\int_{E_b}^\infty g_{2D}(E)f(E,\mu)dE}=v_0\frac{F_{1/2}(\eta)}{F_0(\eta)},\quad v_0=\sqrt{\frac{2k_BT}{\pi m^*}},\quad \eta=\frac{\mu-E_b}{k_BT}.$$

The constant 2D DOS cancels. To check the prefactor, the numerator has $(2/\pi)\sqrt{2/m^*}(k_BT)^{3/2}\Gamma(3/2)F_{1/2}$, while the denominator has $k_BT F_0$. Since $\Gamma(3/2)=\sqrt\pi/2$, the result is exactly the displayed $v_0$ times the normalized-integral ratio. Valley multiplicity cancels only when all included valleys share the same relevant masses, edge and distribution; otherwise average their separate fluxes and populations.

In a nondegenerate population $F_j\approx e^\eta$, so $v_+\to v_0$. At 300 K and mass $0.2m_e$, this is approximately $1.203\times10^5$ m/s or $1.203\times10^7$ cm/s. It is not a universal injection-speed constant independent of mass and temperature. A current can flow while both incident populations remain nondegenerate; finite bias by itself does not invalidate Maxwell–Boltzmann statistics. The relevant test is small occupancy of the states that matter.

For a strongly degenerate 2D source, $F_{1/2}\sim4\eta^{3/2}/(3\sqrt\pi)$ and $F_0\sim\eta$. The zero-temperature right-moving population mean approaches $4v_F/(3\pi)$, with $v_F=\sqrt{2(\mu-E_b)/m^*}$. Increasing density can thus increase injection speed beyond its nondegenerate thermal value. This is the dependence on inversion density emphasized in L48.

Population weighting also differs from weighting crossing events. In a Maxwellian, the conditional positive population mean is $\sigma\sqrt{2/\pi}$, with $\sigma=\sqrt{k_BT/m_x}$, while the mean longitudinal speed among crossing events is $\sigma\sqrt{\pi/2}$. The extra factor of velocity in the event probability accounts for the difference. Use a density-weighted speed when multiplying a stored sheet population to obtain flux.

## 3. Derive current, local charge and net velocity together [L46 15:51](https://www.youtube.com/watch?v=E5ZzZr2N_1k&t=951s)

Focus on the top of a smooth barrier, with threshold $E_b$ and local spin-included 2D DOS $g=g_vm^*/(\pi\hbar^2)$. Write $N_{2D}=gk_BT$, in m⁻², and $\eta_i=(\mu_i-E_b)/(k_BT)$. For symmetric right/left capacity, unit above-barrier transmission and one transverse subband, the two directional populations are $n_+=N_{2D}F_0(\eta_S)/2$ and $n_-=N_{2D}F_0(\eta_D)/2$.

$$\begin{aligned}n_s&=\frac{N_{2D}}2[F_0(\eta_S)+F_0(\eta_D)],\qquad Q_n=-qn_s,\\ I_D&=\frac{qWN_{2D}v_0}{2}[F_{1/2}(\eta_S)-F_{1/2}(\eta_D)],\\ v_{\rm net}&=\frac{I_D}{qWn_s}=v_0\frac{F_{1/2}(\eta_S)-F_{1/2}(\eta_D)}{F_0(\eta_S)+F_0(\eta_D)}.\end{aligned}$$

The charge integral contains a sum and the current integral a difference. The first has order zero because DOS is constant; current has order one half because modes or DOS times longitudinal speed scale as $\sqrt{E-E_b}$. A small-bias derivative lowers that current-integral order to minus one half. These are the source's repeated Fermi-integral-order observations, with every normalization fixed.

$g$ is a local density per area and per energy near the barrier under the stated subband approximation. A rigorous nonuniform quantum device requires a local DOS or contact-resolved injectivities; a total channel DOS divided by its length need not reproduce the actual local population. Likewise the arithmetic average $(f_S+f_D)/2$ is a directional capacity statement here, not an assertion of local equilibrium at the midpoint chemical potential.

Define the source-only directed speed $v_{\rm inj,S}=v_0F_{1/2}(\eta_S)/F_0(\eta_S)$. Then the source's factorized net speed is

$$v_{\rm net}=v_{\rm inj,S}\frac{1-F_{1/2}(\eta_D)/F_{1/2}(\eta_S)}{1+F_0(\eta_D)/F_0(\eta_S)}.$$

This net speed is zero at equal reservoir chemical potentials, even though $v_{\rm inj,S}$ is positive. A positive-direction injection speed can be defined for an equilibrium reservoir; it is not itself the equilibrium net velocity. At large drain bias with negligible drain occupation above the barrier, $v_{\rm net}\to v_{\rm inj,S}$. With a fixed barrier, the current also loses explicit drain dependence. Bias-dependent charge, masses or barrier height can still change that limit.

## 4. Explain saturation with the normalized velocity distribution [L48 19:55](https://www.youtube.com/watch?v=A91244GAkLg&t=1195s)

For a nondegenerate parabolic band, inserting $E=E_b+m(v_x^2+v_y^2)/2$ into the occupation gives an unnormalized phase-space factor $e^{(\mu-E_b)/(k_BT)}e^{-m(v_x^2+v_y^2)/(2k_BT)}$. The prefactor controls particle density; it should not be called a normalized probability distribution without dividing by its integral. The normalized equilibrium 2D Maxwell density is $p_0=m\exp[-m(v_x^2+v_y^2)/(2k_BT)]/(2\pi k_BT)$.

At the barrier, use source occupation for $v_x>0$ and drain occupation for $v_x<0$. In the nondegenerate limit their relative amplitude is $a=e^{-qV_{DS}/(k_BT)}$. After integrating over $v_y$ and normalizing to fixed total population, the longitudinal density is $2g_\sigma(v_x)/(1+a)$ for positive $v_x$, and $2ag_\sigma(v_x)/(1+a)$ for negative $v_x$, where $g_\sigma$ is the normalized zero-mean Gaussian of width $\sigma$.

At zero bias both halves join into the full Gaussian. Increasing bias removes the negative half, while normalization under fixed total density increases the positive half. The mean tends to the positive-half Gaussian mean:

$$v_{\rm net}=v_0\frac{1-a}{1+a}=v_0\tanh\!\frac{qV_{DS}}{2k_BT}.$$

This is a saturation of the local population average at the injection barrier. An individual ballistic electron can continue accelerating downhill after crossing it; its entire trajectory is not clamped to $v_0$. Nor does a degenerate source necessarily share this nondegenerate limit. At small bias the same expression gives $v_{\rm net}\approx v_0qV_{DS}/(2k_BT)$. Matching it to an average-field extraction yields $\mu_B=qLv_0/(2k_BT)$, a length-dependent apparent mobility, not a microscopic collision time.

## 5. Solve the charge-compensation argument [L49 15:14](https://www.youtube.com/watch?v=m43gc3LSjck&t=914s)

The source observes that the positive-velocity distribution can increase as drain back-injection disappears. To quantify this, first impose the idealized boundary condition that gate-controlled total $n_s$ stays exactly fixed. If the equilibrium reduced potential is $\eta_0$, the biased barrier must satisfy

$$\frac12\left[F_0(\eta_S)+F_0(\eta_S-u)\right]=F_0(\eta_0),\qquad u=\frac{qV_{DS}}{k_BT}.$$

The left side increases monotonically with $\eta_S$, so there is a unique solution for this simple model. In the nondegenerate limit, $e^{\eta_S}=2e^{\eta_0}/(1+e^{-u})$. At large bias the source population doubles and the barrier shifts by $\Delta E_b=-k_BT\ln2$, about −17.92 meV at 300 K. This is the mathematical content of the compensation cartoon: a modest band shift can restore the population lost from one incident half-space.

At arbitrary degeneracy the large-bias solution obeys $F_0(\eta_\infty)=2F_0(\eta_0)$, or $\eta_\infty=\ln[\exp(2F_0(\eta_0))-1]$. Strong degeneracy can require a larger shift. The lab solves the finite-bias equation numerically at three initial populations and records the shifts.

A real finite-capacitance gate does not impose exact fixed charge. A simple self-consistent extension writes $E_b=E_{b,\rm bare}+q^2(n_s-n_{\rm ref})/C$, with sheet capacitance $C>0$ and energies in joules. Added electrons raise their electrostatic energy; removing backward-injected charge lowers it and recruits source carriers. Solving this equation together with the population integral determines how much charge compensation occurs. Its differential denominator contains $1+C_q/C$, where $C_q=q^2(-\partial n_s/\partial E_b)>0$, giving stable negative feedback in this model.

Separate this mobile-charge redistribution from direct geometrical drain coupling in $E_{b,\rm bare}$. Both can shift the barrier, but a measured finite-bias barrier shift is not by itself a clean extraction of parasitic lateral DIBL. The source's nearly gate-controlled charge construction is an instructive limiting case, not a substitute for Poisson boundary conditions.

![Backward Maxwellian velocities are suppressed under drain bias, and degenerate barrier velocities exceed the nondegenerate thermal value](../assets/ballistic-injection.svg)

Left: normalized longitudinal population distributions at fixed total density; the positive half increases as the negative half disappears. Right: exact Fermi-integral net velocity with a rigid source barrier at three degeneracies. The two panels deliberately have different stated charge constraints. Cartesian phase-space integration independently checks the right-panel moments.

## 6. Solve the nanowire extension [L47 24:13](https://www.youtube.com/watch?v=j1SUwxsJH7E&t=1453s)

For one spin-degenerate 1D orbital branch of threshold $E_b$, $M(E)=\Theta(E-E_b)$. Directly integrating the Fermi function gives

$$I_D^{1D}=\frac{2qk_BT}{h}\left[\ln(1+e^{\eta_S})-\ln(1+e^{\eta_D})\right].$$

The current now uses order zero, because a single 1D branch has a constant mode count. Its small-bias conductance is $(2q^2/h)f(E_b,\mu)$, approaching one conductance quantum when the branch is well open at low temperature. This derivative is an elementary logistic function; there is no need to insert a divergent ordinary integral of order minus one.

The spin-included 1D DOS per length is $g_1(E)=\sqrt{2m_x}(E-E_b)^{-1/2}/(\pi\hbar)$. Adding the two half-space occupations gives linear density and net speed

$$n_1=\frac{\sqrt{2m_xk_BT}}{2\sqrt\pi\hbar}\left[F_{-1/2}(\eta_S)+F_{-1/2}(\eta_D)\right],\qquad v_{\rm net}^{1D}=v_0\frac{F_0(\eta_S)-F_0(\eta_D)}{F_{-1/2}(\eta_S)+F_{-1/2}(\eta_D)}.$$

The product $qn_1v_{\rm net}^{1D}$ reproduces current. There is no width multiplier because $n_1$ already counts electrons per length. Multiple transverse branches and valleys add their individual densities and currents. The zero-temperature source-only population mean is $v_F/2$, differing from the 2D value $4v_F/(3\pi)$ because the occupied-state phase-space measure differs. This completes the source's assigned current/conductance/charge extension without borrowing a 2D DOS for a wire.

## 7. The electrostatic problem that remains [L49 25:51](https://www.youtube.com/watch?v=m43gc3LSjck&t=1551s)

The transport relations specify how given local thresholds are populated and carry current. To find those thresholds, solve charge and electrostatics together. L49 distinguishes fixed ionized-dopant charge from mobile electrons and holes, introduces the oxide/semiconductor surface potential $\psi_s$, and reduces the device first to a MOS capacitor before restoring source/drain effects. “Static” and “dynamic” in this context distinguish immobile and mobile carriers; they do not mean that a DC distribution of mobile electrons cannot be steady.

Gauss's law is $\nabla\cdot\mathbf D=\rho$, a divergence rather than a vector gradient. With $\mathbf D=\epsilon\mathbf E$ and $\mathbf E=-\nabla\psi$, Poisson's equation is $\nabla\cdot(\epsilon\nabla\psi)=-\rho$. Only for spatially constant scalar permittivity does it become $\nabla^2\psi=-\rho/\epsilon$. Boundary potentials and interface displacement conditions complete the problem; a charge distribution alone is insufficient to select a unique potential.

In a p-type body, positive gate bias initially repels holes and exposes negative ionized acceptors. As surface potential rises further, electron inversion becomes significant. With bulk potential reference zero, the local band edge is $E_c(y)=E_c(\infty)-q\psi(y)$. Bands bend downward when electrostatic potential rises. Surface potential is $\psi(0)$ at the oxide interface; deep-bulk potential provides its reference. The next module solves this relation rather than assuming that the inversion charge abruptly vanishes below threshold.

## 8. Worked checks and reproducibility

**Distinguish two different equilibrium averages**

At equilibrium $\eta_S=\eta_D$, so the numerator of $v_{\rm net}$ vanishes. Yet the source-only conditional speed $v_0F_{1/2}/F_0$ remains positive. One averages a signed distribution over both directions; the other conditions on positive direction. Confusing them would predict current in an unbiased conductor.

**Estimate a thermal compensation shift**

At 300 K in a nondegenerate fixed-charge channel, choose $V_{DS}=k_BT/q$, so $u=1$. The barrier shift is $-k_BT\ln[2/(1+e^{-1})]\approx-9.82$ meV. It approaches −17.92 meV only at much larger $u$. At that bias the normalized net speed is $\tanh(1/2)\approx0.4621$ of $v_0$.

**Check the wire's zero-temperature saturated current**

With $\mu_S-E_b=\Delta>0$ and $\mu_D<E_b$, the zero-temperature logarithmic limit gives $I_D^{1D}=2q\Delta/h$. The directed source population is $k_F/\pi$ per length including spin, and its conditional mean speed is $v_F/2$. Their product $q(k_F/\pi)(\hbar k_F/(2m_x))=q\Delta/(\pi\hbar)=2q\Delta/h$ agrees. This checks spin, direction and normalization simultaneously.

**How much does degeneracy raise the injection speed?**

Take $m^*=0.2m_e$, one valley and 300 K, so $v_0=1.203\times10^5$ m/s and $N_{2D}=m^*k_BT/(\pi\hbar^2)=2.160\times10^{16}$ m⁻². Evaluate the source-only injection speed $v_{\rm inj,S}=v_0F_{1/2}(\eta)/F_0(\eta)$ and the equilibrium sheet density $n_s=N_{2D}F_0(\eta)$ at several reduced potentials:

$$\begin{array}{c|c|c|c}\eta&n_s\ (\mathrm{m^{-2}})&v_{\rm inj,S}\ (10^5\,\mathrm{m/s})&4v_F/(3\pi)\ (10^5\,\mathrm{m/s})\\\hline -3&1.049\times10^{15}&1.212&-\\0&1.497\times10^{16}&1.328&-\\2&4.594\times10^{16}&1.597&1.280\\5&1.081\times10^{17}&2.125&2.024\\10&2.160\times10^{17}&2.897&2.862\end{array}$$

At $\eta=-3$ the speed is 0.71% above $v_0$, the nondegenerate limit of Section 2. As density grows, the speed rises, by a factor 2.41 at $\eta=10$. The zero-temperature value $4v_F/(3\pi)$, with $v_F=\sqrt{2(\mu-E_b)/m^*}$, underestimates at moderate degeneracy and is 1.2% below the exact value at $\eta=10$. Its error at $\eta=2$ is 20%, because thermal occupation above $\mu$ adds fast electrons that the zero-temperature disk omits.

The design consequence is that injection velocity is not a material constant. Raising the gate charge raises both factors of $I=qWn_sv_{\rm net}$ at large drain bias, so the ballistic on-current grows faster than linearly with sheet density. A compact model that keeps $v_{\rm inj}$ fixed at $v_0$ underestimates the on-current of a degenerate channel. The table assumes one isotropic parabolic subband; additional subbands or valleys add their own populations at lower speeds.

**How much drain bias saturates a degenerate source?**

For a rigid barrier, Section 3 gives a current proportional to $F_{1/2}(\eta_S)-F_{1/2}(\eta_D)$ with $\eta_D=\eta_S-u$ and $u=qV_{DS}/(k_BT)$. The fraction of the saturated current that the drain still cancels is $F_{1/2}(\eta_S-u)/F_{1/2}(\eta_S)$. In the nondegenerate limit it is $e^{-u}$ for every $\eta_S$. A degenerate source behaves differently because $F_{1/2}$ grows as a power, not as an exponential, above the barrier.

Compare $\eta_S=-3$ with $\eta_S=5$ at 300 K. For $u=2$ (51.7 mV) the drain cancels 0.137 of the nondegenerate current but 0.507 of the degenerate one. For $u=4$ (103.4 mV) the fractions are 0.0186 and 0.178. For $u=8$ (206.8 mV) they are $3.4\times10^{-4}$ and 0.0055, and the degenerate fraction falls to $1.03\times10^{-4}$ only at $u=12$ (310.2 mV). The degenerate source needs roughly $\eta_S$ additional thermal voltages before $\eta_D$ falls below zero and the drain population above the barrier becomes small.

This makes Section 1's warning quantitative. The approximation $f_S-f_D\approx f_S$ requires that the drain chemical potential sit several $k_BT$ below the barrier, not merely that the bias be a few $k_BT$. The analysis keeps the barrier rigid. With fixed-charge feedback, Section 5 shows that the barrier also moves, which changes $\eta_S$ during the same bias sweep.

**Evaluate the nanowire extension at a degenerate source**

Use one spin-degenerate 1D branch with $m_x=0.2m_e$ at 300 K and set $\eta_S=2$, with the drain far below the threshold. Section 6 gives $I_D^{1D}=(2qk_BT/h)\ln(1+e^{2})$. Since $\ln(1+e^2)=2.127$, $I_D^{1D}=4.260$ μA. The zero-temperature estimate $2q(\mu_S-E_b)/h$ uses $\mu_S-E_b=2k_BT$ and gives 4.006 μA. It is 6.0% low because thermal occupation above $\mu_S$ also carries current. The small-bias conductance at the same $\eta$ would be $G_0f(E_b,\mu)=0.881G_0$, so a branch two thermal energies above threshold is not yet a full conductance quantum.

Now verify the density–velocity factorization. Only the source half-space is filled, so $n_1=[\sqrt{2m_xk_BT}/(2\sqrt\pi\hbar)]F_{-1/2}(2)$. With $F_{-1/2}(2)=1.464$, $n_1=0.1522$ nm⁻¹. The net speed is $v_{\rm net}^{1D}=v_0F_0(2)/F_{-1/2}(2)=1.747\times10^5$ m/s. The product $qn_1v_{\rm net}^{1D}$ equals 4.260 μA to machine precision. The check confirms that a 1D current needs a per-length density and the order-zero and order-minus-one-half integrals. A 2D sheet formula with a width factor would give a different and dimensionally inconsistent answer.

[The injection laboratory](../scripts/injection_lab.py) evaluates Cartesian two-dimensional phase-space moments using 180-point Gaussian quadrature in each velocity coordinate, compares them with independent Fermi-integral ratios at nine bias/degeneracy pairs, solves fixed-charge barrier shifts, and verifies the nanowire density/current identity. [Its receipt](../injection-checks.json) records the numerical results. The primary [Natori ballistic MOSFET treatment](https://tsukuba.repo.nii.ac.jp/record/7629/files/JAP_76-8.pdf) connects injection statistics with current without invoking a bulk mobility; our additional checks make the local conventions explicit.

Provenance: full official L44–49 caption texts, actual timestamp links, original solved assignments and numerical phase-space/feedback tests. Captioned broad claims about statistics, quantum transport and mean velocity are restricted by the assumptions stated here. No audiovisual or independent subject-expert review claimed. [Course contents](../index.html)

[Markdown source](module-44-49.md) · [Source coverage](../source-map.html)
