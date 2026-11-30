LECTURE 02 · INTRODUCTION AND COURSE OVERVIEW

# Resistance without channel collisions

A reservoir–channel–reservoir model connects a ballistic conductance scale to the familiar resistance of a long conductor.

Source: [Lecture 2, 44:42](https://www.youtube.com/watch?v=6hWUwGnrIBQ), Prof. Vishvendra Singh Poonia. Official NPTEL English captions supply sequence and timestamps. Derivations, corrections, examples, and exercises extend the spoken introduction.

## Where does a short conductor put the heat?

Return to a channel with length $L=10$ nm and a specified mean free path $\lambda=100$ nm. If electrons can cross it without collisions, setting its bulk resistance to zero seems plausible. But a battery connected to the entire device still delivers a finite current at a finite voltage. The device cannot simultaneously have zero two-terminal resistance and finite voltage at finite current.

The missing objects are the reservoirs that inject and absorb electrons. We will first recover the classical result under its assumptions, then change the boundary conditions rather than merely substitute a shorter length into it.

## 1. Diffusive, ballistic, and quantum describe different assumptions [05:06](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=306s)

Let $L$ and $\lambda$ retain their meanings from Lecture 1. In a diffusive conductor, repeated momentum relaxation makes a local relation between current density and electric field useful. In a ballistic channel, scattering within the channel is negligible on the relevant passage scale. A quantum description becomes necessary when electronic wave properties affect allowed states or transmission; this can occur in either transport regime.

Scattering without energy exchange is called elastic scattering. It can reduce transmission even though it generates no local heat through energy transfer to the lattice. Inelastic scattering transfers energy between electrons and other degrees of freedom. These distinctions prevent two false implications: finite resistance does not prove that heat is generated locally at every place contributing to that resistance, and the absence of channel collisions does not establish zero resistance for the complete device.

Our central model has a source reservoir, a channel, and a drain reservoir. A reservoir is large enough to maintain an approximately equilibrium distribution despite exchanging particles with the channel. Its chemical potential sets the energy scale for adding particles, and its temperature sets the distribution's thermal broadening. The contacts connect these populations to the channel's electronic states. Specifying the channel alone leaves the injection problem undefined.

## 2. Deriving the bulk result that will become a limit [11:37](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=697s)

Let $q$ be the positive magnitude of electron charge, $m$ a carrier mass in kilograms, and $\tau$ the momentum-relaxation time in seconds. Let $\mathbf p$ denote the ensemble mean carrier momentum and $\mathbf E$ the electric field in volts per meter. A relaxation-time model assumes that the field changes momentum by the electron force $-q\mathbf E$, while scattering relaxes the mean momentum to zero at rate $1/\tau$. Its equation is

$$\frac{d\mathbf p}{dt}=-q\mathbf E-\frac{\mathbf p}{\tau}.$$

In a uniform stationary state, the left-hand side is zero, giving $\mathbf p=-q\tau\mathbf E$. If velocity is momentum divided by mass, the mean drift velocity is $\mathbf v_d=-q\tau\mathbf E/m$. Define $n$ as electron number density in inverse cubic meters. The conventional current density is charge density times velocity: $\mathbf J=(-qn)\mathbf v_d$. Therefore

$$\mathbf J=\frac{nq^2\tau}{m}\mathbf E=\sigma\mathbf E,\qquad \sigma=\frac{nq^2\tau}{m}.$$

The conductivity $\sigma$ has units siemens per meter. Its reciprocal $\rho=1/\sigma$ is resistivity. For a uniform conductor of cross section $A$, a uniform field gives $I=JA$ and $V=EL$. Dividing voltage by current yields $R=\rho L/A$. The derivation identifies why this result is powerful and why it has a boundary: it represents many microscopic scattering processes by a local relaxation time and a local drift response.

The historical Drude model treats carriers classically. In a crystalline semiconductor, a carefully justified semiclassical relaxation-time model often uses a band effective mass and quantum statistics. This is a refinement of the assumptions, not evidence that the original classical gas picture describes every electron property. The course's later band and density-of-states calculations supply those refinements.

### A dimensional and numerical check

Take illustrative values $n=10^{24}$ m$^{-3}$, $m=0.26m_e$, and $\tau=10^{-13}$ s, where $m_e\approx9.1094\times10^{-31}$ kg is the electron rest mass. Then $\sigma\approx1.084\times10^4$ S/m and $\rho\approx9.226\times10^{-5}$ ohm-meters. A conductor with $L=1$ micrometer and $A=10^{-14}$ m$^2$ gives $R\approx9226$ ohms. The dimensions are $(\text{ohm}\cdot\text{meter})(\text{meter})/\text{meter}^2=\text{ohm}$.

These are teaching parameters, not a measured transistor. In particular, choosing $n$, $m$, and $\tau$ independently does not guarantee a realizable material. Before using the answer for a short channel, one would also need a velocity distribution and a transport mean free path to test the diffusive approximation.

## 3. A finite conductance even when transmission is perfect [22:31](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=1351s)

A mode is an independent propagating channel at a specified energy, determined by transverse confinement and the dispersion relation. It is not a drawn electron trajectory. Use $M$ for the number of transverse modes, excluding spin, and assume each mode has two equivalent spin states. Let $h$ be Planck's constant and let $\mu_S$ and $\mu_D$ be the source and drain electrochemical potentials in joules. Define the positive voltage magnitude $V=(\mu_S-\mu_D)/q$ for the current magnitude discussed below.

A simple state-counting derivation explains the conductance scale. Put a one-dimensional propagating state in a normalization length $\ell$. Allowed wave numbers are spaced by $2\pi/\ell$. The number of right-moving states in interval $dk$ is $\ell\,dk/(2\pi)$ per spin. A state moving at group velocity $v$ crosses a reference point at rate $v/\ell$. Multiplying state count by that rate gives $v\,dk/(2\pi)$. Since $dE=\hbar v\,dk$, where $\hbar=h/(2\pi)$, the flux per energy interval is $dE/h$ per spin.

The cancellation of velocity against the density of states is the hinge: faster states cross more frequently but occupy less wave-number interval per energy. Including two spin states gives a net current magnitude per perfectly transmitting mode of $(2q/h)\int[f_S(E)-f_D(E)]\,dE$, where $f_S$ and $f_D$ are reservoir occupation probabilities. At zero temperature the difference is one between $\mu_D$ and $\mu_S$ and zero outside that interval. Hence $I=(2q/h)(\mu_S-\mu_D)=(2q^2/h)V$.

For equivalent modes with transmission probability $\mathcal T$ approximately constant over the small bias window, the two-terminal conductance and resistance are

$$G=G_0M\mathcal T,\qquad G_0=\frac{2q^2}{h},\qquad R=\frac{1}{G_0M\mathcal T}.$$

With the SI values $q=1.602176634\times10^{-19}$ C and $h=6.62607015\times10^{-34}$ J·s, the conductance quantum is $G_0\approx77.4809$ microsiemens and its reciprocal is $12,906.4$ ohms. These constants are defined exactly in the SI; the displayed decimal results are rounded. The [NIST constants resource](https://www.nist.gov/pml/fundamental-physical-constants) is the reference for units and physical constants.

A perfectly transmitting single mode therefore has a finite two-terminal resistance. This statement assumes ideal equilibrium reservoirs, the stated spin degeneracy, linear response, and a propagating mode. A partially transmitting mode has less conductance than $G_0$; the quantum is not a lower bound on arbitrary single-mode conductance. Different conventions may count each spin state as a separate mode and then use $q^2/h$ rather than $2q^2/h$. Always check both the prefactor and the definition of $M$.

### The contacts remain visible

For $M=3$, $\mathcal T=0.8$, and $V=1$ mV, the model gives $G=185.954$ microsiemens, $R=5377.67$ ohms, and $I=0.185954$ microamperes. If transmission becomes perfect while the mode count remains three, resistance falls only to $4302.13$ ohms. Increasing transmission cannot remove the finite two-terminal injection resistance of the specified finite number of modes.

[Datta's treatment of coherent transport](https://doi.org/10.1142/8029) supplies the broader open-system framework and checks that a uniform ballistic conductor reproduces the mode-count conductance. The derivation above is a transparent one-dimensional teaching construction; it is not a substitute for calculating a realistic energy-dependent transmission function.

## 4. How the familiar length dependence returns [25:00](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=1500s)

To connect limits, introduce a phenomenological transmission model $\mathcal T=\lambda/(L+\lambda)$. Here $\lambda$ is specifically the backscattering mean free path appropriate to this model; its numerical relation to a microscopic collision length depends on dimensionality and angular scattering. This interpolation gives $\mathcal T\to1$ for $L/\lambda\to0$ and $\mathcal T\sim\lambda/L$ for $L/\lambda$ large.

Define $R_B=1/(G_0M)$ as the ballistic two-terminal resistance. Substituting the transmission model yields

$$R=R_B\left(1+\frac{L}{\lambda}\right)=R_B+R_B\frac{L}{\lambda}.$$

The first term remains as the channel becomes short. The second grows with length and dominates when $L/\lambda$ is large. Thus a bulk law proportional to length can be an excellent approximation in a long sample even though it omits a finite intercept. This is a limiting argument; the interpolation is not a universal exact solution for arbitrary contacts, scattering, or mode-dependent transmissions.

For a single spin-degenerate mode, compare $L/\lambda=10$ with $L/\lambda=0.1$. The resistances are $11R_B$ and $1.1R_B$, so shortening the length by a factor 100 reduces this total resistance by a factor 10. The channel contribution alone decreases by a factor 100. Confusing the channel contribution with the total measurement was precisely the error in the opening design argument.

Figure 1 makes the distinction visible: the contact term stays fixed while the length-dependent channel term contracts. A four-terminal measurement can distinguish a local voltage response from a two-terminal reservoir voltage difference, but the probe itself requires a physical model. One should not assert that every “measured resistance” is the same quantity. Measurement geometry and probe invasiveness are part of the specification.

![Gate above a source–channel–drain topology, followed by resistance bars showing a fixed contact term and a length-dependent channel term](../assets/transport-model.svg)

Figure 1. The topology identifies what the gate controls. The computed bars use the same scale: reducing L/λ from 10 to 0.1 changes total resistance from 11 Rᵦ to 1.1 Rᵦ. The interpolation, rather than a device simulation, supplies the numerical values. [Regenerate the figure](../scripts/build_figure.py).

## 5. Voltage and heat require an energy balance [28:03](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=1683s)

The source supplies electrons drawn from one distribution; the drain accepts electrons into another. An elastic ballistic channel can preserve each transmitted electron's energy while the outgoing population relaxes in the reservoirs. Under those idealizations, irreversible heating occurs in reservoirs or contact regions where the populations thermalize, rather than through inelastic collisions inside the channel.

The electrical power supplied to the complete steady-state circuit is $P=IV$. Under linear response with constant resistance this is also $I^2R$. For an ideal single mode at 1 mV, $I=77.4809$ nA and $P=77.4809$ pW. The power is finite even though the channel is collision-free. A symmetric ideal model can divide dissipation equally between the two reservoirs; energy-dependent transmission, asymmetric contacts, thermoelectric effects, and inelastic processes can change the split.

Electrochemical potential difference is not automatically identical to a locally measured electrostatic potential drop. The lecture's contact-drop picture is a useful reduced description, but a spatial potential profile requires self-consistent electrostatics and a probe definition. Likewise, assigning a term in an effective series resistance to a region does not by itself establish a microscopic local heating density.

## 6. From states to occupations to current [30:26](https://www.youtube.com/watch?v=6hWUwGnrIBQ&t=1826s)

The channel's density of states counts allowed states per unit energy, optionally normalized per length, area, or volume. For a total density of states $D(E)$, its units are states per joule; a volume-normalized version has units states per joule per cubic meter. A value “at an energy” still requires an energy interval to become a state count: approximately $D(E)\,dE$ states lie in a sufficiently small interval $dE$.

An allowed state need not be occupied. For an equilibrium reservoir at temperature $T$, introduce Boltzmann's constant $k_B$ and chemical potential $\mu$. Its Fermi occupation is $f(E)=1/[1+\exp((E-\mu)/(k_BT))]$. At nonzero temperature this is a smooth probability, not a rule that every state below the Fermi level is filled. The sharp step is a zero-temperature limit. The course will derive the channel states first and then their population statistics.

Equilibrium means the system has no net transport driven by the specified reservoir differences. A stationary nonequilibrium state can instead carry constant current while its local charge remains constant. If $N$ is the number of electrons in the channel and $J_S,J_D$ are incoming and outgoing particle rates, conservation gives $dN/dt=J_S-J_D$. Stationarity requires $J_S=J_D$, not that either rate vanish. This is how a constant channel population coexists with current.

The course proceeds from quantum wave functions and confinement to bands, density of states, reservoir statistics, general transport, and modes. It then applies these objects to MOSFET current and electrostatics, followed by confinement, strain, thermoelectricity, and quantum-dot devices. The order is a dependency chain: electrostatics changes energies, the spectrum supplies states, contacts supply occupations, and transmission turns their imbalance into current.

## Computational check

[The retained Python calculation](../scripts/check_models.py) implements the conductance and wave-number examples using explicit SI constants. It accepts no input, writes the numeric results to [a JSON record](../numerical-checks.json), and asserts independent magnitude checks. It is a scalar teaching calculation; it does not simulate a fabricated transistor or solve an electrostatic boundary-value problem.

## Exercises with worked solutions

**1. Recover a resistivity from the crossover model.**

For $L\gg\lambda$, $R\approx L/(G_0M\lambda)$. Match this to $\rho L/A$ to obtain $\rho=A/(G_0M\lambda)$. This match assumes $M$ and $\lambda$ remain fixed as length changes. It relates a mode-based description to a bulk coefficient under the same conditions; it does not make resistivity independent of cross section when the mode count changes non-classically.

**2. Is $G_0$ the minimum conductance of a single mode?**

No. With one mode and transmission $\mathcal T=0.2$, $G=0.2G_0$. As transmission approaches zero, the conductance approaches zero. For the stated degeneracy and unit transmission, $G_0$ is the contribution of a fully open mode. A claimed lower bound confuses a quantized plateau with an arbitrary partially transmitting channel.

**3. Test stationary charge conservation.**

If $J_S=10^{12}$ electrons/s and $J_D=0.9\times10^{12}$ electrons/s remain unequal for 1 ns, then $\Delta N=(J_S-J_D)\Delta t=100$ electrons accumulate. The electrical charge change is $-100q$. Such a state is not stationary. In a physical device the resulting potential change usually modifies the rates; treating them as indefinitely fixed would be inconsistent with self-consistency.

**4. Why does a finite two-terminal resistance not prove internal Joule heating?**

The resistance relates reservoir current to a reservoir electrochemical-potential difference. An elastic scattering region can change transmission without transferring energy to local lattice degrees of freedom. Dissipation then requires relaxation elsewhere, such as the reservoirs. Locating heat demands energy-resolved currents or a microscopic energy-transfer model, beyond a resistance value alone.

**5. What happens to the single-mode current when the mode edge sits at the source chemical potential?**

Section 3 assumed a mode that propagates at every energy inside the bias window. Let the mode instead open only above an edge energy $E_c$, with unit transmission above it. Write $\eta_S=(\mu_S-E_c)/(k_BT)$ and $\eta_D=(\mu_D-E_c)/(k_BT)$. The current is $I=(2q/h)\int_{E_c}^{\infty}[f_S(E)-f_D(E)]\,dE$. An antiderivative of the Fermi function is $-k_BT\ln[1+e^{-(E-\mu)/(k_BT)}]$, which vanishes as $E\to\infty$. Evaluating it at $E_c$ gives

$$I=\frac{2qk_BT}{h}\Big[\ln\big(1+e^{\eta_S}\big)-\ln\big(1+e^{\eta_D}\big)\Big].$$

First test the limit. If the edge lies many $k_BT$ below both chemical potentials, then $\ln(1+e^{\eta})\approx\eta$ and the bracket becomes $\eta_S-\eta_D$. The current is then $(2q/h)(\mu_S-\mu_D)=G_0V$ at any temperature, which recovers Section 3. The temperature cancels because the window integral of $f_S-f_D$ equals $\mu_S-\mu_D$ whenever no edge truncates it.

Now set $E_c=\mu_S$ at 300 K, where $k_BT=25.85$ meV. For $V=1$ mV the formula gives $I=38.37$ nA, against $G_0V=77.48$ nA for a fully open mode, so the conductance is $0.495G_0$. The small-bias limit is $G_0f(E_c)=G_0/2$, because only the half-occupied states at the edge respond. For $V=0.1$ V the current is 1.347 μA, only 0.174 of $G_0V$. As the drain chemical potential falls below the edge, the current approaches $(2qk_BT/h)\ln2=1.388$ μA and stops responding to $V$. The mode is present in both calculations. What changes is how much of the bias window the mode actually covers. A mode count without its edge position relative to $\mu_S$ and $\mu_D$ does not determine the current.

**6. Is the Drude example of Section 2 self-consistent for a 1 μm and a 10 nm channel?**

Use the example parameters $m=0.26m_e$ and $\tau=10^{-13}$ s at $T=300$ K. The relaxation-time model needs a speed to turn $\tau$ into a distance. Choose the root-mean-square thermal speed $v_{\rm rms}=\sqrt{3k_BT/m}\approx2.29\times10^5$ m/s of a nondegenerate three-dimensional gas. The free-path estimate is $\lambda\approx v_{\rm rms}\tau\approx22.9$ nm. Another reasonable average speed changes this value by a factor of order one, so read it as a scale, not a measurement.

For $L=1$ μm, $L/\lambda\approx43.7$, so many relaxation events occur during transit and the local law $J=\sigma E$ is plausible. For $L=10$ nm, $L/\lambda\approx0.437$, so most carriers cross without a relaxation event and the derivation's premise fails. Next test the linear-response assumption in the long device. A 1 V bias across 1 μm gives $E=10^6$ V/m and a drift speed $v_d=q\tau E/m\approx6.76\times10^4$ m/s, which is 0.295 of $v_{\rm rms}$. The derivation assumed a small shift of a thermal distribution; a drift speed of about 30% of the thermal speed is no longer a small shift. Carrier heating and an energy-dependent $\tau$ can then matter. The corresponding mobility $q\tau/m\approx676$ cm²/(V·s) is a parameter of this model, not of a particular material. One model input set can therefore be self-consistent at low field in a long sample and inconsistent both in a short sample and at high field.

Boundaries: linear-response, noninteracting elastic derivation with ideal reservoirs; the crossover is phenomenological. Caption-reading coverage is complete for this lecture; audiovisual slide verification remains pending. [Coverage ledger](../source-map.html) · [Markdown mirror](lecture-02.md)
