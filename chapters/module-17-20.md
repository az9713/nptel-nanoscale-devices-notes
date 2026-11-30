LECTURES 17–20 · GENERAL MODEL OF TRANSPORT

# A contact-driven model of charge and current

The weighted sum of reservoir occupations sets stored charge; their imbalance sets a conserved steady current.

Source spine: [L17: General Model of Transport I](https://www.youtube.com/watch?v=sDZJ0Xfpurk), [L18: General Model of Transport II](https://www.youtube.com/watch?v=clDPzHZs6ps), [L19: General Model of Transport III](https://www.youtube.com/watch?v=SeeGfWOinWw), and [L20: General Model of Transport, Modes](https://www.youtube.com/watch?v=WehiEL8n8v0). All four official caption texts were read sequentially. Contact asymmetry, transient dynamics and the resonant-level consistency check extend the symmetric introductory model.

## A poorly coupled drain can increase charge while suppressing current

A channel receives electrons from a well-coupled source but releases them slowly into its drain. It can become strongly occupied while carrying little current. Replacing its population by an equilibrium Fermi function at a guessed average voltage loses the contact bottleneck; replacing its current by the number of stored electrons loses the escape timescale.

We will specify the source and drain distributions, the channel spectrum and two contact rates. Particle conservation will then determine population and current separately. The same model will expose what can—and cannot—be inferred from a product of spectral density and energy broadening.

## 1. Specify spectra, reservoirs, and a maintained bias [L17 06:53](https://www.youtube.com/watch?v=sDZJ0Xfpurk&t=413s)

Represent source and drain by Fermi functions $f_S(E)$ and $f_D(E)$ at specified temperatures and electrochemical potentials $\mu_S$ and $\mu_D$. Large well-thermalized contacts are approximately unaffected by the small channel's particle exchange. Their internal relaxation and an external supply maintain the distributions. Size by itself is not enough if injection strongly heats or drives the contact out of its assumed state.

Choose positive charge magnitude $q$ and the bias convention $\mu_S-\mu_D=qV$. For the usual n-channel bias, electron number flux goes from source to drain; the conventional current has the opposite spatial direction. Below, a positive reported current magnitude $I$ is $q$ times that source-to-drain particle flux. This agrees with the usual positive drain-current convention while avoiding a hidden negative sign in the counting equations.

Without a maintained bias, exchanging electrons can bring initially different regions into electrochemical equilibrium. Contacting two different materials is not a perpetual source of electrical work. Built-in fields and band offsets can remain after their electrochemical potentials align. The battery's role is to sustain the nonequilibrium boundary condition while the circuit transports charge.

Let $D(E)$ be the total channel density of complete single-particle states per energy, including the declared spin multiplicity. For a homogeneous 3D channel it is volume times the volume-normalized density derived earlier; use area or length in lower dimensions. A rigid energy shift $U$ changes a reference spectrum to $D_0(E-U)$. Here $U$ is electron potential energy, so an electric-potential shift $\phi$ gives $U=-q\phi$. A gate or accumulated charge can change $U$, but a real device may also change the shape of the spectrum rather than merely shift it.

## 2. Derive the contact rate balance [L18 23:25](https://www.youtube.com/watch?v=clDPzHZs6ps&t=1405s)

At each energy, let $f_c(E,t)$ be the channel occupation per complete state, and let $r_S(E)>0$ and $r_D(E)>0$ be effective contact exchange rates in inverse seconds. Write $\tau_i=1/r_i$ for the corresponding characteristic times. They parametrize exchange in this model. Depending on the physical implementation they may incorporate escape, injection and propagation; they should not automatically be identified with a unique classical flight time $L/v$.

For one complete state with occupation probability $f_c$, source injection requires the reservoir state to be occupied and the channel state to be empty, giving rate $r_Sf_S(1-f_c)$. Reverse transfer requires the channel occupied and reservoir destination empty, giving $r_Sf_c(1-f_S)$. Subtract the reverse contribution:

$$\dot f_c\big|_S=r_S\big[f_S(1-f_c)-f_c(1-f_S)\big]=r_S(f_S-f_c).$$

The Pauli blocking factors cancel in this noninteracting reciprocal one-state balance. The drain contributes the analogous term. The resulting relaxation equation is

$$\frac{\partial f_c}{\partial t}=r_S(f_S-f_c)+r_D(f_D-f_c).$$

For an energy bin $dE$ with fixed capacity $D(E)dE$, its particle population is $dN=Df_c\,dE$. The two net incoming particle rates are $dJ_i=r_iD(f_i-f_c)dE$, and conservation gives $d\dot N=dJ_S+dJ_D$. The rates are signed: a negative drain inflow means net extraction into the drain. At steady state their sum vanishes; neither rate needs to vanish separately.

This is a Markovian, energy-resolved model with independent states, reciprocal exchange and fixed spectrum during the calculation. It neglects correlations between different states and energy-changing collisions inside the channel. A changing electrostatic spectrum requires an accompanying self-consistent charge equation; it cannot be inserted into a fixed-capacity transient without further bookkeeping.

## 3. Population is a coupling-weighted mixture [L19 04:31](https://www.youtube.com/watch?v=SeeGfWOinWw&t=271s)

Set the time derivative to zero and collect the terms multiplying channel occupation. The stationary result is

$$f_c(E)=\frac{r_Sf_S+r_Df_D}{r_S+r_D},\qquad N=\int D(E)f_c(E)\,dE.$$

The positive weights sum to one, so channel occupation lies between the two reservoir occupations. If the source coupling dominates, the channel approaches the source distribution; if the drain dominates, it approaches the drain distribution. Equal coupling gives the lecture's simple average $(f_S+f_D)/2$. Identical contact materials alone do not guarantee equal coupling: interface geometry, barriers, disorder and mode matching can differ.

The mixture is generally not a Fermi function. At low temperature with $\mu_D<E<\mu_S$, the source has occupation near one and the drain near zero, giving a plateau $f_c\approx r_S/(r_S+r_D)$. A true finite-temperature Fermi curve has a continuously varying logistic shape rather than a broad intermediate plateau. Calling the mixture an “effective Fermi function” must not imply that it has one thermodynamic chemical potential and temperature.

The electronic charge is $Q_e=-qN$; the positive magnitude often used for mobile-charge bookkeeping is $qN$. If an electrostatic model uses excess charge relative to a neutral reference, subtract the reference population first. Large filled-state populations can contribute charge even when they contribute no net current, so the two calculations should not silently use the same energy window.

## 4. Conserved current comes from the difference [L19 12:56](https://www.youtube.com/watch?v=SeeGfWOinWw&t=776s)

Substitute the stationary occupation into the source inflow. A direct subtraction gives $f_S-f_c=r_D(f_S-f_D)/(r_S+r_D)$, so

$$I=q\int D(E)\frac{r_Sr_D}{r_S+r_D}[f_S(E)-f_D(E)]\,dE
=q\int\frac{D(E)}{\tau_S+\tau_D}(f_S-f_D)\,dE.$$

The drain gives the same outgoing current because its net inflow is the negative of the source's. In the symmetric case $\tau_S=\tau_D=\tau$, the prefactor is $qD/(2\tau)$. The factor two survives the substitution; dropping it while introducing energy widths would double the current.

The units make a useful check: $D\,dE$ counts states, the rate combination has units inverse seconds, and multiplication by charge produces amperes. Equal reservoir functions give zero current but generally nonzero stored charge. Disconnecting one contact drives the rate combination to zero and leaves the channel equilibrated with the remaining connected reservoir in this model.

### Population and current move differently

Take one complete state with $r_S=2$ ps$^{-1}$, $r_D=0.5$ ps$^{-1}$, $f_S=0.8$, and $f_D=0.2$. Here one picosecond, ps, is $10^{-12}$ seconds. Stationary occupation is $(2\cdot0.8+0.5\cdot0.2)/2.5=0.68$. Source inflow is $2(0.8-0.68)=0.24$ electrons per ps, balanced by drain extraction $0.5(0.68-0.2)=0.24$ electrons per ps. The current magnitude per complete state is 38.4522 nA.

If the drain becomes still more weakly coupled while source conditions stay fixed, occupation approaches 0.8 but current approaches zero. A channel can therefore accumulate charge while losing throughput. Its feedback on electrostatic potential can then shift the spectrum and modify both quantities further; that final step requires self-consistency.

## 5. A relaxation time is not every transit time [L20 24:17](https://www.youtube.com/watch?v=WehiEL8n8v0&t=1457s)

For fixed rates and reservoir functions after a step, solve the linear rate equation by subtracting its stationary solution. The deviation obeys $\partial_t(f_c-f_\infty)=-(r_S+r_D)(f_c-f_\infty)$, hence

$$f_c(t)=f_\infty+[f_c(0)-f_\infty]e^{-(r_S+r_D)t}.$$

The population relaxation time is $1/(r_S+r_D)$. For equal individual contact times $\tau$, it is $\tau/2$, not $\tau$. In the preceding example it is 0.4 ps. Starting empty gives $f_c(1\,\mathrm{ps})=0.6241822$. An independent fourth-order time integrator with steps 0.1 and 0.05 ps yields 0.6241766 and 0.6241819, supporting convergence to the analytic transient.

The lecture's high-bias charge-to-current thought experiment concerns a different time. In an energy window with negligible drain injection, $f_D\approx0$ and $f_c=r_Sf_S/(r_S+r_D)$. Dividing charge in that bin by its steady current gives

$$\frac{q\,dN}{dI}=\frac{1}{r_D}=\tau_D.$$

For symmetric contacts this equals the parameter called $\tau$ in the introductory model. It is a drain escape relation under the stated one-way-injection condition. Deep states below both chemical potentials do not satisfy $f_D\approx0$ and cannot be included indiscriminately in this ratio. Near equilibrium, total stored charge can remain finite while net current tends to zero, making a global charge/current ratio diverge. That divergence is not an infinite microscopic flight time.

## 6. Derive a width from a specified lifetime model [L17 26:26](https://www.youtube.com/watch?v=sDZJ0Xfpurk&t=1586s)

Contact coupling can broaden a discrete isolated level. To fix factors precisely, define partial energy widths $\Gamma_i=\hbar r_i$ and total width $\Gamma=\Gamma_S+\Gamma_D$. A Markovian resonance with amplitude $a(t)\propto e^{-i\varepsilon_0t/\hbar}e^{-\Gamma t/(2\hbar)}$ for $t\ge0$ has survival probability decaying as $e^{-\Gamma t/\hbar}$. Its probability lifetime is $\hbar/\Gamma$.

The time Fourier integral has denominator $E-\varepsilon_0+i\Gamma/2$. Normalizing the corresponding spectral density per complete state gives

$$D_1(E)=\frac{1}{2\pi}\frac{\Gamma}{(E-\varepsilon_0)^2+(\Gamma/2)^2},\qquad \int_{-\infty}^{\infty}D_1(E)\,dE=1.$$

The density falls to half its peak at $|E-\varepsilon_0|=\Gamma/2$, so its full width at half maximum is $\Gamma$. Its half-width is $\Gamma/2$. For spin degeneracy $g_s$, multiply by $g_s$ if $D$ is intended to include those states. Partial contact widths add in this wide-band model; two identical contacts each with width $\gamma$ produce total full width $2\gamma$.

The lifetime-width relation follows from an exponential-decay model and its Fourier transform. It is not derived by declaring that a general energy-time uncertainty inequality is always saturated. In particular, an ideal Lorentzian does not even have a finite energy variance over the infinite energy axis. Its quoted line width is a specified spectral width, not the standard deviation in a Robertson uncertainty relation.

[Datta's one-level open-system calculation](https://doi.org/10.1142/8029) derives a normalized broadened level and its contact-dependent transmission. It is a suitable research extension of the phenomenological characteristic-time introduction because it makes the contact sum and width convention explicit.

## 7. Match the rate expression to a transmission function [L19 26:05](https://www.youtube.com/watch?v=SeeGfWOinWw&t=1565s) · [L20 14:35](https://www.youtube.com/watch?v=WehiEL8n8v0&t=875s)

For spin-degenerate orbital channels, write the Landauer current as $I=(2q/h)\int\mathcal K(E)[f_S-f_D]dE$, where $\mathcal K(E)=\sum_nT_n(E)$ is the sum of orbital-channel transmission probabilities. An ideally open set of $M(E)$ modes has $\mathcal K=M$; partially transmitting modes give a generally noninteger value smaller than the number of available channels.

Matching the scalar rate-model current to this convention defines $\mathcal K=hD/[2(\tau_S+\tau_D)]$. For symmetric contact times and partial width $\gamma=\hbar/\tau$, it becomes $\mathcal K=\pi\gamma D/2$, the dimensionless combination emphasized in L20. Its dimensions alone do not prove that it is an integer number of propagating modes. That interpretation additionally requires a ballistic spectrum and the matching propagation-rate normalization. The following modes lectures perform that geometrical count.

A resonance is a useful counterexample to an unqualified integer interpretation. For one spin-degenerate orbital with constant widths, the total spectrum is $D=g_s\Gamma/[2\pi((E-\varepsilon_0)^2+(\Gamma/2)^2)]$ with $g_s=2$. Substituting the rate-width relation gives

$$\mathcal K(E)=T(E)=\frac{\Gamma_S\Gamma_D}{(E-\varepsilon_0)^2+(\Gamma/2)^2}.$$

The peak is $4\Gamma_S\Gamma_D/(\Gamma_S+\Gamma_D)^2\le1$, with equality for symmetric couplings. The inequality follows from $(\Gamma_S-\Gamma_D)^2\ge0$. Off resonance or with asymmetric coupling, the same one orbital produces a noninteger throughput factor. The spectrum and the contact widths jointly determine transmission, not a highway-lane count obtained from units alone.

### A conserved current from two formulations

Choose $\Gamma_S=1$ meV, $\Gamma_D=0.3$ meV, $\varepsilon_0=0.05$ eV, reservoir chemical potentials 0.08 and 0.02 eV, and temperature 300 K. The peak transmission is 0.710059 and the resonance probability lifetime is 0.506317 ps. Integrating the broadened spectrum with its weighted channel occupation over the laboratory's energy window from −1 to 1 eV gives approximately 1.27782 electrons in the two spin states. The Lorentzian tail below −1 eV, where both reservoirs are filled, adds about $4\times10^{-4}$, so the full-axis value is 1.2782.

The rate expression and the independent transmission-expression implementation both give 58.0462 nA with the same specified finite integration window. Their spectral source-plus-drain flux cancels to numerical precision. The finite-window tails are a numerical approximation, explicitly recorded by the laboratory; agreement of two implementations is a consistency check for this ideal model, not a fitted prediction for a fabricated device.

![Source, drain and weighted channel occupations, followed by a resonant transmission and its occupation-filtered spectral current](../assets/transport-occupations.svg)

Figure 5. The upper panel uses 40 K to expose the nonequilibrium occupation plateau. The lower panel uses the stated 300 K resonance example: transmission contributes to current only where the reservoir occupations differ. Both temperatures and all energy parameters are specified in the retained calculation.

## 8. What the model captures and where it must be extended

The scalar balance model exposes coupling-weighted population, conserved current, escape bottlenecks and relaxation. For a noninteracting wide-band single resonance, its energy-resolved stationary structure can be matched to the coherent spectral result as shown. That special agreement does not make a general many-state quantum transport problem equivalent to one classical occupancy variable per energy.

Interference among levels, energy-dependent contact self-energies, mode mixing, Coulomb blockade and inelastic redistribution can require matrix Green functions, scattering calculations or interacting master equations. Landauer-type coherent transport itself is not restricted to a specific nanometer size; it can describe atomic junctions under its assumptions. It is the adequacy of the chosen effective model, not a label such as “mesoscopic,” that determines the validity boundary.

An ideal reservoir absorbs incoming carriers and loses coherent memory of them. That reservoir assumption does not prohibit quantum reflection at a channel interface. Reflection is encoded in a transmission less than one when the contact-region model includes it. Declaring all interfaces reflectionless is an additional simplifying assumption, distinct from thermalization after entry into a reservoir.

## 9. Reproduce the conservation and resonance checks

[The transport laboratory](../scripts/transport_lab.py) uses declared energy widths, reservoir potentials and temperature. It computes broadened population, compares rate and Landauer currents, tests spectral current conservation, checks the asymmetric peak bound, and compares a time integrator with the analytic transient at two step sizes. It writes [the numeric receipt](../transport-checks.json) and Figure 5, with no network calls or modification of other courses. A failed conservation, probability, transmission-bound or refinement check stops the script.

## Exercises with worked solutions

**1. Derive the asymmetric stationary mixture and bottleneck rate.**

Set $r_Sf_S+r_Df_D-(r_S+r_D)f_c=0$ to obtain the weighted mixture. Substitute it into $r_S(f_S-f_c)$ and simplify the numerator: $r_S[(r_S+r_D)f_S-r_Sf_S-r_Df_D]/(r_S+r_D)=r_Sr_D(f_S-f_D)/(r_S+r_D)$. If $r_D$ tends to zero, population approaches $f_S$ while current tends to zero. Charge and current therefore cannot be interchanged.

**2. Compare the relaxation and high-bias escape times.**

Relaxation of a population perturbation includes both contact rates, so its time is $1/(r_S+r_D)$. In a source-filled/drain-empty window, the charge-to-current relation gives $q\,dN/dI=1/r_D$. For symmetric rates $r$, these are $1/(2r)$ and $1/r$, respectively. They describe different operations and need not agree.

**3. Verify the resonance peak cannot exceed one.**

At $E=\varepsilon_0$, $T=4\Gamma_S\Gamma_D/(\Gamma_S+\Gamma_D)^2$. Subtract its numerator from its denominator: $(\Gamma_S+\Gamma_D)^2-4\Gamma_S\Gamma_D=(\Gamma_S-\Gamma_D)^2\ge0$. Positive widths make the denominator positive, so $T\le1$. Equality requires matched partial widths. Multiply by spin degeneracy in the current prefactor, rather than allowing the per-spin-equivalent orbital transmission to exceed one.

**4. Can a steady state have both contact inflows equal to zero while carrying current?**

In this two-contact particle-counting model, no. A positive steady current requires positive source inflow and equal-magnitude negative drain inflow. Their sum is zero so the channel population stays constant. Setting each separately to zero would impose equilibrium with each reservoir; for a coupled state at the same temperature this requires identical occupations and zero net current.

**5. Explain the factor of two in a symmetric broadening convention.**

If each contact has rate $1/\tau$, its partial width is $\gamma=\hbar/\tau$. The sum width is $\Gamma=2\gamma$, and the probability lifetime is $\hbar/\Gamma=\tau/2$. The scalar symmetric current is $qD(f_S-f_D)/(2\tau)$. Mixing the total width with a formula written for a partial width doubles the inferred rate or current. State the convention before comparing formulas.

**6. Can a current measurement tell which contact is the bottleneck?**

Repeat the worked example of Section 4 with the rates exchanged: $r_S=0.5$ ps$^{-1}$, $r_D=2$ ps$^{-1}$, $f_S=0.8$ and $f_D=0.2$. The stationary occupation is $(0.5\cdot0.8+2\cdot0.2)/2.5=0.32$ per complete state, against 0.68 before the exchange. The source inflow is $0.5(0.8-0.32)=0.24$ electrons per ps, and the drain extraction is $2(0.32-0.2)=0.24$ electrons per ps. The current per complete state is again 38.4522 nA, and the relaxation time $1/(r_S+r_D)=0.4$ ps is also unchanged.

The reason is in the current formula of Section 4. The rate factor $r_Sr_D/(r_S+r_D)$, equivalently $1/(\tau_S+\tau_D)$, is unchanged when $r_S$ and $r_D$ are exchanged. A series combination of two contact times does not record which contact is slow. The occupation $f_c=(r_Sf_S+r_Df_D)/(r_S+r_D)$ is not symmetric: it moves toward the reservoir with the stronger coupling. The two arrangements store a difference of $0.68-0.32=0.36$ electrons per complete state at the same current.

Therefore a steady current-voltage measurement in this model cannot identify the bottleneck contact. A charge-sensitive measurement can, for example a capacitance or a threshold shift caused by the stored charge, provided electrostatics converts that charge into a measurable potential. The same stored charge also feeds back on the spectrum through $U$, so in a self-consistent device the two arrangements can eventually give different currents. The charge-to-current ratios, 2.833 ps for the first arrangement and 1.333 ps for the second, are not the escape time $\tau_D$ here because $f_D=0.2$ is not negligible; Section 5 required a source-filled, drain-empty window for that identification.

All substantive L17–20 topics are covered, including reservoir thermalization, maintained bias, energy-resolved rate equations, symmetric charge/current formulas, broadening, the dimensionless mode combination, and the high-bias charge/current thought experiment. Width conventions and the mode-versus-transmission distinction are explicit extensions and repairs. [Source ledger](../source-map.html) · [Markdown mirror](module-17-20.md)
