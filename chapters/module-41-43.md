LECTURES 41–43 · THE CONVENTIONAL MODEL AS A CONTROLLED LIMIT

# Classical current and the channel field profile

Solve the channel potential instead of assuming its electric field is uniform at every bias.

Source spine: [L41: IV Characteristics III](https://www.youtube.com/watch?v=jlMuWSHjMj8) and [L42: Traditional Approach](https://www.youtube.com/watch?v=iAYPAEmPaZ8), and [L43: Transport I](https://www.youtube.com/watch?v=rwVBQ2UdJec). Complete official captions were read sequentially. The channel-potential and field homework at the end of L42 is solved explicitly below, with a numerical ODE check and a clear boundary where the approximation fails.

## Where does the voltage fall in a one-micrometer channel?

Take an nMOS with width and active channel length each 1 μm, constant mobility 0.03 m²/(V·s), a 2 nm dielectric with relative permittivity 3.9, and gate overdrive $V_{\rm ov}=V_{GS}-V_{TH}=0.5$ V. At a 0.1 V drain bias, the potential is almost linear. Near 0.5 V drain bias, the source-side field remains moderate while the ideal charge-sheet solution develops a steep drain-end field. We will calculate both profiles and identify why a mathematical divergence is not an infinite physical field.

## 1. Finish the subthreshold interpretation [L41 10:32](https://www.youtube.com/watch?v=jlMuWSHjMj8&t=632s)

L41 explicitly defines swing as the inverse of the semilog slope, resolving the shorthand at the end of L40. At fixed drain bias, $S=[d\log_{10}I_D/dV_{GS}]^{-1}$ measures gate volts per decade. For $I_D\propto\exp[q\alpha_GV_{GS}/(k_BT)]$, it is $S=\ln(10)k_BT/(q\alpha_G)$. At 300 K and unit ordinary gate coupling the thermal value is 59.53 mV/dec, conventionally rounded to 60. The temperature and thermionic-tail assumptions belong to the bound; it is not a universal temperature-independent switching limit.

The same derivative gives $g_m/I_D=d\ln I_D/dV_{GS}=\ln10/S$. Weak-inversion operation can therefore provide large transconductance per unit bias current. That is relevant to the source's mention of near-threshold and neuromorphic circuits, but low current also limits charging speed: moving a charge $C_L\Delta V$ with current $I$ requires characteristic time $C_L\Delta V/I$. A favorable $g_m/I_D$ ratio by itself establishes neither speed nor noise performance.

On/off current definitions use stated gate/drain biases and temperature. Drain-induced barrier lowering shifts a high-drain-bias transfer curve toward lower gate voltage at the same current. This helps current onset but weakens gate exclusivity and increases leakage sensitivity to drain bias. Use a constant-current comparison in a consistent regime; the curve shift is not an arbitrary horizontal displacement unrelated to barrier physics.

## 2. State the charge-sheet and drift assumptions [L42 05:44](https://www.youtube.com/watch?v=iAYPAEmPaZ8&t=344s)

Let $x$ run from source to drain, source potential be zero, and channel potential be $V(x)$ with $V(0)=0$. The conventional strong-inversion sheet approximation is

$$Q_n(x)=-C_{\rm ox}[V_{\rm ov}-V(x)],\qquad C_{\rm ox}=\frac{\epsilon_{\rm ox}}{t_{\rm ox}}.$$

$Q_n$ is physical negative electron charge per area; $C_{\rm ox}$ is capacitance per area in F/m². A threshold offset accounts approximately for work-function, depletion and related electrostatics. This law neglects the gradual weak-inversion tail, detailed depletion-charge variation along the channel, quantum capacitance and inversion-layer centroid effects. A more general effective mobile-charge capacitance need not equal oxide capacitance or the entire measured gate capacitance.

With electrostatic field $\mathcal E_x=-dV/dx$, electron drift velocity is $v_e=-\mu_n\mathcal E_x=\mu_n dV/dx$ toward the positive drain potential. Conventional positive drain current flows oppositely in real space, but its magnitude is $I_D=W|Q_n|v_e$. Combining them gives

$$I_D=W\mu_nC_{\rm ox}[V_{\rm ov}-V(x)]\frac{dV}{dx}.$$

Assume constant low-field mobility, locally relaxed transport, no generation/recombination current, and a slowly varying longitudinal potential relative to transverse electrostatics. These are the gradual-channel assumptions. A ballistic current can be evaluated at a smooth source barrier maximum where the longitudinal field vanishes; that is a different transport description from replacing its carrier velocity by this local drift law. Do not equate those two meanings of a “source-end” point.

## 3. Integrate the current and take the correct limits [L42 23:09](https://www.youtube.com/watch?v=iAYPAEmPaZ8&t=1389s)

Steady continuity makes $I_D$ independent of $x$. Integrate $I_Ddx=W\mu_nC_{\rm ox}(V_{\rm ov}-V)dV$ over the active channel length $L$, while $V$ runs from zero to $V_{DS}$. Before pinch-off,

$$I_D=\frac WL\mu_nC_{\rm ox}\left(V_{\rm ov}V_{DS}-\frac{V_{DS}^2}{2}\right),\qquad 0\le V_{DS}\le V_{\rm ov}.$$

For $V_{DS}\ll V_{\rm ov}$, the quadratic term is small and $I_D\approx(W/L)\mu_nC_{\rm ox}V_{\rm ov}V_{DS}$. This is the source's uniform-field linear limit. The fractional error from dropping the quadratic term, relative to the retained linear term, is $V_{DS}/(2V_{\rm ov})$. At $V_{DS}=0.1$ V and overdrive 0.5 V it is already 10%, a useful check on what “small drain bias” means.

At ideal pinch-off, the charge extrapolates to zero where $V=V_{\rm ov}$, giving $I_{D,\rm sat}=(W/2L)\mu_nC_{\rm ox}V_{\rm ov}^2$. Extending the pre-pinch-off quadratic to larger $V_{DS}$ would falsely predict decreasing current and eventually a negative current. Its boundary condition has ceased to apply. If an active inversion region of length $L'$ ends before the drain, integrate only to $L'$ with endpoint potential $V_{\rm ov}$, and account separately for the remaining depleted region. A bias-dependent $L'$ leads to channel-length modulation; choosing it requires additional electrostatics.

Our example has $C_{\rm ox}=0.01727$ F/m². The lab gives a 23.31 μA current at 0.1 V and a 64.75 μA ideal pinch-off current. These are predictions of the stated model, not a silicon sample fit. Width enters in parallel, length enters through local diffusive resistance, and the squared-overdrive saturation law follows from this particular charge/drift construction.

## 4. Solve the source's channel-potential homework [L42 28:32](https://www.youtube.com/watch?v=iAYPAEmPaZ8&t=1712s)

Define $A=V_{\rm ov}V_{DS}-V_{DS}^2/2$, in V². Integrating only to position $x$ and equating to the same constant current yields $V_{\rm ov}V(x)-V(x)^2/2=A x/L$. The quadratic has two algebraic roots. The root continuous with $V(0)=0$ is

$$V(x)=V_{\rm ov}-\sqrt{V_{\rm ov}^2-2A\frac xL},\qquad |\mathcal E_x(x)|=\frac{A}{L\sqrt{V_{\rm ov}^2-2Ax/L}}.$$

The other root gives $V(0)=2V_{\rm ov}$ and violates the source boundary condition. For the physical pre-pinch-off range, the square root at $x=L$ equals $V_{\rm ov}-V_{DS}$, so the chosen root also satisfies the drain boundary. In the small-bias limit, expand the root to obtain $V(x)\approx V_{DS}x/L$ and a nearly uniform field $V_{DS}/L$.

At the ideal pinch-off boundary $V_{DS}=V_{\rm ov}$, the expressions reduce to

$$V(x)=V_{\rm ov}\left(1-\sqrt{1-x/L}\right),\qquad |\mathcal E_x|=\frac{V_{\rm ov}}{2L\sqrt{1-x/L}},\qquad |Q_n|=C_{\rm ox}V_{\rm ov}\sqrt{1-x/L}.$$

The source-end field is $V_{\rm ov}/(2L)$, explaining the factor one half used in L42's earlier limiting argument. It is the entrance field of this reduced charge-sheet channel, not a claim that every microscopic source barrier maximum has nonzero slope. Near the drain, the ideal field diverges and the local charge tends to zero while their product remains finite. Constant low-field mobility, gradual-channel electrostatics and the smooth charge-sheet approximation all become questionable there. The divergence diagnoses model failure; it is not a physical infinite field.

The integrated inversion-charge magnitude at pinch-off is $(2/3)WC_{\rm ox}V_{\rm ov}L$. A linear triangular charge approximation would instead produce a one-half factor. Thus even a spatially averaged stored charge depends on the actual potential solution, and should not be inferred by drawing an arbitrary straight taper.

![Computed nonlinear channel potentials and increasingly concentrated drain-end fields as drain bias approaches the overdrive](../assets/gradual-channel.svg)

The same constant-current solution determines potential and field. Curves stop at $x/L=0.99$ to avoid presenting the ideal pinch-off singularity as a finite physical value. The independently integrated drift ODE agrees with the displayed potential over its tested interval.

## 5. Compare the velocity-saturation extreme [L42 14:39](https://www.youtube.com/watch?v=iAYPAEmPaZ8&t=879s)

If local scattering clamps the electron drift speed near a material-dependent $v_{\rm sat}$ while source-side charge is approximately $C_{\rm ox}V_{\rm ov}$, the limiting current estimate is $I_D\approx WC_{\rm ox}V_{\rm ov}v_{\rm sat}$. It is linear in overdrive and independent of explicit channel length, unlike the long-channel square law. The source uses a characteristic silicon speed of $10^7$ cm/s, or $10^5$ m/s, as an illustrative high-field value. The transport distribution must have enough scattering and distance to approach that bulk behavior.

A large average field $V_{DS}/L$ in a short channel does not by itself prove local velocity saturation. The preceding ballistic injection model can saturate its current by suppressing reverse injection while carrier speeds remain governed by injection and acceleration. Length independence or a nearly linear overdrive law alone therefore does not uniquely distinguish the microscopic mechanism.

## 6. Separate the classical solution from the full electrostatic problem [L43 09:51](https://www.youtube.com/watch?v=rwVBQ2UdJec&t=591s)

L43 completes the quadratic-root assignment and explicitly corrects the full-channel length to $L$ when the endpoint voltage is the applied drain voltage. The active pinched-off length $L'$ instead belongs to an integration terminating at the pinch-off potential. The preceding solution keeps those boundary conditions separate. Its small-bias binomial expansion and nonlinear pinch-off field reproduce the two limits discussed in this continuation.

The lecture then explains why a local drift/charge-sheet model is insufficient for a ballistic transistor and why the longitudinal and transverse electrostatics become coupled. A long-channel device often has a much stronger transverse gate-controlled variation than longitudinal variation, permitting a sequence of approximately one-dimensional transverse problems. A short source–drain distance can make the longitudinal variation comparable, requiring at least a two-dimensional potential solution. The actual approximation should be assessed by the relevant derivatives and boundary geometry, rather than channel length alone.

With electrostatic potential $\psi$, charge density $\rho$ and local permittivity $\epsilon$, Gauss's law gives $\nabla\cdot(\epsilon\nabla\psi)=-\rho$. For constant scalar permittivity this becomes $\partial_x^2\psi+\partial_y^2\psi=-\rho/\epsilon$ in a width-uniform 2D cross section. Gate, source, drain and body potentials, together with interface displacement conditions, provide boundary data. Charge depends on the resulting bands and populations, so it must be solved self-consistently with transport. This distinction leads to the Landauer source/drain occupation model introduced at the end of L43, rather than extending the classical mobility law into a collisionless channel.

## 7. Solved checks

**Evaluate the pinch-off profile halfway along the channel**

For $V_{\rm ov}=0.5$ V and $L=1$ μm, $V(L/2)=0.5(1-1/\sqrt2)=0.14645$ V, while $|\mathcal E_x(L/2)|=0.5/(2\times10^{-6}\sqrt{1/2})=3.536\times10^5$ V/m. The arithmetic average field over the full channel is 0.5 V/μm, larger than the source-end field 0.25 V/μm because the drop concentrates toward the drain.

**Check the oxide units before using a charge law**

$\epsilon_{\rm ox}$ has units F/m; dividing by a thickness in meters gives F/m². Multiplying by overdrive in volts gives C/m². Multiplying this by width in meters and speed in m/s gives C/s. Substituting a total gate capacitance in farads into the sheet-charge formula would incorrectly add two powers of length.

**A smooth velocity law that interpolates local drift and saturation**

As a stated phenomenological extension let $v=\mu F/(1+\mu F/v_{\rm sat})$ with positive field magnitude $F=dV/dx$. Repeating the integration gives $I_D=W\mu C_{\rm ox}A/[L+\mu V_{DS}/v_{\rm sat}]$ before the model's saturation boundary. The additional denominator has units length. Its current maximum occurs when $V_{\rm ov}-V_{DS}-\mu V_{DS}^2/(2Lv_{\rm sat})=0$, below the charge-only pinch-off voltage. This model combines mechanisms locally; it still assumes a drift distribution and does not become a microscopic ballistic theory as $L$ tends to zero.

**Compare transconductance efficiency and charging time in weak and strong inversion**

Section 1 gives $g_m/I_D=\ln10/S$ in subthreshold. For a swing of 70 mV/dec this is 32.9 V⁻¹. In strong inversion, differentiate the square law $I_{D,\rm sat}=(W/2L)\mu_nC_{\rm ox}V_{\rm ov}^2$ with respect to $V_{GS}$: $g_m=(W/L)\mu_nC_{\rm ox}V_{\rm ov}$, so $g_m/I_D=2/V_{\rm ov}=4$ V⁻¹ at $V_{\rm ov}=0.5$ V. Weak inversion delivers 8.22 times more transconductance per unit current.

Now compare speed with the running 1 μm device. Bias it at 10 nA in weak inversion, which gives $g_m=0.329$ μS, or at its 64.75 μA pinch-off current, which gives $g_m=259$ μS. Let it charge a 1 fF load through 0.5 V. The characteristic time $C_L\Delta V/I$ is 50 ns at 10 nA and 7.72 ps at 64.75 μA, a ratio of 6475. The efficient bias point is therefore the slow one.

The design choice depends on the objective. A sensor front end or a low-rate neuromorphic circuit that must minimize power can accept the delay. A logic gate that must switch in picoseconds cannot. Two cautions apply. The square-law $g_m/I_D$ is valid only above threshold, and near threshold neither formula holds, so the true curve joins the two values smoothly. Also, $C_L\Delta V/I$ assumes a constant current during the transition, which a transistor driving its own changing $V_{DS}$ does not supply.

**Derive the carrier transit time at pinch-off and locate where constant mobility fails**

At pinch-off, Section 4 gives $|\mathcal E_x|=V_{\rm ov}/(2L\sqrt{1-x/L})$, so the local drift speed is $v_e=\mu_n|\mathcal E_x|$. The transit time is

$$t_{\rm tr}=\int_0^L\frac{dx}{v_e}=\frac{2L}{\mu_nV_{\rm ov}}\int_0^L\sqrt{1-x/L}\,dx=\frac{4}{3}\frac{L^2}{\mu_nV_{\rm ov}}.$$

A second route checks this. The stored charge at pinch-off is $(2/3)WC_{\rm ox}V_{\rm ov}L$ and the current is $(W/2L)\mu_nC_{\rm ox}V_{\rm ov}^2$. Their ratio is again $(4/3)L^2/(\mu_nV_{\rm ov})$. The agreement is required: in steady state with no recombination, stored charge divided by current equals the mean time a carrier spends in the channel. For the running device, $t_{\rm tr}=88.9$ ps, and a direct numerical integration of $1/v_e$ agrees to within $10^{-4}$.

Now test the constant-mobility assumption. The drift speed at the source is $\mu_nV_{\rm ov}/(2L)=7500$ m/s, well below the illustrative $v_{\rm sat}=10^5$ m/s of Section 5. The model speed reaches $v_{\rm sat}$ where $|\mathcal E_x|=v_{\rm sat}/\mu_n=3.333\times10^6$ V/m. That condition gives $\sqrt{1-x/L}=0.075$, so it holds only in the last 5.6 nm before the drain. In a 1 μm channel the constant-mobility solution is therefore self-consistent over 99.4% of the length, and the pinch-off divergence affects only a short drain-end region. The same calculation in a 50 nm channel would give a source speed of 150,000 m/s, above $v_{\rm sat}$ everywhere, so the constant-mobility premise would fail across the whole channel.

**Evaluate the smooth velocity law at two channel lengths**

Use the interpolation of the third solved check above, $I_D=W\mu C_{\rm ox}A/[L+\mu V_{DS}/v_{\rm sat}]$ with $A=V_{\rm ov}V_{DS}-V_{DS}^2/2$, and the running values $\mu=0.03$ m²/(V·s), $C_{\rm ox}=0.01727$ F/m², $V_{\rm ov}=0.5$ V, $W=1$ μm and $v_{\rm sat}=10^5$ m/s. Write $a=Lv_{\rm sat}/\mu$, a voltage. The saturation condition $V_{\rm ov}-V_{DS}-V_{DS}^2/(2a)=0$ has the positive root $V_{DS,\rm sat}=a(\sqrt{1+2V_{\rm ov}/a}-1)$.

For $L=1$ μm, $a=3.333$ V and $V_{DS,\rm sat}=0.4673$ V, slightly below the charge-only value 0.5 V. The current is 56.54 μA, which is 0.873 of the square-law 64.75 μA. For $L=100$ nm, $a=0.3333$ V and $V_{DS,\rm sat}=0.3333$ V. The current is 287.8 μA, exactly $4/9$ of the square-law 647.5 μA. A dense grid of $V_{DS}$ values confirms that both roots are the current maxima. The pure velocity-saturation estimate $WC_{\rm ox}V_{\rm ov}v_{\rm sat}=863.3$ μA is an upper limit that neither length reaches.

Shortening the channel by a factor of ten raises the square-law current tenfold but the interpolated current only 5.09 times. Velocity saturation therefore removes much of the benefit of shortening a drift-limited channel. This conclusion belongs to the drift picture. At 100 nm the channel can already approach the ballistic regime of the following module, where the source injection ceiling, not a local saturated velocity, can set the current.

[The gradual-channel lab](../scripts/gradual_channel_lab.py) solves the nonlinear current ODE at four drain biases and compares with the independent quadratic-root solution, verifies the two-thirds charge inventory, and records the example's numerical currents in [its receipt](../gradual-channel-checks.json). The primary [MIT gradual-channel teaching notes](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2009/resources/mit6_012f09_lec11_gradual/) provide a reference for the approximation and body/depletion refinements. Here all simplifications needed for the closed form are stated explicitly.

Provenance: complete official L41–43 captions, actual timestamp links, original solved field-profile homework and numerical checks. No audiovisual or independent subject-expert review claimed. [Course contents](../index.html)

[Next module](module-44-49.html)

[Markdown source](module-41-43.md) · [Source coverage](../source-map.html)
