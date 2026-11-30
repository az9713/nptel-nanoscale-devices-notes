LECTURES 38–40 · ELECTRICAL CHARACTERISTICS AND THEIR MECHANISMS

# Output, injection, and subthreshold control

Current saturation has several physical causes. The shape of an output curve alone does not identify which one is operating.

Source spine: [L38: Electrical Characteristics](https://www.youtube.com/watch?v=fNgpTThDAsc), [L39: IV Characteristics I](https://www.youtube.com/watch?v=hXFc6gsfHHg), and [L40: IV Characteristics II](https://www.youtube.com/watch?v=hJPteJ7fzP0). Their complete official captions were read sequentially. Explicit charge signs, nondegenerate injection assumptions, dimensional checks, and derivative definitions make the qualitative source picture quantitatively testable.

## An output plateau without saturated drift velocity

At 300 K, a drain bias of 0.10 V gives $e^{-qV_{DS}/(k_BT)}\approx0.0209$. In a nondegenerate ballistic barrier model, the reverse injected population is therefore only about 2.1% of the forward population. Increasing drain voltage further can have little effect on their difference, even though electrons encounter no channel collisions that would enforce a bulk drift-velocity limit. If drain electrostatics lowers the barrier at the same time, however, that current plateau acquires a slope.

The central diagnostic is to distinguish three things: the populations at the barrier, their directed velocities, and the gate/drain control of the barrier itself. This module keeps these variables separate instead of treating “saturation” as a single mechanism.

## 1. Define each measured derivative [L39 10:31](https://www.youtube.com/watch?v=hXFc6gsfHHg&t=631s)

An output characteristic plots $I_D$ versus $V_{DS}$ at fixed $V_{GS}$ and body bias. A transfer characteristic plots $I_D$ versus $V_{GS}$ at fixed $V_{DS}$ and body bias. At a specified operating point, $g_{ds}=\partial I_D/\partial V_{DS}$ is output conductance and $g_m=\partial I_D/\partial V_{GS}$ is transconductance. Both have units siemens, but they differentiate different independent controls.

When current is on the vertical axis and voltage on the horizontal axis, a resistor's slope is conductance $1/R$, not resistance. This resolves the axis-dependent wording in the L39 captions near 14:54. A flat ideal output curve has $g_{ds}=0$ and infinite small-signal output resistance, while a practical current source has finite $r_o=1/g_{ds}$. Neither quantity is generally equal to the static ratio $V_{DS}/I_D$.

Linear and saturation regions usually describe behavior along the drain-voltage axis. Subthreshold describes gate-controlled weak inversion. A subthreshold transistor can itself have a linear small-drain-bias region and a drain-current plateau at larger drain bias; the three labels are not three mutually exclusive coordinates of device state.

A threshold voltage is an operational boundary for a smooth transition. Strong-inversion electrostatic criteria, constant-current extraction and extrapolation methods can assign different numerical thresholds. The finite-temperature carrier tail makes current nonzero below an engineering threshold. The source's phrase “channel starts to form” is a useful qualitative convention, not a literal discontinuity in electron number.

## 2. Write charge times net velocity with a clear sign [L38 18:21](https://www.youtube.com/watch?v=fNgpTThDAsc&t=1101s)

At a cross section near the source injection barrier, let $n_+$ and $n_-$ be electron sheet densities directed toward and away from the drain. Let their positive mean speed magnitudes be $v_+$ and $v_-$. The physical inversion charge is $Q_n=-q(n_++n_-)$ in C/m². The usual positive nMOS drain current equals the magnitude of source-to-drain electron flux:

$$I_D=qW(n_+v_+-n_-v_-)=W|Q_n|\,v_{\rm net},\qquad v_{\rm net}=\frac{n_+v_+-n_-v_-}{n_++n_-}.$$

The net velocity can vanish while individual carrier speeds remain large. At equilibrium, equal counterpropagating populations give zero current with finite mobile charge. Replacing $v_{\rm net}$ by a positive thermal speed at zero drain bias would predict a spurious equilibrium current. Writing $WQ_nv$ with negative electron charge requires a signed velocity or a minus sign; mixing a negative $Q_n$ with an unsigned injection speed is inconsistent.

At a smooth maximum of the conduction edge, the longitudinal electric field inferred from its electrostatic slope is zero. Electrons crossing that maximum can still have nonzero kinetic velocity supplied by the reservoirs. The local low-field drift expression $v=\mu\mathcal E$ describes the net response of a locally scattered distribution; it does not set every particle's speed to zero at the barrier peak. Calling the injection velocity “diffusion” does not establish a local Fick-law regime in a collisionless channel.

In a nondegenerate parabolic gas at temperature $T$, the conditional positive longitudinal population average is $v_{\rm inj}=\sqrt{2k_BT/(\pi m_x)}$. This differs from the rms longitudinal speed $\sqrt{k_BT/m_x}$ and from the full-dimensional rms speed. In degenerate injection the directed average depends on Fermi statistics; for a wide 2D band it contains $F_{1/2}(\eta)/F_0(\eta)$ rather than a density-independent thermal value.

## 3. Derive the lecture's charge–injection current formula [L40 16:27](https://www.youtube.com/watch?v=hJPteJ7fzP0&t=987s)

Assume equivalent source/drain injection coefficients, a common barrier, elastic ballistic crossing, equal temperatures, and nondegenerate statistics. If the positive incident current is $I_+$, then the reverse incident magnitude is $I_-=I_+e^{-u}$, with $u=qV_{DS}/(k_BT)$. The exponent follows from the same barrier energy referenced to two chemical potentials separated by $qV_{DS}$, not a claim that source and drain have unequal transmission at the same total energy.

Because both directed populations share the same positive mean thermal speed, $I_+=qWn_+v_{\rm inj}$ and $I_-=qWn_-v_{\rm inj}$. Sum their densities to obtain $|Q_n|=(I_++I_-)/(Wv_{\rm inj})$, then eliminate $I_+$:

$$I_D=I_+-I_-=W|Q_n|v_{\rm inj}\frac{1-e^{-u}}{1+e^{-u}}=W|Q_n|v_{\rm inj}\tanh\!\left(\frac{qV_{DS}}{2k_BT}\right).$$

This is the source's L40 relation with explicit charge sign and thermal convention. In the small-bias limit, $\tanh(u/2)\approx u/2$, so $G\approx W|Q_n(0)|v_{\rm inj}q/(2k_BT)$. The derivative of charge with respect to drain voltage does not contribute at zero bias because it multiplies a factor that vanishes there. At large positive bias, the hyperbolic tangent approaches one and $I_D\to W|Q_n|v_{\rm inj}$ if the charge and speed remain fixed.

Be precise about what is held fixed. At a rigid barrier, $n_+$ stays fixed as drain back-injection falls; total density $n_++n_-$ changes. Then $I_D=I_+(1-e^{-u})$. At fixed total mobile charge, electrostatic feedback changes the source population, and the normalized current instead follows $\tanh(u/2)$. Both equations are consistent, but their boundary conditions differ. The factor of two in their initial normalized slopes is not a disagreement about thermal velocity.

At finite degeneracy, $n_-/n_+$ is a ratio of appropriate population Fermi integrals, and the speed averages of the two streams can differ. The exponential ratio and simple hyperbolic tangent therefore need replacement. Scattering can also return carriers to the source, modifying both the directed population and velocity factors. Use the conserving energy-resolved current when these assumptions fail.

## 4. Distinguish pinch-off, velocity saturation and supply limitation [L39 22:35](https://www.youtube.com/watch?v=hXFc6gsfHHg&t=1355s)

In a long-channel charge-sheet model, the local inversion charge magnitude is approximately $C_{\rm ox}[V_{GS}-V_{TH}-V(x)]$ in strong inversion. A rising channel potential reduces the local gate overdrive near the drain. At $V_{DS}\approx V_{GS}-V_{TH}$, this idealized charge extrapolates to zero at the drain end: the onset of pinch-off. Electrons injected through the remaining channel are swept across the high-field depleted end region, so pinch-off does not open the circuit or make current vanish.

For orientation, combine that charge law with constant low-field mobility and the gradual-channel approximation:

$$I_D=W\mu_nC_{\rm ox}[V_{GS}-V_{TH}-V(x)]\frac{dV}{dx},\qquad I_D=\mu_nC_{\rm ox}\frac WL\left[(V_{GS}-V_{TH})V_{DS}-\frac{V_{DS}^2}{2}\right].$$

The integral runs from $V=0$ to $V_{DS}$ and from $x=0$ to $L$ with constant current. It is valid before the drain-end charge vanishes and under its stated long-channel assumptions. At the ideal pinch-off boundary it gives $I_{D,\rm sat}=\mu_nC_{\rm ox}(W/2L)(V_{GS}-V_{TH})^2$. This derivation is an explanatory comparison, not a claim that the source already carried out every quantitative step in L38–40. [MIT's gradual-channel lecture](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/mit6_012f09_lec11_gradual/) develops this approximation and its geometry.

Velocity saturation describes a different physical limitation: in a sufficiently long high-field scattering region, energy loss and momentum relaxation alter the drift-velocity distribution, making velocity grow sublinearly with field and often approach an approximate limiting value. The source estimates $1$ V across $1$ μm as $10$ kV/cm. That unit conversion is correct. The field at which a particular material saturates depends on temperature, band structure, carrier type and the operational definition; the numerical estimate is not a universal threshold for all semiconductors.

Ballistic injection limitation requires neither bulk velocity saturation nor a local low-field mobility. Suppressing reverse injection leaves the source-supplied stream as the limiting flux. A short channel can also exhibit tunneling, reflections, phonon scattering or nonlocal energy distributions. A nominal 20 nm length alone does not prove unit transmission; compare it with the relevant scattering and coherence scales and inspect electrostatics.

In practical output curves several effects coexist. Drain-induced barrier lowering, channel-length modulation and bias-dependent charge can produce finite $g_{ds}$ after a nominal plateau. Extracting one fitted saturation current does not identify all those mechanisms.

## 5. Quantify drain-induced barrier lowering [L39 07:31](https://www.youtube.com/watch?v=hXFc6gsfHHg&t=451s)

Use a subthreshold local barrier model $E_b-\mu_S=\Delta_0-q\alpha_GV_{GS}-q\alpha_DV_{DS}$, with positive lever arms and no additional bias dependence in the prefactor. At drain bias large compared with $k_BT/q$, reverse injection is negligible and

$$I_D\approx I_0\exp\!\left[\frac{q\alpha_GV_{GS}+q\alpha_DV_{DS}-\Delta_0}{k_BT}\right].$$

Raising drain voltage now lowers the source barrier and increases the source flux, spoiling ideal output saturation. A constant-current threshold extracted within this regime shifts according to $dV_{TH}/dV_{DS}=-\alpha_D/\alpha_G$. The positive DIBL magnitude is often reported as $-\Delta V_{TH}/\Delta V_{DS}$. It is a finite-bias extraction in a specified current range; it need not be one universal number for the device.

For $\alpha_G=0.75$ and $\alpha_D=0.06$, DIBL is 0.08 V/V, or 80 mV/V. Increasing drain bias by 0.45 V lowers a constant-current gate threshold by 36 mV in the large-drain-bias approximation. At fixed gate voltage the barrier-induced current multiplier is $\exp[0.06(0.45)/0.02585]\approx2.84$. If the starting drain bias is not yet large compared with thermal voltage, include the separate reverse-injection factor as well.

## 6. Subthreshold swing is the reciprocal semilog slope [L40 29:15](https://www.youtube.com/watch?v=hJPteJ7fzP0&t=1755s)

Taking base-10 logarithms of the subthreshold current at fixed drain bias gives $d\log_{10}I_D/dV_{GS}=q\alpha_G/(k_BT\ln10)$. Define the conventional subthreshold swing as

$$S=\frac{dV_{GS}}{d\log_{10}I_D}=\frac{k_BT\ln10}{q\alpha_G}.$$

Its units are volts per decade, commonly mV/dec. If the vertical axis is $\log_{10}I_D$ and the horizontal axis is gate voltage, the plotted slope is $1/S$, not $S$. Smaller swing means a larger current change for a fixed gate increment. The L40 captioned closing discussion calls the plotted slope “swing”; these notes give the axis-defined reciprocal to remove that ambiguity.

At 300 K the ideal thermionic value for $\alpha_G=1$ is 59.53 mV/dec. For 0.75 it is 79.37 mV/dec. The familiar approximately 60 mV/dec statement assumes a thermal Boltzmann injection tail, ordinary electrostatic gate coupling no greater than unity, and the stated temperature. It is not a theorem that every switching mechanism or nonequilibrium energy distribution must obey the same slope.

In a simple depleted MOS capacitor, a small-signal surface-potential coupling can be approximated by $\alpha_G=C_{\rm ox}/(C_{\rm ox}+C_{\rm dep}+C_{\rm it})$, where depletion and interface-trap capacitances oppose gate control under the assumed quasistatic conditions. In strong inversion, mobile-charge response and quantum capacitance further affect the charge law. A measured gate capacitance includes more than just mobile inversion charge; one should not identify it indiscriminately with $d|Q_n|/dV_{GS}$.

The source's estimate $Q_n\approx-C_G(V_{GS}-V_{TH})$ is useful as a strong-inversion charge approximation with a specified effective capacitance. It is invalid as a global subthreshold law, where it would give the wrong sign or zero charge below threshold. Likewise, an exponential barrier-tail argument does not imply that above-threshold transfer current remains exponentially increasing forever. Electrostatic screening, degeneracy and charge control change the functional form.

![Normalized ballistic injection curves differ for fixed total charge and fixed source population; semilog transfer curves shift under drain coupling](../assets/mosfet-regimes.svg)

Left: two consistent nondegenerate injection models with different charge constraints. Right: a local subthreshold model with gate lever arm 0.75 and drain lever arm 0.06; higher drain bias shifts the curve. These are controlled model comparisons, not fitted silicon measurements. The receipt independently checks charge–flux equivalence and extracts the displayed semilog swing.

## 7. Switching metrics and solved exercises

For an nMOS switching convention with grounded source/body, define $I_{\rm off}=I_D(V_{GS}=0,V_{DS}=V_{DD})$ and $I_{\rm on}=I_D(V_{GS}=V_{DD},V_{DS}=V_{DD})$. State width normalization, temperature and supply when comparing devices. A lower off current can reflect a higher threshold at the cost of drive current. Gate leakage, junction leakage and direct source–drain tunneling add mechanisms outside our purely thermionic barrier model.

**Thermal injection velocity and a current estimate**

At 300 K with $m_x=0.2m_e$, $v_{\rm inj}=\sqrt{2k_BT/(\pi m_x)}\approx1.203\times10^5$ m/s. Let $W=1$ μm and total barrier density be $2\times10^{15}$ m⁻². At large drain bias, fixed-charge injection gives $I_D=qWn_sv_{\rm inj}\approx38.55$ μA. At $V_{DS}=25$ mV, multiply by $\tanh[25/(2\times25.85)]\approx0.449$, giving about 17.3 μA. Using the same total density as a one-way source population would double-count available charge at small bias.

**How much gate swing produces six decades?**

For constant $S=79.37$ mV/dec, a factor of $10^6$ in subthreshold current requires $6S=0.4762$ V. This extrapolation assumes the device remains in the same thermionic subthreshold regime across that range. Applying it through strong inversion or across changing trap response is unjustified.

**Drift field versus channel length**

A nominal 0.5 V across 20 nm corresponds to an average $2.5\times10^7$ V/m, or 250 kV/cm. This is an average potential-drop estimate, not the actual local field at the source barrier maximum, where the longitudinal slope can vanish. It also does not prove a local bulk velocity-saturation law is applicable: the distribution may not relax locally over that short distance.

**Three different ways to increase current**

Increasing width adds parallel modes; lowering a subthreshold barrier increases supplied occupancy exponentially; increasing mean free path improves transmission toward its ballistic ceiling. These interventions act on different factors of the transport integral. A measured increase in $I_D$ alone cannot tell which changed. Measuring charge, output conductance, temperature dependence and length scaling supplies independent constraints.

**At what channel length does the gradual-channel current exceed the ballistic injection ceiling?**

Section 4 gives the long-channel saturation current $I_{D,\rm sat}=\mu_nC_{\rm ox}(W/2L)V_{\rm ov}^2$, with overdrive $V_{\rm ov}=V_{GS}-V_{TH}$. Section 3 gives a ballistic ceiling $I_{\rm bal}=W|Q_n|v_{\rm inj}$ at large drain bias. Evaluate both with the same source-end charge $|Q_n|=C_{\rm ox}V_{\rm ov}$. The ratio is

$$\frac{I_{D,\rm sat}}{I_{\rm bal}}=\frac{\mu_nV_{\rm ov}}{2Lv_{\rm inj}},$$

independent of $C_{\rm ox}$ and $W$. The two currents are equal at $L_\times=\mu_nV_{\rm ov}/(2v_{\rm inj})$.

Take $\mu_n=300$ cm²/(V·s), $V_{\rm ov}=0.3$ V and the nondegenerate $v_{\rm inj}=1.203\times10^5$ m/s for $m_x=0.2m_e$ at 300 K. Then $L_\times=37.4$ nm. At $L=1$ μm the gradual-channel current is 0.0374 of the ceiling, so drift limits the current and the long-channel model is appropriate. At $L=20$ nm the formula would give 1.87 times the ballistic ceiling. That is impossible, because no collision process can deliver more carriers than the source injects. The short device is supply-limited, and the gradual-channel formula overestimates its current.

Two cautions bound the estimate. The value of $v_{\rm inj}$ assumes nondegenerate injection, but a 0.3 V overdrive often makes the inversion layer degenerate, which raises $v_{\rm inj}$ and moves $L_\times$ to shorter lengths. And near $L_\times$ neither limit applies alone; the transmission $\lambda/(\lambda+L)$ of the earlier diffusion module combines them. The crossover length is a diagnostic for choosing a model, not a sharp boundary.

**Compute the swing from a capacitor divider and its off-current cost**

Section 6 gives $\alpha_G=C_{\rm ox}/(C_{\rm ox}+C_{\rm dep}+C_{\rm it})$. Take $C_{\rm dep}=0.25C_{\rm ox}$ and $C_{\rm it}=0.1C_{\rm ox}$. Then $\alpha_G=1/1.35=0.741$ and $S=(k_BT/q)\ln10/\alpha_G=80.4$ mV/dec at 300 K, against the ideal 59.5 mV/dec. At 360 K the same divider gives 96.4 mV/dec, because $S$ is proportional to absolute temperature.

Translate the swing into leakage. Suppose both devices reach the same threshold current at a threshold 0.3 V above the off state $V_{GS}=0$. The ideal device falls by $0.3/0.0595=5.04$ decades from threshold to off, and the degraded device by $0.3/0.0804=3.73$ decades. At equal threshold current and threshold voltage, the degraded device therefore leaks $10^{5.04-3.73}=20.26$ times more. Recovering the ideal off current would need a 105 mV higher threshold, 1.31 decades times 80.4 mV/dec, and that costs on-current at a fixed supply.

The model has limits. $C_{\rm it}$ enters the divider only if the traps follow the gate at the measurement frequency. The relation assumes subthreshold depletion with negligible mobile charge, and it gives no information above threshold. A swing below 59.5 mV/dec at 300 K would require $\alpha_G>1$ or a non-thermionic injection mechanism; the capacitor divider with positive capacitances can produce neither.

The shared [MOSFET lab](../scripts/mosfet_lab.py) verifies the charge-elimination identity directly from two stream densities at five drain biases, fits the semilog slope, and checks DIBL algebra. Its [receipt](../mosfet-checks.json) also retains the independent transverse-mode integration and load-line gain test from the preceding module. A full quantitative transistor prediction still needs self-consistent electrostatics and realistic subband/scattering inputs; the controlled formulas here identify where those inputs enter.

Provenance: complete official captions L38–40 with exact source timestamps; original derivations, calculations, figure and solved exercises. Quoted lecture dimensions are treated as examples, not universal ballistic criteria or current product specifications. The following modules continue with the classical field solution and ballistic injection statistics. No audiovisual or independent expert review claimed. [Course contents](../index.html)

[Markdown source](module-38-40.md) · [Source coverage](../source-map.html)

[Next module](module-41-43.html)
