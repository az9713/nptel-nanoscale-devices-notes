LECTURE 01 · INTRODUCTION

# Why transistor scaling changes the transport problem

A transistor can become short enough that the usual explanation of its resistance no longer describes its channel.

Source: Prof. Vishvendra Singh Poonia, IIT Roorkee. [Recording, 32:25](https://www.youtube.com/watch?v=EzOXKmvm85U). Official NPTEL English captions provide the topic order and section timestamps. The calculations and exercises are teaching extensions.

## The design decision

Suppose an engineer shortens a semiconductor channel from 1 micrometer to 10 nanometers while keeping the material and cross section fixed. A bulk resistance formula predicts a hundredfold reduction in resistance. Should the engineer budget a hundredfold increase in current at the same voltage?

The question is consequential because an incorrect transport model also misplaces the heat source. A device may transport electrons across its channel with almost no scattering while the complete electrical circuit still dissipates power. We will retain the same source–channel–drain structure throughout this chapter and ask exactly which approximation fails as its length decreases.

## 1. A transistor controls a current [01:13](https://www.youtube.com/watch?v=EzOXKmvm85U&t=73s)

A transistor is a semiconductor device in which a control terminal changes the current between two other terminals. The two functions emphasized here are switching and amplification. Switching uses two sufficiently distinguishable operating ranges to represent logic states. Amplification uses the response near an operating point to make a small input signal control a larger output signal supplied by an external power source.

For the field-effect transistor considered in this course, call the carrier-supplying terminal the source, the collecting terminal the drain, and the control terminal the gate. These names describe an operating convention; left and right on a drawing do not define the terminals. For an n-channel device under the usual positive drain bias, electrons move predominantly from source to drain while conventional electrical current has the opposite direction.

Let $I_D$ denote conventional drain current, measured in amperes, and let $V_{GS}$ and $V_{DS}$ denote gate-to-source and drain-to-source voltage, measured in volts. A compact device description is the function $I_D=F(V_{GS},V_{DS})$ at a specified temperature and device geometry. The function is the object we ultimately want to predict. The gate changes the channel's charge and energy landscape, thereby changing this function.

Amplification depends on a derivative of that function. The transconductance, $g_m=(\partial I_D/\partial V_{GS})_{V_{DS}}$, has units of amperes per volt, or siemens. For a small gate perturbation $\delta V_{GS}$ at fixed drain voltage, the first-order current change is $\delta I_D\approx g_m\delta V_{GS}$. This is a local approximation, not a claim that the whole current–voltage curve is linear. Switching instead asks whether moving the gate between chosen voltages gives an adequate ratio of on-current to off-current.

Neither function makes a transistor an energy source. A gate signal controls energy delivered by the bias supply. Likewise, an ideally insulating gate can draw negligible direct current while still requiring energy to charge and discharge its capacitance during switching. The distinction between control and energy supply will matter again when we separate channel transport from dissipation in reservoirs.

## 2. Why integration changed the relevant question [04:44](https://www.youtube.com/watch?v=EzOXKmvm85U&t=284s)

Vacuum diodes provided rectification, and vacuum triodes added electrical control of current. Solid-state transistors made it possible to perform control functions in a compact structure without a heated vacuum-tube cathode. The historical point that matters for device physics is the move from assembling separate switching elements to fabricating large numbers of interconnected elements on one substrate.

The opening lecture's history is deliberately broad. A primary experimental report is Bardeen and Brattain's [1948 paper on the semiconductor triode](https://doi.org/10.1103/PhysRev.74.230). The 1947 point-contact demonstration should not be conflated with the later development of practical junction transistors or MOS integrated circuits. These were related but distinct achievements, and the model of one device cannot be inferred merely from the word “transistor.”

A bipolar junction transistor, abbreviated BJT, uses interacting electron and hole populations and a base terminal to control current. A field-effect transistor, abbreviated FET, uses an electric field to change conduction. Both families remain useful. This course concentrates on the FET because its gate-controlled channel provides a direct way to examine how electrostatics and transport interact when dimensions shrink.

Integration changes the optimization problem. An isolated device might be judged primarily by gain or maximum current. A processor or memory also constrains occupied area, wiring, switching energy, leakage, variability, and manufacturing yield. Reducing transistor size can improve some of these quantities while worsening others. Greater transistor count therefore does not, by itself, prove greater application performance or lower total system power.

## 3. The MOSFET as a controlled transport channel [14:49](https://www.youtube.com/watch?v=EzOXKmvm85U&t=889s)

A metal–oxide–semiconductor field-effect transistor, or MOSFET, places a gate electrode across a thin insulating layer from a semiconductor. In a planar picture the gate, oxide, and semiconductor form a vertical stack. The source and drain contact a channel that runs laterally through the semiconductor. “Metal” and “oxide” are historical names; the actual gate and insulating materials depend on the technology.

The gate's electric field changes the channel potential. An electron's potential energy changes with electric potential, so this field changes the energetic accessibility of the channel and the number of carriers available for transport. Two questions must be solved together: which electronic states the channel permits, and how the contacts populate those states. A channel geometry alone does not determine a current.

Define $L$ as the physical source-to-drain channel length in meters and $A$ as its effective conducting cross-sectional area in square meters when a three-dimensional bulk approximation is appropriate. Define $T$ as absolute temperature in kelvins. Our design comparison initially holds $A$, material, temperature, and contact conditions fixed while changing $L$. This isolates one transport effect; real transistor scaling changes many dimensions and often the architecture as well.

The MOSFET is often introduced as a three-terminal element, but a bulk MOSFET also has a body terminal. Holding the body at a specified potential is an assumption, not the disappearance of that terminal. Later electrostatics chapters must track its influence on threshold voltage. For now the reduced source–channel–drain subsystem is enough to expose why a transport law can fail.

## 4. Exponential component growth does not specify a transport law [20:14](https://www.youtube.com/watch?v=EzOXKmvm85U&t=1214s)

Moore's law describes a historical trend in the number of components economically integrated on a chip. Gordon Moore's [1965 article](https://doi.org/10.1109/JPROC.1998.658762) (reprinted in Proc. IEEE in 1998) originally described an approximately annual increase in economically favorable component complexity; the familiar two-year formulation belongs to its subsequent development. It is an empirical and economic observation, not a conservation law or a theorem guaranteeing future fabrication progress.

Let $N(t)$ be an idealized component count at time $t$, let $N_0$ be the count at a reference time $t_0$, and let $\tau_d$ be the doubling time in the same time units. Repeated doubling gives

$$N(t)=N_0\,2^{(t-t_0)/\tau_d}.$$

Taking a base-two logarithm yields $\log_2[N(t)/N_0]=(t-t_0)/\tau_d$. A straight line on this semilogarithmic plot therefore corresponds to exponential growth of the count. A straight-looking trend on a log plot should never be interpreted as linear growth in the underlying quantity.

There is a separate geometric inference. Suppose, as a teaching idealization, that usable chip area and packing efficiency remain fixed, and that every component's two lateral dimensions scale together by a factor $s$. Its area scales as $s^2$, so its count scales as $1/s^2$. Doubling count then requires $s=1/\sqrt{2}\approx0.707$, rather than $s=1/2$. A factor-two area improvement does not imply a factor-two channel-length improvement.

The lecture explicitly distinguishes a modern technology-node name from the measured channel length. Preserve that distinction in any calculation: a commercial “nanometer” label cannot be substituted for $L$ without an actual dimension specification. Statements in the recording about contemporary nodes refer to its recording era, not to the state of manufacturing in November 2026. No current node-performance comparison is inferred here.

A second dimensional check concerns atoms. Dividing a 10 nm length by a representative atomic length of 0.1 nm gives 100 length intervals along a line. That is an order-of-magnitude illustration, not the number of atoms in the entire channel. A three-dimensional atom count also requires width, thickness, lattice structure, and an appropriate lattice spacing. Even an innocent dimensional estimate becomes misleading if a one-dimensional ratio is read as a volume count.

## 5. The ratio that invalidates the bulk extrapolation [28:31](https://www.youtube.com/watch?v=EzOXKmvm85U&t=1711s)

The familiar macroscopic picture has electrons repeatedly scattering as they cross a conductor. Scattering changes the electron's propagation state; depending on its mechanism, it may change momentum, energy, or both. Thermal lattice vibrations, defects, impurities, and interfaces can contribute. A perfect periodic lattice is not simply an array of classical obstacles that resist every passing electron. Band theory will replace that picture with electronic waves in a periodic potential.

A mean free path is a characteristic distance associated with a specified scattering process. Write $\lambda$ for the relevant transport mean free path in meters. It depends on material, carrier energy, temperature, dimensionality, and scattering mechanism. The lecture's roughly 0.1 micrometer value is an illustrative scale, not a universal semiconductor constant. Also distinguish momentum relaxation, phase coherence, and energy relaxation lengths: the same experiment need not measure all three.

Define the dimensionless ratio $r=L/\lambda$. When $r$ is much larger than one, many momentum-randomizing events can occur during passage through the channel, and a local diffusive description may be useful. When $r$ is much smaller than one, the channel is approximately ballistic with respect to that scattering mechanism. When $r$ is near one, neither limiting description can simply discard its correction terms.

### Worked comparison: the shrinking channel

Choose $\lambda=100$ nm as a specified teaching value. For $L=1000$ nm, $r=10$; for $L=10$ nm, $r=0.1$. The first device supports a diffusive approximation much more plausibly than the second. To quantify the intuition, additionally assume independent scattering events with a constant rate per traveled distance. The probability $P_0(x)$ of no event over distance $x$ then satisfies $dP_0/dx=-P_0/\lambda$, with $P_0(0)=1$. Separating variables and integrating gives $P_0(L)=\exp(-L/\lambda)$.

The two probabilities are $e^{-10}\approx0.0000454$ and $e^{-0.1}\approx0.9048$. Under this deliberately simple model, shortening the channel changes a nearly certain scattering history into a roughly 90% chance of no event along the specified travel distance. This is not yet a device transmission probability: backscattering, path length, energy dependence, and interfaces require a more detailed model. It is a diagnostic of why an assumption has changed.

The bulk law uses resistivity $\rho$, measured in ohm-meters, to give $R=\rho L/A$, with resistance $R$ in ohms. That expression assumes the sample supports a local constitutive relation and that its measured resistance is dominated by the corresponding bulk contribution. Keeping the same $\rho$ while taking $L$ into the ballistic regime violates the premise used to interpret $\rho$. A formula cannot validate its own extrapolation.

The answer to the opening design question is therefore that the hundredfold increase is unsupported. The complete two-terminal device includes injection from contacts and removal into contacts. [Datta's open-system transport treatment](https://doi.org/10.1142/8029) makes the structural point explicit: an isolated channel Hamiltonian is insufficient to determine a steady-state resistance. The next lecture derives an elementary finite contact-resistance scale and shows how a length-dependent contribution reappears in the diffusive limit.

## 6. What this model captures and leaves unresolved

The ratio $L/\lambda$ diagnoses the relevance of a chosen scattering mechanism. It does not determine every quantum effect. Confinement compares a transverse dimension with an electronic wavelength; phase coherence compares a path with a coherence length. A ballistic device is still a quantum system. “Ballistic” and “quantum” are overlapping descriptions, not mutually exclusive categories on a single size ladder.

This chapter has not computed a MOSFET current, a self-consistent gate potential, or a heat-generation profile. It has identified the state variables and approximation boundary needed before those calculations can be trusted. The running example holds geometry other than length fixed and therefore should not be mistaken for a manufacturing scaling forecast.

## Exercises with worked solutions

**1. Derive the length factor implied by fourfold component density.**

At fixed chip area and packing efficiency, let both lateral dimensions scale by $s$. Component area becomes $s^2$ times its old value, and density becomes $1/s^2$ times as large. Setting $1/s^2=4$ gives $s=1/2$. The answer depends on two-dimensional similarity; changing wiring or packing efficiency would invalidate the inference.

**2. Find the length for a 50% zero-scattering probability.**

Under the independent constant-rate model, set $e^{-L/\lambda}=1/2$. Taking logarithms gives $-L/\lambda=-\ln2$, hence $L=\lambda\ln2$. For $\lambda=100$ nm this is 69.315 nm. A 50% chance of no event is a crossover diagnostic, not an assertion that the device conductance is exactly half its ballistic value.

**3. Diagnose an atomic-count claim.**

A claim that a 10 nm channel contains 100 atoms uses only length divided by an assumed 0.1 nm atomic length. That estimates positions along a line. For an illustrative simple-cubic box 10 nm long, 5 nm wide, and 2 nm thick with spacing 0.1 nm, the site count is approximately $(10/0.1)(5/0.1)(2/0.1)=100,000$. Real silicon has a different crystal basis and spacing. The exercise exposes the missing dimensions; it does not estimate a real silicon device's atom count.

**4. Can a negligible gate direct current establish negligible switching energy?**

No. If the gate is modeled as capacitance $C$ and charged to voltage $V$, the stored electrostatic energy is $CV^2/2$. Charging and discharging through an ordinary resistive driver costs energy even if the insulating gate has zero steady direct current. The static-current and dynamic-energy claims concern different operating processes.

**5. How much does an 18-month versus 24-month doubling time change a ten-year forecast?**

The recording quotes the doubling period as roughly 18 to 24 months. Use the idealized law $N(t)=N_0\,2^{(t-t_0)/\tau_d}$ over $t-t_0=10$ years. For $\tau_d=1.5$ years the growth factor is $2^{10/1.5}=2^{6.667}\approx101.6$. For $\tau_d=2$ years it is $2^{5}=32$. The two forecasts differ by the factor $2^{10/1.5-10/2}=2^{5/3}\approx3.17$, although the two doubling times differ by only a factor $4/3$. An uncertainty in an exponent's rate is multiplied by the elapsed time, so a long extrapolation magnifies it.

Now convert each count into a lateral length factor under the fixed-area similarity assumption of Section 4. Count scales as $1/s^2$, so $s=(N/N_0)^{-1/2}$. The results are $s\approx0.0992$ for 18 months and $s\approx0.177$ for 24 months. These two values imply very different channel lengths after a decade. Neither value is a channel-length prediction, because real technology generations also changed packing efficiency, die area and device architecture. The calculation shows only that the quoted range of the empirical trend is too wide to fix a length scale over ten years.

**6. Show that the model's mean free path is the mean distance between events, then combine two mechanisms.**

The recording defines the mean free path as the average distance between consecutive collisions. Test that the constant-rate model of Section 5 agrees with this definition. The probability that the first event lies between $x$ and $x+dx$ is the probability of no event up to $x$ multiplied by the event probability $dx/\lambda$ in the next interval. The first-event density is therefore $p(x)=e^{-x/\lambda}/\lambda$ for $x\ge0$. Its mean is

$$\langle x\rangle=\int_0^\infty x\,\frac{e^{-x/\lambda}}{\lambda}\,dx=\lambda,$$

after one integration by parts. The model's $\lambda$ is thus the mean free flight. Because the event rate is constant, the same distribution applies after every event, so $\lambda$ is also the mean distance between consecutive events.

Now let two independent mechanisms act together, with $\lambda_1=100$ nm and $\lambda_2=50$ nm. A zero-scattering history must avoid both kinds of event. Independence multiplies the two survival probabilities: $P_0(L)=e^{-L/\lambda_1}e^{-L/\lambda_2}=e^{-L/\lambda_c}$, with $1/\lambda_c=1/\lambda_1+1/\lambda_2$. Here $\lambda_c=33.3$ nm, and for $L=10$ nm the survival probability is $e^{-0.3}\approx0.741$, against 0.905 for the first mechanism alone. Rates per distance add; mean free paths do not. The result requires independent mechanisms with distance-independent rates. It is not yet a rule for adding mobilities, because a mobility also averages over carrier energies and weights each event by how much momentum it removes.

The [scaling and free-flight lab](../scripts/scaling_lab.py) tests these models independently of the closed forms. It draws 400,000 seeded exponential flights, compares the zero-event fractions at 10, 69.3 and 300 nm and the mean flight with the model, integrates $dP_0/dx=-P_0/\lambda$ by fourth-order Runge–Kutta, simulates the two-mechanism case, and checks the scaling figures in Exercises 1, 3 and 5. It takes no input, uses only the Python standard library and writes [its receipt](../scaling-checks.json). It tests the teaching model, not a measured device.

Source boundary: official captions read sequentially through the closing discussion; no audiovisual verification of slides. Historical corrections and formal extensions are identified in the exposition. [Coverage ledger](../source-map.html) · [Markdown mirror](lecture-01.md)
