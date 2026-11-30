LECTURES 57–58A · THERMOELECTRIC TRANSPORT

# Charge, heat, and energy filtering

The first three moments of one transport distribution determine electrical conductance, thermopower and electronic heat conduction.

Source and boundary. Complete official English captions were read sequentially. This module covers all of L57 and the thermoelectric part of L58; L58's quantum-dot transition continues in the next module. We use elastic, phase-coherent or effectively elastic transmission independent of the small applied forcing. Reservoirs are individually equilibrated, temperatures differ weakly, and no magnetic field is imposed. The nonlinear finite-bias heat balance from the earlier contact module remains valid beyond this linear approximation.

## 1. Expand both reservoir variables [L57 01:57](https://www.youtube.com/watch?v=N1ZRGnwv8gw&t=117s)

Let $L$ be the left contact, $R$ the right, $q>0$ the electron-charge magnitude, and $\delta\mu=\mu_L-\mu_R$, $\delta T=T_L-T_R$. Expand about common $\mu,T$. Writing $W(E)=-\partial_Ef\geq0$, direct differentiation gives $\partial_\mu f=W$ and $\partial_T f=(E-\mu)W/T$. Hence

$$f_L-f_R=W(E)\left[\delta\mu+\frac{E-\mu}{T}\delta T\right]+O(\delta^2).$$

A hotter contact fills additional states above its chemical potential and empties states below it. These contributions have opposite particle-current signs. A temperature difference therefore produces charge current only if the transport weighting treats the two sides of $\mu$ differently. An intrinsic semiconductor need not give exact cancellation: unequal masses, velocities, transmissions and scattering can destroy electron–hole symmetry. Conversely, an asymmetric-looking DOS alone does not settle the current if the velocity/transmission weighting compensates it.

The source discusses a hotter right contact and uses a temperature-difference convention different from ours. Changing the definition of the difference changes coefficient signs; electron flow from hot to cold in an electron-dominated channel is invariant. Also, “vary temperature at fixed chemical potential” is a specified reservoir derivative. It does not imply that a closed material's chemical potential is temperature independent when its particle number is held fixed.

## 2. Count particles, energy, and heat [L57 12:40](https://www.youtube.com/watch?v=N1ZRGnwv8gw&t=760s)

Let $\mathcal K(E)=\sum_a\mathcal T_a(E)$ count transmitted orbital modes, with spin excluded and included explicitly in $2/h$. For a spin-polarized problem this degeneracy must be changed. Particle and total-energy currents, positive left to right, are $J_N=(2/h)\int\mathcal K(f_L-f_R)dE$ and $J_E=(2/h)\int E\mathcal K(f_L-f_R)dE$. A reservoir exchanges chemical work $\mu$ per electron, so transported heat relative to the reference reservoir is $J_Q=J_E-\mu J_N$ at first order. Replacing the charge factor by kinetic energy alone would miss that chemical work.

$$A_j=\frac2h\int_{-\infty}^{\infty}\mathcal K(E)(E-\mu)^jW(E)\,dE,\qquad
\begin{pmatrix}J_N\\J_Q\end{pmatrix}=
\begin{pmatrix}A_0&A_1/T\\A_1&A_2/T\end{pmatrix}
\begin{pmatrix}\delta\mu\\\delta T\end{pmatrix}.$$

Here $A_0$ has units $(\mathrm{J\,s})^{-1}$, $A_1$ has units $\mathrm{s}^{-1}$, and $A_2$ has units $\mathrm{J\,s}^{-1}$. Both rows then have the required units: particles per second and watts. The matrix looks asymmetric only because the chosen temperature and chemical-potential forces carry different factors of $T$; with entropy-production forces $\delta\mu/T$ and $\delta T/T^2$, the cross coefficients are both $TA_1$. Time-reversal symmetry supports this reciprocal structure; a magnetic field requires the appropriate field-reversed comparison.

Left and right contact heat currents use their own $\mu_L$ and $\mu_R$. Their difference is second order in the perturbations and accounts for electrical work. A linear treatment captures the reversible Peltier term but cannot by itself distribute all $I^2R$ Joule heating. That distinction prevents an apparently missing dissipation term from being “fixed” by changing a first-order sign.

## 3. Define voltage before naming Seebeck and Peltier coefficients [L57 34:43](https://www.youtube.com/watch?v=N1ZRGnwv8gw&t=2083s)

For this module only, use the physical charge current $I_c=-qJ_N$, positive left to right. The earlier positive nMOS drain-current magnitude was $I_D=qJ_N=-I_c$ for electron motion left to right. Define the measured electrochemical voltage difference $\delta V=V_L-V_R=-\delta\mu/q$. This is a voltage expressed through reservoir electrochemical potentials; identifying it with a bare electrostatic potential difference requires the reservoirs' chemical contributions to be specified.

$$I_c=G\delta V+B\delta T,\qquad G=q^2A_0,\qquad B=-\frac{qA_1}{T}.$$

$B$ has units amperes per kelvin. The source introduces an electrothermal or “Soret” coefficient of this type; it must not be confused with thermopower, whose units are volts per kelvin. Define the Seebeck coefficient by $S=-\delta V/\delta T$ at open circuit. Setting $I_c=0$ gives

$$S=\frac BG=-\frac{A_1}{qTA_0}.$$

If transport selects energies above $\mu$, $A_1>0$ and $S<0$ under this convention. For a hot left contact, electrons preferentially move to the cold right; the left becomes relatively positive and the right negative until the induced voltage cancels the diffusion current. This is consistent with $\delta V>0$ and $S<0$. A hole-dominated weighting reverses the sign. An energy-symmetric transport distribution gives $A_1=0$, not an obligatory zero conductance.

At $\delta T=0$, define the signed Peltier coefficient $\Pi=J_Q/I_c$. The moment equations give $\Pi=-A_1/(qA_0)$ and therefore the Kelvin relation $\Pi=TS$. At a junction between materials, the difference of their transported heat per charge determines reversible heating or cooling, with the sign fixed by the junction's orientation and current direction. Peltier heat is odd under current reversal; Joule heat is even. The source's elementary “remove energetic carriers” picture is helpful for intuition, but cooling power also competes with heat leakage and Joule heating.

[L58 04:13](https://www.youtube.com/watch?v=tZBwlUlqwmI&t=253s) develops this junction/cooling interpretation, and [L58 14:41](https://www.youtube.com/watch?v=tZBwlUlqwmI&t=881s) derives the Kelvin relation. The retained caption near that derivation contains an $I=V/G$ wording; conductance requires $I=GV$. Its dimensional inconsistency is repaired here without making a claim about the uninspected slide or audio.

## 4. Open-circuit heat conduction is an energy variance [L57 29:50](https://www.youtube.com/watch?v=N1ZRGnwv8gw&t=1790s)

The coefficient $A_2/T$ describes heat response at fixed $\delta\mu=0$. A thermal-conductance measurement with open electrical terminals instead allows an induced voltage. Eliminating $\delta\mu$ using $J_N=0$ gives

$$\kappa_e=\left.\frac{J_Q}{\delta T}\right|_{I_c=0}=\frac1T\left(A_2-\frac{A_1^2}{A_0}\right),\qquad
J_Q=\Pi I_c+\kappa_e\delta T.$$

For $A_0>0$, normalize the positive measure $\mathcal K W\,dE$ to a probability distribution. Then $A_1/A_0=\langle E-\mu\rangle$ and $A_2/A_0=\langle(E-\mu)^2\rangle$. Thus $\kappa_e=(A_0/T)\operatorname{Var}(E-\mu)\geq0$. Equivalently, Cauchy–Schwarz gives $A_0A_2-A_1^2\geq0$. The mean transported energy sets thermopower; its spread sets the electronic heat leakage that persists after charge flow is canceled. A negative result from a numerical implementation is a strong warning about sign, subtraction or quadrature errors.

For a constant transmission extending over the thermal window, symmetry gives $A_1=0$, while $\int WdE=1$ and $\int(E-\mu)^2WdE=(\pi^2/3)(k_BT)^2$. Consequently $S=0$ and $\kappa_e/(GT)=\pi^2k_B^2/(3q^2)$, the Wiedemann–Franz value in this ideal smooth-transmission case. A narrow resonance or nearby band edge need not obey that ratio.

The original [Mahan–Sofo paper](https://www.pnas.org/doi/10.1073/pnas.93.15.7436) frames thermoelectric coefficients using one transport distribution and motivates narrow transported-energy selection. Its publisher abstract was inspected; the variance proof above is provided directly, rather than attributed to an unread equation. Sharpening a DOS feature alone does not ensure sharpening of $\mathcal K$ or a bulk transport distribution, which also includes velocity and scattering.

![An asymmetric transmission and Fermi window, followed by decreasing conductance and power factor when a unit-height energy pass window narrows](../assets/thermoelectric-moments.svg)

A direct calculation with one spin-degenerate orbital channel. Left: occupation weighting and a deliberately asymmetric transmission. Right: a bounded, unit-height filter centered at $2k_BT$; narrowing reduces its conductance and power factor even as the variance of transmitted energy approaches zero.

## 5. Distinguish selectivity, efficiency, and usable power

With phonon/parasitic heat conductance $\kappa_{\rm ph}$ included, the linear-response figure of merit is $ZT=S^2GT/(\kappa_e+\kappa_{\rm ph})$. In the ideal electronic-only case this reduces to $\langle E-\mu\rangle^2/\operatorname{Var}(E-\mu)$. This ratio can become very large as the variance vanishes. It does not say that a finite device supplies finite power in that limit.

For a unit-height transmission window of width $w$ about a fixed energy, every unnormalized moment scales as $w$ when $w$ is small. Hence $G\propto w$, $S$ tends to a finite value, and the matched-load power $P_{\max}=GS^2(\delta T)^2/4$ tends to zero. A formal delta distribution with fixed integrated area silently raises its peak as it narrows; it is a different constrained optimization from $0\leq\mathcal T\leq1$ per channel. Any finite phonon heat leak also spoils the electronic-only divergent $ZT$ limit.

[Whitney's finite-power thermoelectric study](https://arxiv.org/abs/1306.0826) explicitly separates the zero-power reversible limit from an optimum energy window at finite power, within nonlinear scattering theory. The abstract was inspected, not its full optimization proof. This is a useful next project: optimize bounded transmission windows at fixed power, then add a measured or modeled phonon conductance. It avoids treating a diverging ratio as a practical cooling or generation specification.

[L58 20:11](https://www.youtube.com/watch?v=tZBwlUlqwmI&t=1211s) extends the discussion to bulk diffusive transport. For a locally equilibrated, isotropic conductor define $L_j=\int\Sigma(E)(E-\mu)^jW\,dE$, where $\Sigma$ is the spin-included transport distribution per volume, for example $D_{\rm vol}(E)\langle v_x^2\tau\rangle_E$ in a relaxation-time approximation. It replaces the device factor $2\mathcal K/h$ and has different geometric units. Replacing reservoir differences by negative spatial gradients gives $\mathbf j_c=-\sigma(\nabla V+S\nabla T)$ and $\mathbf j_Q=\Pi\mathbf j_c-\kappa_e^{\rm bulk}\nabla T$, with $\sigma=q^2L_0$, $S=-L_1/(qTL_0)$, $\Pi=TS$, and $\kappa_e^{\rm bulk}=(L_2-L_1^2/L_0)/T$. These are charge and heat densities, in A/m² and W/m²; conductivity and thermal conductivity have units S/m and W/(m·K). A tensor treatment is needed for anisotropy. This local-gradient law requires spatial relaxation and cannot be applied as a local Fermi-function description inside an ideal ballistic double-step channel.

## 6. Worked checks and a reproducible experiment

**Compute the coefficients for a specified energy filter**

At300K choose $x=(E-\mu)/(k_BT)$ and $\mathcal K=1/[1+e^{-2(x-1.5)}]$. Quadrature gives dimensionless moments $m_j=\int\mathcal K x^j f(1-f)dx$ of approximately0.214097,0.463124,1.368514. Since $A_j=(2/h)(k_BT)^jm_j$, the conductance is16.5885µS, $S=-186.405$µV/K, $\Pi=-55.9216$mV and $\kappa_e=63.2973$pW/K. At $\delta T=1$K, the open-circuit voltage is+186.405µV. The raw $A_2/T$ is236.217pW/K, substantially larger than the open-circuit value.

**Why is heat divided by charge not a resistance?**

$J_Q/I_c$ has units watts/amperes, hence volts, or joules per coulomb. It is the heat transported per signed unit charge, not volts per ampere. Multiplying thermopower by absolute temperature gives the same units and the Kelvin relation, provided the current and heat directions match.

**What does a symmetric transport window do?**

If $\mathcal K(\mu+\epsilon)=\mathcal K(\mu-\epsilon)$ and the integration domain is symmetric, the integrand for $A_1$ is odd because $W$ is even. Therefore $A_1=S=\Pi=0$. $A_0$ and $A_2$ can remain positive. A zero thermovoltage does not mean no electronic heat transport.

**Derive the coefficients of a single step-edge mode**

Let one spin-degenerate mode transmit perfectly above an edge, $\mathcal K=\Theta(E-E_c)$, and write $x_c=(E_c-\mu)/(k_BT)$. The dimensionless moments are $m_j=\int_{x_c}^\infty x^jf(1-f)\,dx$, with $f(1-f)=1/[4\cosh^2(x/2)]$. Integration by parts gives $m_0=f(x_c)$ and $m_1=x_cf(x_c)+\ln(1+e^{-x_c})$; the earlier strain module used the same $m_1$ for a temperature forcing. Then Section 3 and Section 4 give

$$S=-\frac{k_B}{q}\frac{m_1}{m_0},\qquad \frac{\kappa_e}{GT}=\left(\frac{k_B}{q}\right)^2\left[\frac{m_2}{m_0}-\left(\frac{m_1}{m_0}\right)^2\right],\qquad ZT_{\rm el}=\frac{m_1^2}{m_0m_2-m_1^2}.$$

At $x_c=0$ the moments are exact: $m_0=1/2$, $m_1=\ln2$ and $m_2=\pi^2/6$. This gives $G=38.74$ μS at 300 K, $S=-119.5$ μV/K, $\kappa_e=118.1$ pW/K and a Lorenz ratio $\kappa_e/[GT(k_B/q)^2]=1.368$. At $x_c=2$, $m_0=0.1192$, $m_1=0.3653$ and $m_2=1.2465$. Then $G=9.236$ μS, $S=-264.1$ μV/K, $\kappa_e=21.90$ pW/K and the Lorenz ratio is 1.064.

Compare the Lorenz ratios with the Wiedemann–Franz value $\pi^2/3=3.290$ of Section 4. They are 0.416 and 0.324 of it. The edge removes every energy below $E_c$, which at $x_c\ge0$ includes the whole half of the thermal window below $\mu$, so the transported energies have a smaller variance than for a flat transmission. The electronic figure of merit rises from 1.405 at $x_c=0$ to 8.83 at $x_c=2$, while $G$ falls by a factor of 4.2. The negative sign of $S$ follows this module's convention for electron transport above $\mu$. Using the Wiedemann–Franz law to estimate $\kappa_e$ for a mode near its edge would overestimate the heat leakage by a factor of 2.4 at $x_c=0$ and 3.1 at $x_c=2$.

**How much does a phonon heat leak cost the filter, and how much power can it deliver?**

Phonon heat conduction and the figure of merit are not discussed in the L57–58 captions; this exercise extends the figure-of-merit and phonon paragraphs that open Section 5, which are additions to the lectures. Use the filter of the first worked check: $m_0=0.214097$, $m_1=0.463124$, $m_2=1.368514$, $G=16.5885$ μS, $S=-186.405$ μV/K and $\kappa_e=63.2973$ pW/K at 300 K. Its electronic-only figure of merit is $ZT_{\rm el}=m_1^2/(m_0m_2-m_1^2)=2.732$. The same value follows from $S^2GT/\kappa_e$, which checks the moment arithmetic.

Now add a parallel phonon conductance. With $\kappa_{\rm ph}=50$ pW/K, $ZT=S^2GT/(\kappa_e+\kappa_{\rm ph})=1.526$. With $\kappa_{\rm ph}=200$ pW/K, $ZT=0.657$. A phonon leak of 50 pW/K, 0.79 of $\kappa_e$, lowers $ZT$ by 44%, and 200 pW/K lowers it by 76%, which is why Section 5 required $\kappa_{\rm ph}$ before any efficiency claim. Making the filter narrower lowers $\kappa_e$ further, but it does not lower $\kappa_{\rm ph}$. Once phonons dominate, more energy selectivity cannot raise $ZT$.

The available power is a separate limit. At matched load and $\delta T=1$ K, $P_{\max}=GS^2(\delta T)^2/4=0.144$ pW for this single channel. Useful power needs many channels in parallel or a larger temperature difference. The second option is limited by the linear-response assumption of Section 1, which requires $\delta T\ll T$.

**Compare reversible Peltier heat with Joule heat in the same filter**

Keep the filter with $\Pi=TS=-55.92$ mV at 300 K. In linear response, an electrochemical bias $\delta V$ drives $I_c=G\delta V$. Electrons carry heat in their own direction, so the reservoir that the electrons leave loses heat at the rate $|\Pi I_c|$. Joule heat $I_c^2/G=G\delta V^2$ is generated at the same time. At $\delta V=1$ mV, $I_c=16.59$ nA, the Peltier rate is $|\Pi|G\delta V=0.928$ nW and the Joule rate is $G\delta V^2=16.59$ pW. Their ratio is $|\Pi|/\delta V=55.9$, so at small bias the reversible term dominates.

The reversible term is linear in current and the Joule term is quadratic. Suppose, as a stated model choice, that half of the Joule heat returns to the cooled reservoir. Net extraction $|\Pi|I_c-I_c^2/(2G)$ is maximum at $I_c=|\Pi|G$, which is $\delta V=|\Pi|=55.9$ mV, and the maximum is $\Pi^2G/2=25.9$ nW. That bias is $2.16k_BT/q$, outside the linear-response range assumed in Section 1. The exact optimum therefore needs the finite-bias Landauer integrals that the lab evaluates. The linear analysis still shows the design logic correctly: the Peltier sign is set by the transport energies relative to $\mu$, reversing the current reverses it, and Joule heating sets an upper limit on useful current.

[The lab](../scripts/thermoelectric_lab.py) evaluates moments, verifies $\Pi=TS$, compares full finite-temperature Landauer integrals with their linear expansion, and scans bounded filter widths. Halving symmetric perturbations reduces the relative linearization error by about four, as expected for the leading neglected odd-response term. [The saved receipt](../thermoelectric-checks.json) records the values and numerical error. These are teaching calculations, not a material-performance forecast.

Full L57 and L58 thermoelectric caption coverage, with explicit conversion from the course's electron-flux current to physical signed charge current. Next: the discrete-state dot introduced at [L58 21:20](https://www.youtube.com/watch?v=tZBwlUlqwmI&t=1280s). Caption-based self-review; no full audiovisual or independent expert audit.
