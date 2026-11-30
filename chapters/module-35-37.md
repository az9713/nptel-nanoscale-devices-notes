LECTURES 35–37 · FROM TWO TERMINALS TO A FIELD-EFFECT TRANSISTOR

# The MOSFET as a controlled barrier

The gate changes the accessible spectrum; the drain changes the reservoir imbalance. Their combination enables switching and gain.

Source spine: [L35: Introduction to MOSFET](https://www.youtube.com/watch?v=MTnUmVAV1Ec), [L36: Introduction to MOSFET II](https://www.youtube.com/watch?v=eJ9AldCJh94), and [L37: A Barrier Controlled Device](https://www.youtube.com/watch?v=Ke8zs9pVn9E). All three official captions were read sequentially. The barrier-current integral, load-line derivative and verified numerical example provide the quantitative closure for the source's qualitative diagrams.

## Control current without supplying it through the gate

A two-terminal channel becomes useful as a transistor when a third electrode changes its conduction. An ideal insulating gate supplies an electric field, while the source and drain supply mobile carriers and electrical power. In our running model, a gate-dependent band threshold $E_b=0.30\,\mathrm{eV}-q(0.55)V_{GS}$ controls a one-valley parabolic channel at 300 K. The 0.55 is a chosen electrostatic lever arm, not a measured material constant. A resistive drain load turns its gate-controlled current into an amplified output voltage.

## 1. Separate the gate capacitor from the transport path [L35 10:20](https://www.youtube.com/watch?v=MTnUmVAV1Ec&t=620s)

A conventional enhancement nMOS has n-type source and drain regions in a p-type body, with an insulated gate above the region joining them. Positive gate-to-body bias repels holes from the surface, exposes depleted acceptor charge, and eventually produces an electron-rich inversion layer. The channel type is n even though the underlying body is p. A pMOS reverses the carrier and doping polarities: p-type source/drain in an n-type body, with sufficiently negative gate bias creating a hole channel.

There are normally four electrical terminals: gate, source, drain and body. A three-terminal abstraction fixes or ties the body potential; the body can affect threshold and junction bias when that restriction is relaxed. The insulated-gate approximation sets steady gate leakage to zero. It does not set gate displacement current to zero during switching: charging the gate capacitance requires circuit current and energy. Tunneling through an ultrathin insulator is a separate nonideality.

Along source–drain, transport supplies current. Across gate–insulator–semiconductor, electrostatics controls band bending and charge. The labels “metal–oxide–semiconductor” describe the canonical stack; a device model still has to state its actual electrode, dielectric and semiconductor properties. No current technology-node dimension is inferred from the historical images discussed in the lecture captions.

For nMOS, define $V_{GS}=V_G-V_S$, $V_{DS}=V_D-V_S$, with positive conventional drain current entering the drain and leaving the source. Electrons travel source to drain. Thus this usual positive drain current equals our earlier $q$ times the source-to-drain electron flux, although its physical charge-flow direction is opposite. For pMOS, it is often cleaner to use positive magnitudes $V_{SG}$, $V_{SD}$ and source-to-drain hole current; do not reuse nMOS signs without conversion.

## 2. Read equilibrium bands before applying a bias [L36 25:06](https://www.youtube.com/watch?v=eJ9AldCJh94&t=1506s)

In isolated n-type and p-type pieces, the Fermi levels lie at different positions relative to their local band edges. Once joined in thermal equilibrium, a common electrochemical potential must describe the connected electron system. Charge redistribution produces electrostatic band bending. In an n–p–n source–body–drain cross section, the conduction edge rises through the central p-type region, creating a barrier for conduction electrons from either contact.

Band edges $E_c(x),E_v(x)$ and electrochemical potential $\mu$ are distinct lines. A flat equilibrium $\mu$ does not imply flat band edges or a vanishing built-in electric field. In a homojunction with nearly constant band gap, both edges shift by the same electrostatic energy; heterojunction band offsets and gap changes require additional terms. The source's joined-band construction is a homojunction picture.

Zero net current means forward and reverse fluxes balance. It does not mean every microscopic electron is motionless, or that no thermally excited electron ever crosses a finite barrier. A gate can lower the barrier and increase both opposing fluxes while their difference remains zero at $V_{DS}=0$.

## 3. Positive gate potential lowers electron potential energy [L37 12:27](https://www.youtube.com/watch?v=Ke8zs9pVn9E&t=747s)

Use $q>0$, electron charge $-q$, and electrostatic potential $\phi$. The electronic potential-energy shift is $U=-q\phi$, so a positive surface potential lowers electron band energies. In a simple differential description, write

$$dE_b=-q\alpha_G\,dV_{GS}-q\alpha_D\,dV_{DS}+dU_{\rm charge}.$$

The lever arms describe electrostatic coupling at a stated operating point, and the final term allows the mobile-charge feedback that a rigid-barrier model neglects. In an intended well-controlled device, the gate strongly moves the source injection barrier while direct drain control is weak. The actual values require a capacitance or Poisson solution, and can vary with bias. They are not guaranteed to be unity or constant.

With an ideal insulated gate and $\mu_S=\mu_D$ at equal contact temperatures, the connected source–channel–drain subsystem can remain in equilibrium as gate bias changes its spectrum. Its population changes because the band edges move relative to the common reservoir potential. The distribution as a function of absolute energy can remain the same Fermi function while occupation of individual gate-shifted states changes. This distinction avoids the false inference that an unchanged common Fermi level implies unchanged carrier density.

A finite drain voltage sets $\mu_D=\mu_S-qV_{DS}$ in our convention. It also changes drain-side electrostatics and potentially the barrier shape. Even when a well-screened long-channel source barrier remains almost fixed, the drain-injected occupation above that barrier falls. Current therefore follows the difference between populated incident streams.

## 4. Close the barrier picture with a transport integral [L37 21:36](https://www.youtube.com/watch?v=Ke8zs9pVn9E&t=1296s)

Approximate a smooth, wide 2D parabolic top-of-barrier region by thresholds $E_b+\hbar^2k_y^2/(2m^*)$. Neglect tunneling below the barrier, reflection above it, inelastic scattering and subband mixing. The spin-excluded mode count is $M_b(E)=C\sqrt{E-E_b}\Theta(E-E_b)$ with $C=g_vW\sqrt{2m^*}/(\pi\hbar)$. Substitution into Landauer current gives

$$I_D=\frac{2q}{h}C(k_BT)^{3/2}\frac{\sqrt\pi}{2}\left[F_{1/2}(\eta_S)-F_{1/2}(\eta_D)\right],\quad \eta_i=\frac{\mu_i-E_b}{k_BT}.$$

This follows by shifting energy to the barrier and using the normalized integral defined in the preceding module. It vanishes identically at equal chemical potentials for any gate-shifted $E_b$. Differentiating with respect to drain bias at zero bias, while holding the equilibrium barrier fixed, recovers the $F_{-1/2}$ linear conductance. Thus nonlinear current and small-signal conductance use adjacent Fermi-integral orders.

In the nondegenerate limit for both incident populations, $F_{1/2}(\eta_i)\approx e^{\eta_i}$, so

$$I_D\approx I_*e^{(\mu_S-E_b)/(k_BT)}\left(1-e^{-qV_{DS}/(k_BT)}\right),\qquad I_*=\frac{2q}{h}C(k_BT)^{3/2}\frac{\sqrt\pi}{2}.$$

Barrier height affects this supply exponentially, with a negative exponent for an increasing barrier. This is the thermal occupation tail combined with a specified transmission model. At a fixed total incident energy, a reciprocal elastic two-terminal barrier does not acquire unequal transmission solely because the electron approaches from the opposite side. The directional current asymmetry comes from reservoir occupations, available incident modes and their energies relative to the common barrier. Avoid mistaking unequal thermally supplied fluxes for a violation of scattering reciprocity.

At sufficiently positive drain bias, drain back-injection becomes negligible and the current approaches its source supply. This already gives a route to ballistic current saturation without requiring collisions to clamp the velocity. The approximation must be reconsidered when drain bias significantly lowers the source barrier or changes charge. [Natori's 1994 ballistic MOSFET paper](https://tsukuba.repo.nii.ac.jp/record/7629/files/JAP_76-8.pdf) is a primary treatment of current without a mobility parameter; our simple model exposes its basic injection logic while omitting a full self-consistent device solution.

## 5. Derive amplification from the load line [L36 10:08](https://www.youtube.com/watch?v=eJ9AldCJh94&t=608s)

Connect the drain through resistance $R_D$ to a fixed supply $V_{DD}$, ground the source, and bias the gate. Kirchhoff's law requires $V_{DD}=I_DR_D+V_{DS}$. The operating point simultaneously satisfies this load line and the nonlinear device relation $I_D(V_{GS},V_{DS})$. Their intersection, rather than an arbitrary point on a current curve, determines the actual drain voltage.

At a chosen operating point define transconductance $g_m=\partial I_D/\partial V_{GS}$ and output conductance $g_{ds}=\partial I_D/\partial V_{DS}$, with the other independent terminal voltages fixed. Differentiating the load equation with a fixed supply gives

$$\delta I_D=g_m\delta V_{GS}+g_{ds}\delta V_{DS},\qquad A_v=\frac{\delta V_{DS}}{\delta V_{GS}}=-\frac{g_m}{1/R_D+g_{ds}}=-g_m(R_D\parallel r_o),\quad r_o=1/g_{ds}.$$

The negative sign is voltage inversion: a higher gate voltage increases current and increases the resistor's voltage drop, lowering the drain output. Large $g_m$ and small $g_{ds}$ favor gain. The supply provides output power; an almost current-free gate does not create energy. At finite frequency gate capacitances, load capacitance and transit dynamics limit the quasistatic result.

The source's illustrative change from 0.50 to 0.75 V at the gate, paired with 8 to 6 V at the drain, gives a secant gain of −8. Those numbers are explicitly qualitative in the captioned discussion; they are not a measured device or a differential derivative. Our lab instead solves a specified transport integral and load equation, then compares its derivative gain to two independently solved neighboring load points.

![Gate-dependent conduction-edge barriers at equal source and drain potentials; model output curves intersect a fixed resistive load line](../assets/mosfet-barrier-load.svg)

Left: an original qualitative band schematic, with constant source/drain electrochemical potential and a gate-controlled central barrier. It is not a Poisson solution. Right: calculated top-of-barrier current curves for the explicitly specified parabolic model, intersecting a 0.8 V supply and 15 kΩ load. The white point is the computed gate-0.45-V operating point.

## 6. Worked consequences and solved exercises

**Lower a subthreshold barrier by one thermal energy**

At fixed source chemical potential and sufficiently large drain bias, nondegenerate current is proportional to $e^{-E_b/(k_BT)}$. Lowering the barrier by $k_BT$ multiplies current by $e$. At 300 K, $k_BT/q=25.85$ mV. With a gate lever arm 0.55, the required gate increment is $25.85/0.55=47.0$ mV. This is a local exponential-regime statement; it does not extend unmodified into strong degenerate inversion.

**Why can a gate create a channel without a drain current?**

Set $V_{DS}=0$ so $\mu_S=\mu_D$. Lowering $E_b$ increases both $F_{1/2}(\eta_S)$ and $F_{1/2}(\eta_D)$ equally; their difference stays zero. The occupation and charge integral, involving their sum, increases. Conductance at infinitesimal applied bias can therefore increase greatly while zero-bias net current remains zero.

**A local amplifier calculation**

Suppose a verified operating point has $g_m=0.8$ mS, $g_{ds}=20$ μS and $R_D=10$ kΩ. The effective output resistance is $1/(100+20)$ μS = 8.333 kΩ, giving $A_v=-6.667$. A 10 mV small gate increment predicts −66.7 mV at the drain, provided the shifted operating point remains near the linearization and has adequate supply headroom.

**Check the sign of an electron band shift**

Increase surface electrostatic potential by 0.1 V with everything else referenced to the same ground. Electron potential energy changes by $-q(0.1\,\mathrm V)=-0.1$ eV. Conduction and valence edges shift down in a fixed-gap homojunction picture. Replacing electron charge by its positive magnitude without the minus sign would reverse the predicted gate action.

**How much drain bias saturates the current, and what then sets the output conductance?**

In the nondegenerate rigid-barrier formula of Section 4, $I_D=I_{\rm sat}(1-e^{-u})$ with $u=qV_{DS}/(k_BT)$ and $I_{\rm sat}=I_*e^{(\mu_S-E_b)/(k_BT)}$. The current reaches 90% of $I_{\rm sat}$ when $e^{-u}=0.1$, so $V_{DS}=(k_BT/q)\ln10=59.5$ mV at 300 K, and 99% at $(k_BT/q)\ln100=119.1$ mV. A rigid ballistic barrier therefore saturates after a few thermal voltages. No velocity limit and no pinch-off is involved.

Differentiate to obtain the output conductance: $g_{ds}=(qI_{\rm sat}/k_BT)e^{-u}$. Take $I_{\rm sat}=10$ μA and $V_{DS}=0.2$ V, where $e^{-u}=4.37\times10^{-4}$. Then $g_{ds}=169$ nS and $r_o=5.92$ MΩ. Now restore the direct drain term of Section 3, $dE_b=-q\alpha_D\,dV_{DS}$, with a small $\alpha_D=0.05$ and $u\gg1$. The current becomes proportional to $e^{q\alpha_DV_{DS}/(k_BT)}$, and its contribution to the output conductance is $g_{ds}=\alpha_DqI_D/(k_BT)=19.34$ μS. Neglecting the rigid term (0.169 μS, under 1% of it), as $u\gg1$ permits, gives $r_o=51.7$ kΩ. A drain lever arm of only 5% lowers the output resistance by a factor of about 115 relative to the rigid value.

The amplifier consequence follows from Section 5. In the same exponential regime $g_m=\alpha_GqI_D/(k_BT)=212.7$ μS for $\alpha_G=0.55$. The intrinsic gain $g_m/g_{ds}$ is 1260 for the rigid barrier but $\alpha_G/\alpha_D=11.0$ with drain coupling. The ratio of lever arms, which is set by electrostatic design, limits the achievable gain. The rigid-barrier transport model alone cannot predict it. Charge feedback, which the term $dU_{\rm charge}$ represents, can change both lever arms at a given operating point.

**When does the nondegenerate current formula stop being accurate in the running model?**

Use the running barrier $E_b=0.30\,\mathrm{eV}-0.55qV_{GS}$ with $\mu_S=0$, $W=1$ μm and $m^*=0.2m_e$ at 300 K, as in the lab. The prefactor is $I_*=(2q/h)C(k_BT)^{3/2}\sqrt\pi/2=208.2$ μA. At large drain bias the exact source-limited current is $I_*F_{1/2}(\eta_S)$, while the nondegenerate approximation replaces $F_{1/2}(\eta_S)$ by $e^{\eta_S}$. The approximation always overestimates, because $1/(1+e^{x-\eta})<e^{\eta-x}$ for every $x$.

The reduced source potential is $\eta_S=-(0.30-0.55V_{GS})/(k_BT)$ with $V_{GS}$ in volts and energies in eV. The relative overestimate, $e^{\eta_S}/F_{1/2}(\eta_S)-1$, grows as the barrier falls. At $V_{GS}=0.2$ V, $\eta_S=-7.35$ and the overestimate is 0.023%. At 0.3 V, $\eta_S=-5.22$ and it is 0.19%. At 0.45 V, the lab's load-line gate bias, $\eta_S=-2.03$; the exact current is 26.13 μA against 27.32 μA, an overestimate of 4.5%. At 0.6 V the barrier lies below $\mu_S$, $\eta_S=1.16$, and the exact current is 363.5 μA against 664.3 μA, so the exponential formula is wrong by a factor of 1.83.

The leading correction $-e^{2\eta}/2^{3/2}$ of the previous module's expansion explains the trend: the relative error is about $e^{\eta_S}/2^{3/2}$ until $\eta_S$ approaches zero. A designer can use the exponential law to read subthreshold slopes. Above threshold the Fermi integral must be kept. In a real device, charge feedback would also stop $E_b$ from following the gate voltage linearly before the 0.6 V point is reached.

The [MOSFET lab](../scripts/mosfet_lab.py) independently integrates over transverse momentum channels and compares with the Fermi-integral current. It finds a physical load-line intersection, extracts $g_m,g_{ds}$, and verifies voltage gain against neighboring roots. [The receipt](../mosfet-checks.json) records numerical parameters and results. Electrostatic charge feedback, source/drain series resistance and realistic silicon valley masses are deliberately omitted and named so the example remains reproducible.

Provenance: full official captions L35–37; original quantitative closure, figure and checks. Historical device dimensions or fabrication images are not presented as current specifications. No audiovisual or independent expert review claimed. [Course contents](../index.html)

[Next module](module-38-40.html) · [Markdown source](module-35-37.md) · [Source coverage](../source-map.html)
