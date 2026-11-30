LECTURES 50–53 · MOS ELECTROSTATICS AND THE TWO-DIMENSIONAL LIMIT

# Surface potential, charge, and gate control

Close the transport model with an electrostatic boundary-value problem.

All four complete official caption texts were read sequentially. Links below identify their actual discussion points. The nonlinear Poisson first integral, numerical boundary solution and capacitance checks make the source's charge diagrams quantitative.

## How much of one gate volt reaches the semiconductor?

Take a p-type body with $N_A=10^{23}$ m⁻³, chosen intrinsic density $n_i=10^{16}$ m⁻³, temperature 300 K, relative semiconductor permittivity 11.7 and a 2 nm dielectric of relative permittivity 3.9. These are explicit illustrative inputs, not a universal temperature-independent silicon data set. The answer changes with bias because depletion and inversion change the semiconductor's differential capacitance. We will solve the gate-voltage equation rather than use one constant voltage-divider ratio everywhere.

## 1. Write charge and carrier statistics with consistent signs [L50 05:43](https://www.youtube.com/watch?v=0wySxjLYtNA&t=343s)

Let $y=0$ be the oxide/semiconductor interface and $y>0$ point into the body. Set deep-bulk electrostatic potential to zero. Physical charge density is $\rho=q[p-n+N_D^+-N_A^-]$, where $q>0$; ionized donors are positive and ionized acceptors negative. In a uniformly p-doped body with complete acceptor ionization and negligible donors, bulk neutrality gives $p_B-n_B=N_A$, while nondegenerate equilibrium gives $p_Bn_B=n_i^2$. Thus $p_B\approx N_A$ and $n_B\approx n_i^2/N_A$ when the minority density is small.

With uniform temperature, fixed band parameters and one equilibrium electrochemical potential, $n(y)=n_Be^{u(y)}$ and $p(y)=p_Be^{-u(y)}$, where $u=q\psi/(k_BT)$. Positive $\psi$ lowers $E_c=E_{c,B}-q\psi$, increases electrons and removes holes. The Fermi level remains spatially constant in the equilibrated semiconductor while its bands bend. An insulated gate at another voltage has a different electrochemical potential; this does not imply a common Fermi level across a biased oxide.

$$\psi''=\frac q{\epsilon_s}\left[p_B(1-e^{-u})+n_B(e^u-1)\right],\quad \psi(0)=\psi_s,\quad \psi(\infty)=0,\quad \psi'(\infty)=0.$$

This is the classical Poisson–Boltzmann boundary problem. Its Boltzmann carrier laws need replacement under strong degeneracy or significant quantum confinement. Total sheet space charge $Q_s=\int_0^\infty\rho\,dy$ is finite because neutrality cancels the bulk contributions. In contrast, the integral of total minority density $\int_0^\infty n\,dy$ diverges for any nonzero $n_B$. A finite inversion sheet density must mean a near-interface population or an excess integral $\int(n-n_B)dy$, with its reference specified. The source's infinity-limit electron integral implicitly neglects the bulk background; these notes make that approximation explicit.

## 2. Obtain the exact classical charge–potential relation

Multiply Poisson's equation by $\psi'$ and integrate from bulk to local potential. Define $\mathcal F(u)=p_B(e^{-u}+u-1)+n_B(e^u-u-1)$, nonnegative because $e^z\ge1+z$. The first integral and integrated Gauss law give

$$E_s=\operatorname{sgn}(\psi_s)\sqrt{\frac{2k_BT}{\epsilon_s}\mathcal F(u_s)},\qquad Q_s=-\epsilon_sE_s=-\operatorname{sgn}(\psi_s)\sqrt{2\epsilon_sk_BT\mathcal F(u_s)}.$$

The sign is physical: positive surface potential depletes positive holes and gives negative semiconductor space charge. At small potential, $\mathcal F\approx(p_B+n_B)u^2/2$, yielding $Q_s\approx-\epsilon_s\psi_s/L_D$, where $L_D=\sqrt{\epsilon_sk_BT/[q^2(p_B+n_B)]}$ is the classical Debye length. This controlled expansion also resolves the apparent zero-over-zero derivative at flat band.

For appreciable positive potential before strong inversion, hole depletion dominates and $Q_s\approx-\sqrt{2q\epsilon_sN_A\psi_s}$. In deep classical inversion, the minority exponential dominates $\mathcal F$, giving $|Q_s|\propto e^{u_s/2}$. The local surface electron density grows as $e^{u_s}$, but its integrated sheet charge need not have that same exponent because the profile thickness changes. The captions' qualitative “exponential charge” language should not be read as an exact universal exponent for every integrated charge.

## 3. Recover the depletion solution [L50 27:19](https://www.youtube.com/watch?v=0wySxjLYtNA&t=1639s)

In the abrupt depletion approximation, $\rho=-qN_A$ for $0<y<W_D$ and zero beyond. Requiring zero field and potential at $W_D$ gives $E(y)=qN_A(W_D-y)/\epsilon_s$ and $\psi(y)=qN_A(W_D-y)^2/(2\epsilon_s)$. Consequently

$$W_D=\sqrt{\frac{2\epsilon_s\psi_s}{qN_A}},\qquad Q_D=-qN_AW_D,\qquad C_D=-\frac{dQ_D}{d\psi_s}=\frac{\epsilon_s}{W_D}.$$

The surface potential is the area under the triangular field profile, $E_sW_D/2$. The approximation removes mobile carriers from the depleted slab rather than pretending that the acceptors disappear. In accumulation, majority holes instead give positive mobile excess charge; in inversion, electrons supply a negative mobile sheet in addition to depleted acceptors. The quasi-2D channel used in transport is this mobile inversion component, not the entire depletion charge.

L51 estimates inversion thickness by treating the field in a narrow layer as constant: $\psi(y)\approx\psi_s-\bar E y$ makes excess electron density approximately exponential in distance, with scale $t_{\rm inv}\sim k_BT/(q\bar E)$. At 300 K and $\bar E=10^7$ V/m this scale is 2.585 nm. It is an effective classical decay length, not an exact quantum centroid or a sharp material boundary. When inversion charge controls the field, treating that field as fixed across the entire charge distribution requires care.

## 4. Derive threshold and flat-band offsets [L51 25:53](https://www.youtube.com/watch?v=CKvKO1_dB8Y&t=1553s)

Define $\phi_B=(k_BT/q)\ln(p_B/n_i)$ in volts. The conventional inversion criterion $n(0)=p_B$ gives $\psi_s=2\phi_B$. It compares local surface and bulk volume carrier densities; it does not establish equality of integrated inversion and depletion sheet charges. Threshold remains a chosen criterion within a smooth crossover.

With no free oxide charge and a specified fixed interface charge absorbed in flat-band voltage, Gauss's law gives $V_G-V_{FB}=\psi_s-Q_s/C_{\rm ox}$, with $C_{\rm ox}=\epsilon_{\rm ox}/t_{\rm ox}$ per area. If work functions $\Phi_m,\Phi_s$ are energies in joules, $V_{FB}=(\Phi_m-\Phi_s)/q-Q_f/C_{\rm ox}$ for an interface sheet $Q_f$. Positive fixed interface charge lowers this convention's flat-band voltage. Distributed oxide charge requires its position-weighted field contribution rather than the same interface formula blindly.

$$V_{TH}\approx V_{FB}+2\phi_B+\frac{\sqrt{4q\epsilon_sN_A\phi_B}}{C_{\rm ox}}.$$

This source formula uses depletion charge at the selected inversion criterion and neglects the mobile-sheet correction there. In our stated example with $V_{FB}=0$, the lab records the resulting threshold and solves the full classical charge equation at each gate voltage. The two calculations answer different approximation levels, so their numerical difference is not a violation of charge conservation.

## 5. Use differential capacitances and state the measurement timescale [L52 29:37](https://www.youtube.com/watch?v=Ol1s6LPCG_4&t=1777s)

Define positive semiconductor capacitance $C_s=-dQ_s/d\psi_s$. Differentiating the gate equation gives

$$\frac{d\psi_s}{dV_G}=\frac{C_{\rm ox}}{C_{\rm ox}+C_s},\qquad C_G=\frac{dQ_G}{dV_G}=\frac{C_{\rm ox}C_s}{C_{\rm ox}+C_s}.$$

In depletion, $C_s\approx C_D$ and the local body factor is $m=1+C_D/C_{\rm ox}$. Then $d\psi_s=dV_G/m$, not in general the global nonlinear identity $\psi_s=V_G/m$ with one bias-independent $m$. In strong quasistatic inversion, mobile charge can make $C_s$ large; surface potential changes slowly and additional gate voltage drops mainly across the oxide. This is why inversion charge can be approximately linear in gate overdrive even while its local carrier statistics are exponential in surface potential.

At high measurement frequency, an isolated MOS capacitor's minority population may not follow the AC perturbation; the measured inversion capacitance then stays near the oxide/depletion series value. Source/drain contacts can supply inversion carriers more readily in a MOSFET. Neither majority carriers nor contacted inversion charge respond at literally every frequency: access resistance, transit time, traps, dielectric response and measurement geometry set the range. “High” and “low” must be defined relative to those relaxation rates, not a universal MHz boundary.

The source explores lowering $m$ by increasing oxide capacitance or reducing depletion capacitance. Lower doping can reduce $C_D$ but also increases depletion width and changes short-channel control. Higher permittivity permits a physically thicker dielectric at the same capacitance. Tunneling depends continuously on barrier height, effective mass and thickness; the caption's isolated “two angstrom” boundary is not a universal leakage threshold. Interface quality, band offsets, trap density and thermal stability matter alongside permittivity, and many useful dielectrics are amorphous rather than lattice-matched crystals.

![Nonlinear surface potential becomes weakly gate dependent in inversion, while quasistatic gate capacitance returns toward the oxide value](../assets/mos-electrostatics.svg)

The full classical first-integral charge relation closes the gate-voltage equation. The right panel is quasistatic, not an isolated-capacitor high-frequency C–V prediction. The lab independently solves the Poisson boundary problem and differentiates charge to check the series-capacitance result.

## 6. Interpret the two-dimensional curvature term cautiously [L53 30:22](https://www.youtube.com/watch?v=z5mkI7S_qFY&t=1822s)

In a depleted width-uniform channel, $\psi_{xx}+\psi_{yy}=qN_A/\epsilon_s$. Rearranging defines $N_{A,\rm eff}(x,y)=N_A-(\epsilon_s/q)\psi_{xx}$ so that $\psi_{yy}=qN_{A,\rm eff}/\epsilon_s$. Where the conduction barrier is concave down, $E_{c,xx}<0$ and $\psi_{xx}>0$, this bookkeeping term is smaller than $N_A$. It illustrates how longitudinal fields share electrostatic control with the gate.

This is not a change in physical dopant concentration. It can vary with position and bias; its sign is not guaranteed everywhere. A stationary band-edge maximum has zero first derivative, but generally nonzero negative second derivative. Therefore the source's curvature cartoon does not justify setting curvature to zero merely because field vanishes. Nor may one universally replace the physical doping in bulk neutrality or $\phi_B$ by this geometric quantity.

As a restricted local approximation, holding $\phi_B$ and boundary conditions fixed while reducing a constant transverse Poisson source by factor $a$ makes depletion width scale as $a^{-1/2}$ and its corresponding reduced transverse charge scale as $a^{1/2}$. This is the source's assigned trend calculation, not a general self-consistent threshold model. Actual DIBL and threshold roll-off require source/drain boundaries and carrier response. A full 2D calculation can change the barrier without changing any dopants.

An instructive exact boundary perturbation in a strip of thickness $t$ is $\delta\psi=V_D\sin(\pi y/t)\sinh(\pi x/t)/\sinh(\pi L/t)$ with grounded top, bottom and source. It solves Laplace's equation and shows an interior drain effect decaying over $t/\pi$ far from the drain. The lab solves a 99×39 finite-difference interior grid and compares against this exact mode. This is a geometric illustration with ideal Dirichlet gates, not a literal oxide-containing MOSFET simulation. The next lecture develops screening and realistic gate geometries.

## 7. Solved checks and model boundaries

**What does a positive fixed interface charge do?**

At fixed work-function difference, adding $\Delta Q_f>0$ changes $V_{FB}$ and the approximate threshold by $-\Delta Q_f/C_{\rm ox}$. For $\Delta Q_f=10^{-4}$ C/m² and the example oxide capacitance about0.01727F/m², the shift is −5.79 mV. The sign follows directly from Gauss's law and the gate-voltage convention.

**Why is the surface criterion not equal sheet charge?**

$n(0)=p_B$ compares two densities in m⁻³. Depletion sheet charge is roughly $-qN_AW_D$, whereas inversion sheet charge integrates a narrow electron profile. Equal surface density and bulk density do not fix the widths of those different distributions. Their integrated charges can therefore be very different at the conventional threshold criterion.

**Recover the thermal swing body factor**

For a Boltzmann current proportional to $e^{q\psi_s/(k_BT)}$, $d\log_{10}I/dV_G=q/[m k_BT\ln10]$. Thus $S=m k_BT\ln10/q$. This is a local derivative at a stated bias and timescale; a changing depletion width changes $m$ across a finite gate interval.

**Evaluate the threshold, maximum depletion and body factor of the running example**

Use the opening inputs: $N_A=10^{23}$ m⁻³, $n_i=10^{16}$ m⁻³, 300 K, $\epsilon_s=11.7\epsilon_0$ and $C_{\rm ox}=3.9\epsilon_0/(2\,\mathrm{nm})=0.01727$ F/m², with $V_{FB}=0$. First, $\phi_B=(k_BT/q)\ln(N_A/n_i)=0.02585\ln(10^7)=0.4167$ V, so the inversion criterion is $\psi_s=2\phi_B=0.8334$ V.

The depletion width grows with $\sqrt{\psi_s}$ until inversion electrons begin to screen the gate, so its value at the criterion is the depletion width at threshold, which L51 denotes $W_T$ and which is usually called the maximum depletion width: $W_{\max}=\sqrt{2\epsilon_s(2\phi_B)/(qN_A)}=103.8$ nm. The depletion charge is $|Q_D|=qN_AW_{\max}=1.663\times10^{-3}$ C/m², and it adds $|Q_D|/C_{\rm ox}=0.0963$ V across the oxide. The threshold formula of Section 4 then gives $V_{TH}=0.8334+0.0963=0.9297$ V, which matches the value in the lab receipt. With a 2 nm oxide, almost 90% of the threshold voltage is band bending in the semiconductor.

The local body factor at the criterion uses $C_D=\epsilon_s/W_{\max}=9.98\times10^{-4}$ F/m², so $m=1+C_D/C_{\rm ox}=1.058$ and the local thermal swing is $mk_BT\ln10/q=63.0$ mV/dec. In this long-channel 1D model a thin oxide over a lightly doped body is already close to the ideal 59.5 mV/dec. Short-channel 2D effects, which this model omits, are what degrade the swing in small devices.

**Show that the exact classical charge at threshold equals the depletion formula, and estimate the inversion charge**

At $\psi_s=2\phi_B$, the definition of $\phi_B$ gives $e^{u_s}=(p_B/n_i)^2=p_B/n_B$, so $n_Be^{u_s}=p_B$ and $p_Be^{-u_s}=n_B$. Substitute these into $\mathcal F$ of Section 2:

$$\mathcal F(u_s)=p_B(e^{-u_s}+u_s-1)+n_B(e^{u_s}-u_s-1)=n_B+p_Bu_s-p_B+p_B-n_Bu_s-n_B=(p_B-n_B)u_s.$$

With $p_B-n_B=N_A$, the exact first-integral charge is $|Q_s|=\sqrt{2\epsilon_sk_BTN_Au_s}=\sqrt{2q\epsilon_sN_A\psi_s}$, identical to the abrupt depletion result. This is an exact cancellation, not an approximation. The depletion model omits two terms: the hole tail inside the depleted region, which reduces the charge, and the inversion electrons, which add to it. At this criterion the two omissions have equal size. A numerical check confirms the identity to $10^{-9}$.

A common split estimates the mobile part as $|Q_{\rm inv}|\approx|Q_s|-\sqrt{2q\epsilon_sN_A(\psi_s-k_BT/q)}$, in which the $-k_BT/q$ accounts for the hole tail. At $\psi_s=2\phi_B$ this gives $2.60\times10^{-5}$ C/m², or $1.62\times10^{10}$ electrons per cm². At $\psi_s=2\phi_B+3k_BT/q$ it gives $4.45\times10^{-4}$ C/m² ($2.78\times10^{11}$ cm⁻²) at $V_G=1.036$ V. At $2\phi_B+6k_BT/q$ it gives $4.36\times10^{-3}$ C/m² ($2.72\times10^{12}$ cm⁻²) at $V_G=1.345$ V. Over these steps the surface potential rises by only 0.155 V while the gate voltage rises by 0.415 V. The inversion charge grows by a factor of 17.1 over the first $3k_BT/q$ of surface potential and only 9.80 over the next equal step. The slowdown is the change of regime in Section 2. Just above the criterion the electron term of $\mathcal F$ is a small addition to $p_Bu_s$, so the excess charge grows nearly as $e^{u_s}$, a factor $e^3=20.1$ per step. Deeper in inversion the electron term dominates $\mathcal F$ and $|Q_s|$ grows as $e^{u_s/2}$, a factor $e^{1.5}=4.48$ per step. The two computed factors lie between these limits. The separate comparison of 0.155 V of surface potential with 0.415 V of gate voltage is the pinning described in Section 5: once mobile charge responds, most of an added gate voltage falls across the oxide. The inversion charge at the criterion is small but not zero. The split itself is an approximation to the classical model and omits quantum confinement of the inversion layer.

**Choose a body thickness that keeps the drain out of the middle of a 20 nm channel**

Section 6's exact strip mode decays away from the drain as $\sinh(\pi x/t)/\sinh(\pi L/t)\approx e^{-\pi(L-x)/t}$, with decay length $t/\pi$. For $t=10$ nm the length is 3.18 nm, and a point 20 nm from the drain keeps a fraction $e^{-2\pi}=1.87\times10^{-3}$ of the drain perturbation, measured at the strip center $y=t/2$.

Now set a design target for a channel with $L=20$ nm: the drain perturbation at mid-channel, $x=L/2$, must stay below 1% of $V_D$. The condition $e^{-\pi L/(2t)}<0.01$ gives $t<\pi L/(2\ln100)=6.82$ nm. At $t=6.82$ nm the exact sinh ratio is 0.0100, so the exponential estimate is accurate here. A 10 nm body would leave 4.31% of $V_D$ at mid-channel, and the barrier near the source would then respond to the drain. This is the geometric reason that thinner bodies and gates on more sides improve drain immunity.

The estimate uses ideal grounded gates directly on the semiconductor. A real gate sits behind an oxide, which lengthens the effective decay scale, and the source barrier is not at mid-channel. The calculation therefore ranks geometries and gives a scale. It does not give a final design rule. The next module develops screening with realistic gate geometries.

[The electrostatics lab](../scripts/mos_electrostatics_lab.py) checks the Poisson first-integral charge against an independent nonlinear boundary solver, gate capacitance against numerical charge differentiation, and the 2D strip solution against a sparse finite-difference solve. [Its receipt](../mos-electrostatics-checks.json) lists parameters and tolerances. The primary [MIT MOS device teaching material](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/mit6_012f09_lec11_gradual/) connects this transverse charge control to the earlier gradual-channel approximation.

Complete official L50–53 caption reading; original first-integral, boundary-value, capacitance and 2D checks. Caption inconsistencies are bounded to the retained text; no audiovisual or independent expert review claimed. [Course contents](../index.html)
