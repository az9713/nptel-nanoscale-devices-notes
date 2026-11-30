LECTURES 24–27 · DIFFUSION, RESPONSE, AND BULK TRANSPORT

# From diffusion to conductivity

Scattering reduces transmission; a Fermi window selects the energies at which that reduction affects linear response.

Source spine: [L24](https://www.youtube.com/watch?v=zINVJQBARFA), [L25](https://www.youtube.com/watch?v=lHYO5WjtNnk), [L26](https://www.youtube.com/watch?v=e6SBorKtTQI), and [L27](https://www.youtube.com/watch?v=vsnfvtOeg8U). All four official caption texts were read sequentially. The two-stream derivation and electrochemical-potential clarification are explanatory extensions, with assumptions stated locally.

## What changes when a four-mode channel gets longer?

The preceding 20 nm channel has four open orbital modes at the chosen energy. Suppose its backscattering mean free path is 100 nm and this varies negligibly across the occupied transport window. In an incoherent elastic model, a 10 nm channel transmits 0.909 of its incident flux; a 100 nm channel transmits 0.5; a 1 μm channel transmits 0.0909. The number of incident modes remains four. Their probabilities of delivering an electron to the far contact change.

With twofold spin degeneracy, zero-temperature conductances are respectively $4G_0/1.1$, $2G_0$, and $4G_0/11$, where $G_0=2q^2/h$ and $q>0$ is the electron-charge magnitude. Their resistances are approximately 3.55 kΩ, 6.45 kΩ, and 35.5 kΩ. This progression contains a contact contribution even when scattering in the channel is weak.

## 1. Solve the boundary-driven diffusion problem [L24 18:41](https://www.youtube.com/watch?v=zINVJQBARFA&t=1121s)

Use $\mathcal D$ for diffusivity, in m²/s, and $D(E)$ for density of states, in states per joule. Let $\delta n_s(x)$ be an excess electron sheet density in m⁻² above a reference population. With no generation, recombination or interior sinks, continuity makes the steady particle flux per width $F$ independent of position. Fick's law is $F=-\mathcal D\,d\delta n_s/dx$. For constant diffusivity, boundary excess densities $\delta n_s(0)=n_0$ and $\delta n_s(L)=0$ give

$$\delta n_s(x)=n_0(1-x/L),\qquad F=\frac{\mathcal D n_0}{L},\qquad I=qW\frac{\mathcal D n_0}{L}.$$

Here positive reported $I$ is $q$ times the net electron flux from source to drain. Physical electronic charge current has the opposite direction. The total stored excess number is the triangular area $N_{\rm ex}=W\int_0^L\delta n_s dx=Wn_0L/2$. Therefore

$$\frac{qN_{\rm ex}}{I}=\frac{L^2}{2\mathcal D}.$$

This is the characteristic storage/throughput time used in the lecture's construction. It is not a universal first-passage time for every initial condition, nor the total Fermi-sea population divided by net current. A background density would increase stored total charge without increasing this boundary-induced flux. Changing boundary conditions, allowing recombination, or varying diffusivity changes the profile and the ratio.

For example, a uniform first-order excess-carrier lifetime $\tau_r$ introduces $\mathcal D\delta n_s''-\delta n_s/\tau_r=0$. The solution involves hyperbolic functions over diffusion length $\sqrt{\mathcal D\tau_r}$; a straight line follows only in the long-lifetime limit. The original triangular-area argument therefore contains a physically important conservation assumption.

## 2. Derive the ballistic-to-diffusive transmission [L25 10:21](https://www.youtube.com/watch?v=lHYO5WjtNnk&t=621s)

At fixed energy let $f_+(x)$ and $f_-(x)$ describe populations moving with average longitudinal speeds $+v_x^+$ and $-v_x^+$. Assume elastic direction exchange, spatially constant coefficients, no phase-coherent interference, and equivalent forward/backward channels. Define the backscattering length $\lambda$ through the steady equations

$$\frac{df_+}{dx}=-\frac{f_+-f_-}{\lambda},\qquad \frac{df_-}{dx}=-\frac{f_+-f_-}{\lambda}.$$

The identical derivatives follow because the negative stream moves opposite to $x$; writing opposite signs here would destroy conservation of net flux. Subtraction gives $d(f_+-f_-)/dx=0$. Calling this constant difference $\Delta$, integration gives $f_+(x)=f_S-x\Delta/\lambda$. Apply the contact boundary conditions $f_+(0)=f_S$ and $f_-(L)=f_D$. At the drain, $\Delta=f_+(L)-f_D=f_S-f_D-L\Delta/\lambda$, so

$$\Delta=\frac{f_S-f_D}{1+L/\lambda},\qquad \mathcal T(E)=\frac{\lambda(E)}{\lambda(E)+L}.$$

This is exact within this two-stream elastic model. It approaches one for $L/\lambda\to0$ and $\lambda/L$ for $L/\lambda\gg1$. At $L=\lambda$ it is one half; calling that numerically close to one would conceal substantial backscattering. A mode-dependent problem requires separate $\mathcal T_n$, or a carefully defined mode average.

To connect the same model to diffusion, write the total energy-resolved density proportional to $f_++f_-$. Its derivative is proportional to $-2\Delta/\lambda$, whereas net particle flux is proportional to $v_x^+\Delta$. Comparing with Fick's law gives $\mathcal D=v_x^+\lambda/2$. Substituting into the lecture's ratio of ballistic time $L/v_x^+$ to diffusive storage time $L^2/(2\mathcal D)$ yields $\lambda/L$, the long-channel limit. Adding the ballistic boundary resistance leads to the full expression above; it does not justify allowing $\lambda/L>1$ as a probability.

The length $\lambda$ has now been defined by a transport equation, rather than by an ambiguous count of collisions. For isotropic parabolic bands in a relaxation-time model, $\mathcal D=v^2\tau_m/d$ in dimension $d$, with momentum relaxation time $\tau_m$. Combining this with the directional averages gives $\lambda=2v\tau_m$ in 1D, $\pi v\tau_m/2$ in 2D, and $4v\tau_m/3$ in 3D. Small-angle collisions may have little effect on momentum, so their event spacing need not equal any of these lengths. The [Purdue nanoscale-transistor notes, Chapter 12](https://courses.edx.org/asset-v1%3APurdueX%2Bnano530x%2BT12016%2Btype%40asset%2Bblock/LNS_Notes_Combined.pdf) explicitly distinguish collision and backscattering mean free paths.

Coherent resonances, Anderson localization, strong energy redistribution, and strongly nonuniform electrostatic barriers require additional modeling. In particular, an electron that exits at a different energy cannot be represented by an arbitrary scalar elastic $\mathcal T(E)$ without a redistribution kernel or an equivalent conserving treatment.

## 3. Recover resistance with its boundary term

For $M$ energy-independent open orbital modes and nearly constant $\lambda$ across a narrow zero-temperature window, $G=G_0M\mathcal T$ gives

$$R=\frac{h}{2q^2M}\left(1+\frac L\lambda\right)=R_{\rm contact}+R_{\rm channel}.$$

The intercept is the ideal two-terminal contact resistance, and the slope is the diffusive contribution in this model. The result explains why fitting $R\propto L$ down to arbitrarily short lengths fails. Conversely, a measured resistance intercept does not by itself establish ideal contacts: additional interface resistance, changing width, or carrier-density variation can alter the fit.

Do not add a second copy of this ideal contact term when a Landauer two-terminal resistance has already included it. Nor should a four-terminal voltage probe be assumed to return the same number: a probe samples a local distribution and can itself alter transport. The boundary condition belongs to the measurement model.

## 4. Derive the Fermi conduction window [L25 20:42](https://www.youtube.com/watch?v=lHYO5WjtNnk&t=1242s)

Let both contacts have temperature $T$, equilibrium electrochemical potential $\mu$, and small bias satisfying $\mu_S-\mu_D=qV$. For a fixed equilibrium transmission spectrum, Taylor expansion of $f(E,\mu)=1/[1+\exp((E-\mu)/(k_BT))]$ gives $f_S-f_D=qV\,\partial f/\partial\mu+O(V^2)$ under a one-sided bias convention. Since $\partial f/\partial\mu=-\partial f/\partial E$,

$$G=\left.\frac{dI}{dV}\right|_{V=0}=\frac{2q^2}{h}\int M(E)\mathcal T(E)W_T(E)\,dE,\qquad W_T(E)=\frac{1}{4k_BT}\operatorname{sech}^2\!\frac{E-\mu}{2k_BT}.$$

The kernel has units J⁻¹ and unit area over the full energy axis. Its full width at half maximum is $4k_BT\operatorname{arcosh}\sqrt2\approx3.5255k_BT$, about 91.1 meV at 300 K. It has tails extending to infinity: a “few $k_BT$ window” is a useful concentration statement, not a hard cutoff. Integrating only over a conduction band can give an area below one; missing weight lies at energies without conduction-band states.

At zero temperature the kernel converges distributionally to $\delta(E-\mu)$, giving $G=G_0M(\mu)\mathcal T(\mu)$ away from delicate spectral discontinuities. At finite temperature conductance is the normalized thermal average of the spectral function $G(E)=G_0M(E)\mathcal T(E)$, with that function taken as zero where no modes exist. A Sommerfeld expansion is appropriate only when the function is smooth over the thermal width and its band edge is sufficiently far away.

Calling $G(E)$ a conductance function does not make its value a separately measured conductance at every energy. The observable is the weighted integral. Also distinguish the zero-bias derivative $G$, a finite-bias ratio $I/V$, and a finite-bias differential conductance $dI/dV$. Electrostatic changes in the spectrum affect nonlinear transport; unequal contact temperatures introduce a second driving term and thermoelectric response.

![Independent random-walk transmission agrees with the two-stream law; a finite-volume solution has a triangular excess-density inventory](../assets/diffusion-response.svg)

A stochastic check with 70,000 independent injected trajectories at each of three length ratios tests the two-stream result. Error bars are three binomial standard errors. Separately, a finite-volume boundary-value solve recovers the linear excess density and its one-half inventory. Script and numerical receipt are retained.

## 5. Extract sheet and bulk conductivity [L26 25:39](https://www.youtube.com/watch?v=e6SBorKtTQI&t=1539s)

For a long uniform diffusive conductor, the spectral conductance can be written $G(E)=q^2D(E)\mathcal D(E)/L^2$. One way to see the factors is to start from the symmetric rate result $q^2D/(2\tau)$ and insert the diffusion storage time $\tau=L^2/(2\mathcal D)$. Alternatively combine the DOS–velocity–mode identity with $\mathcal T\approx\lambda/L$ and $\mathcal D=v_x^+\lambda/2$; the same expression follows.

In a 2D sheet, $D(E)=WLg_{2D}(E)$, where $g_{2D}$ includes spins and valleys per area and per joule. Thus $G=(W/L)\sigma_\square$, where

$$\sigma_\square=q^2\int \mathcal D(E)g_{2D}(E)W_T(E)\,dE.$$

Sheet conductivity has units siemens, and its reciprocal is sheet resistance in ohms per square. The square is a geometric ratio, not a separate SI dimension. In 3D use $D=ALg_{3D}$ and obtain $G=(A/L)\sigma$, with $\sigma=q^2\int\mathcal Dg_{3D}W_TdE$ in S/m. Dividing a ballistic conductance by geometry can define a size-dependent effective number, but it does not establish an intrinsic local bulk conductivity.

The unit check is useful: $q^2\mathcal Dg_{3D}$ has units C²/(J·s·m)=S/m; the thermal kernel times $dE$ is dimensionless. If energies are integrated numerically in eV, both the DOS and the derivative must use that same energy unit, with the joule/eV conversion tracked in any prefactor. Mixing a joule-based DOS with an eV derivative silently produces a factor of $q$.

## 6. Electrochemical gradients and the Einstein relation [L27 09:17](https://www.youtube.com/watch?v=vsnfvtOeg8U&t=557s)

A locally thermalized conduction-band population can have an electron quasi-Fermi level $F_n(x)$ even though the whole device carries current and has no single equilibrium Fermi level. Separate electron and hole quasi-Fermi levels describe populations that internally equilibrate faster than they recombine with each other. This local-equilibrium assumption fails for some ballistic double-step distributions, which require directional distributions instead of one fitted local Fermi function.

For conventional physical electron charge-current density in 3D, use $J_n=(\sigma/q)\,dF_n/dx$ when energies are in joules. The source-to-drain electron-flux convention used for terminal current is opposite in sign, so it reads $I=-(A\sigma/q)F_n'$ for $x$ directed source to drain. If $F_n(0)-F_n(L)=qV$ and coefficients are uniform, this yields $I=\sigma AV/L>0$.

The quasi-Fermi gradient is an electrochemical driving force. It is not universally $q$ times the electrostatic electric field. In a uniform nondegenerate band, write $E_c(x)=E_{c0}-q\phi(x)$ and $F_n=E_c+k_BT\ln[n/N_c]$ at constant temperature. Since $\mathcal E=-d\phi/dx$,

$$\frac{dF_n}{dx}=q\mathcal E+\frac{k_BT}{n}\frac{dn}{dx},\qquad J_n=qn\mu_n\mathcal E+q\mathcal D\frac{dn}{dx},\qquad \mathcal D=\frac{k_BT}{q}\mu_n.$$

The second equality uses $\sigma=qn\mu_n$ and the nondegenerate Einstein relation. A density gradient supplies diffusion even when the electric field vanishes; at equilibrium an electric field can exactly balance a density gradient so that $F_n'=0$. Identifying $F_n'/q$ with $\mathcal E$ therefore requires the density/chemical contribution to vanish or be otherwise included in an effective field. The retained L27 captions make this identification without carrying that contribution; these notes restrict it explicitly, without attributing the issue to unseen slides.

More generally, for energy-independent diffusivity, $\sigma=q^2\mathcal D\,\partial n/\partial\mu$. The derivative is a thermodynamic compressibility factor, because $n=\int g(E)f(E,\mu)dE$. Only in the Maxwell–Boltzmann limit is it $n/(k_BT)$. A degenerate electron gas therefore needs the generalized relation; imposing $\mathcal D/\mu_n=k_BT/q$ outside its statistical regime loses Fermi-surface physics. For energy-dependent diffusivity retain the full weighted integral rather than pulling out an arbitrary average. The [Cornell transport notes, drift and diffusion section](https://courses.cit.cornell.edu/ece5390/5_fgr_bte_transport.pdf) derive the concentration-gradient contribution and generalized Einstein relation.

A spatially linear quasi-Fermi profile follows from constant current and constant conductivity in this one-dimensional uniform problem. Steady current alone does not guarantee linearity if conductivity varies. Hole current has its own quasi-Fermi gradient and scattering coefficients; summing electron and hole currents requires a consistent charge convention for both.

## 7. Worked checks and solved exercises

**Storage time and sign check**

A sheet has $W=1$ μm, $L=200$ nm, $n_0=10^{15}$ m⁻², and $\mathcal D=0.01$ m²/s. The excess number is $Wn_0L/2=100$. Electron flux is $W\mathcal Dn_0/L=5\times10^{13}$ s⁻¹, giving current magnitude 8.01 μA and storage/throughput time 2 ps. Directly, $L^2/(2\mathcal D)=2$ ps. Density falls in $+x$, so electrons flow in $+x$ and physical negative-charge current points in $-x$.

**Why a collision time can differ by a factor of two**

In the lab's one-dimensional persistent walk every Poisson event reverses velocity, with rate $r=v/\lambda$. The velocity correlation decays as $v^2e^{-2rt}$, since an odd number of flips reverses its sign. Integrating the correlation gives $\mathcal D=v^2/(2r)=v\lambda/2$. Thus the momentum-correlation time is $1/(2r)$, half the event interval. In a model where collisions also include forward events, the relation changes again. “Time between collisions” is insufficient without an angular rule.

**Degenerate Einstein relation for a 2D gas**

At zero temperature with constant spin-included DOS $g$ and $\epsilon_F=\mu-E_c>0$, $n=g\epsilon_F$ and $\partial n/\partial\mu=g$. For constant $\mathcal D$, $\sigma=q^2\mathcal Dg$ and mobility $\mu_n=\sigma/(qn)=q\mathcal D/\epsilon_F$. Hence $\mathcal D/\mu_n=\epsilon_F/q$, not $k_BT/q$. This is compatible with nonzero degenerate conductivity as temperature tends to zero.

**When is a low-temperature substitution safe?**

Take $M\mathcal T=C\sqrt{E-E_c}$ far above the edge. Its second derivative is $-C/[4(E-E_c)^{3/2}]$. The first Sommerfeld correction to the thermal average is $-\pi^2(k_BT)^2C/[24(\mu-E_c)^{3/2}]$, so relative correction is $-\pi^2(k_BT/\epsilon_F)^2/24$. At $\epsilon_F=10k_BT$ it is about −0.41%; near the edge that expansion fails and the full band-limited integral is required.

**Recombination makes the source and drain currents differ**

Section 1 warned that a uniform excess-carrier lifetime $\tau_r$ replaces the straight profile. Solve that case. The steady equation $\mathcal D\delta n_s''=\delta n_s/\tau_r$ has solutions $e^{\pm x/L_d}$ with diffusion length $L_d=\sqrt{\mathcal D\tau_r}$. The combination that satisfies $\delta n_s(0)=n_0$ and $\delta n_s(L)=0$ is

$$\delta n_s(x)=n_0\frac{\sinh[(L-x)/L_d]}{\sinh(L/L_d)}.$$

Fick's law then gives a flux per width $F(x)=(\mathcal Dn_0/L_d)\cosh[(L-x)/L_d]/\sinh(L/L_d)$, which now depends on position. At the two ends, $F(0)=(\mathcal Dn_0/L_d)\coth(L/L_d)$ and $F(L)=(\mathcal Dn_0/L_d)/\sinh(L/L_d)$. As $L_d\to\infty$ both tend to $\mathcal Dn_0/L$, which recovers the straight-line result.

Use the storage example above: $W=1$ μm, $L=200$ nm, $n_0=10^{15}$ m⁻² and $\mathcal D=0.01$ m²/s, and choose $\tau_r=4$ ps so that $L_d=L=200$ nm. Without recombination the current magnitude is 8.01 μA. With it, the source current is $8.01\times\coth(1)=10.52$ μA and the drain current is $8.01/\sinh(1)=6.82$ μA. The stored excess number is $Wn_0L_d[\cosh(L/L_d)-1]/\sinh(L/L_d)=92.4$, 0.924 of the triangular value 100, because the profile sags below the straight line. Its recombination rate, $92.4/\tau_r=2.31\times10^{13}$ s⁻¹, equals the difference between the source and drain particle currents exactly. Particle conservation still holds; it now includes a sink. The consequences are that "the" current of the device is ambiguous until a terminal is named, and that the ratio $qN_{\rm ex}/I$ no longer equals $L^2/(2\mathcal D)$. The ballistic-to-diffusive transmission of Section 2 assumed no such sink, so it applies only when $L_d\gg L$.

**Extract contact resistance and free path from two channel lengths**

Suppose only two resistances are measured on otherwise identical channels: 3549.3 Ω at $L=10$ nm and 35,492.6 Ω at $L=1000$ nm. These are the opening four-mode values. Fit them to the straight line $R=R_0+sL$ of Section 3. The slope is $s=(35{,}492.6-3549.3)/990=32.27$ Ω/nm, and the intercept is $R_0=3549.3-32.27\times10=3226.6$ Ω. If the intercept is entirely the ideal ballistic term $h/(2q^2M)$, then $M=12{,}906.4/3226.6=4.00$ modes. The model's slope is $R_0/\lambda$, so $\lambda=R_0/s=100$ nm. Both inputs are recovered.

The extraction rests on one unverifiable assumption: that the intercept contains no other series resistance. Add a 500 Ω interface resistance to both devices. The slope is unchanged, but the intercept becomes 3726.6 Ω. The same procedure now reports $M=3.46$ modes and $\lambda=115.5$ nm, both wrong, and nothing in the two data points signals the error. A noninteger mode count is a warning but not a proof, because energy-dependent transmission at finite temperature also produces noninteger thermal averages. A design decision that depends on separating these terms needs an independent measurement, for example a mode count from a conductance-plateau measurement at low temperature, or a contact resistance from a transfer-length structure. Two lengths fix two numbers, and the model has three: $M$, $\lambda$ and the extra contact resistance.

[Run the lab](../scripts/diffusion_lab.py) and inspect [its receipt](../diffusion-checks.json). It tests transmission with independent stochastic trajectories, solves a finite-volume density profile, and compares thermal convolution to numerical finite-bias current differences at successively halved biases. The latter error falls quadratically for symmetric biasing, a useful independent test of the linear-response derivative.

Provenance: official captions L24–27 retained locally; time-linked sections follow their sequence. Figure, examples, two-stream derivation and stochastic/finite-volume checks are original explanatory additions. No audiovisual or independent expert review is claimed. Next: resistance and Fermi–Dirac integrals in real dimensional conductors.

[Course contents](../index.html)

[Next module](module-28-32.html) · [Markdown source](module-24-27.md) · [Source coverage](../source-map.html)
