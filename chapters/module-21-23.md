LECTURES 21–23 · MODES AND THE TRANSITION TO DIFFUSION

# From directional flux to propagating modes

A mode counts an independent transverse wave pattern that can propagate; a density of states counts capacity within an energy interval.

Source spine: [L21: Modes I](https://www.youtube.com/watch?v=rj5QebU26I4), [L22: Modes II](https://www.youtube.com/watch?v=rO-MuOqYSQg), and [L23: Modes, Diffusive Transport](https://www.youtube.com/watch?v=1FsoCyco-9s). All three retained official caption texts were read sequentially. Integer transverse counting, angular-measure checks and finite-difference thresholds make the geometric interpretation precise without treating an electron as a rigid particle of wavelength-sized diameter.

## How many current-carrying channels fit across 20 nm?

Consider a ballistic channel in a two-dimensional electron gas, 20 nm wide, with an isotropic effective mass of $0.2m_e$. At energy 0.1 eV above the unconfined band edge, a smooth formula predicts 4.612 modes. A propagating transverse eigenmode is a discrete object, however. The exact hard-wall count is four. We need both descriptions: integer counting near individual thresholds and a continuum estimate when many modes are occupied.

Keep spin separate. In this module, $M(E)$ counts orbital modes including any explicitly stated valley multiplicity, while a twofold spin degeneracy appears in the current prefactor $2q/h$. The density of states $D(E)$ includes both spins. This convention will be used in every conversion from stored population to flux.

## 1. Density and directional velocity determine flux [L21 04:33](https://www.youtube.com/watch?v=rj5QebU26I4&t=273s)

Let the channel have transport length $L$, width $W$, and positive electron propagation direction $x$ from source to drain. For a small energy interval, write $n_+(E)dE$ for right-moving electron number per area. This is a number density, not electrical charge density; multiplying by the positive charge magnitude $q$ gives a charge magnitude. The right-moving current magnitude across width $W$ is $qWn_+v_x^+dE$, where $v_x^+(E)$ is the average positive longitudinal speed under the population measure of those states.

The right-moving population stored in a uniform channel is $LWn_+dE$. Dividing its charge magnitude by that right-moving flux gives $L/v_x^+$. This density-to-flux residence relation continues the high-bias thought experiment of L20. It requires that the counted population correspond to the same directed stream as the counted flux. The total population of both directions divided by a small net current is generally a different quantity.

A Hall measurement can constrain a carrier density under a suitable Hall transport model, as motivated in the source. A conventional Hall coefficient does not directly resolve $n_+(E)$ at every energy, and multiple bands, scattering factors or nonclassical regimes can alter its interpretation. The energy-resolved density here is a model quantity whose integral can be related to an appropriate experiment; it should not be labeled an independently measured function without such an inversion.

## 2. The angular measure controls the average [L21 12:04](https://www.youtube.com/watch?v=rj5QebU26I4&t=724s)

For an isotropic two-dimensional parabolic dispersion, let $\epsilon=E-E_c>0$ be kinetic energy above band edge $E_c$, $m^*$ the positive effective mass, and $v(E)=\sqrt{2\epsilon/m^*}$ the speed. States on a constant-energy circle have a uniform angular population measure. A right-moving state makes angle $\theta\in(-\pi/2,\pi/2)$ with $x$ and has longitudinal velocity $v\cos\theta$.

Average over right-moving population states, not over a separately flux-weighted injection ensemble:

$$v_x^+=v\frac{\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta}{\int_{-\pi/2}^{\pi/2}d\theta}=\frac{2v}{\pi},\qquad \tau_{\rm res}=\frac{\pi L}{2v}.$$

The numerator is two and the angular interval has length $\pi$. In three dimensions, the uniform population measure on a velocity hemisphere is proportional to $\sin\theta\,d\theta\,d\varphi$. Its normalized average of $\cos\theta$ is one half, giving $v_x^+=v/2$. A single one-dimensional propagating branch has $v_x^+=v$.

These are directional averages at fixed energy; they are not averages over a thermal distribution of energies. Nor is $L/\langle v_x\rangle$ generally equal to a uniformly weighted average of $L/v_x$. Near grazing incidence the latter can diverge. Electrons counted as crossing an injection surface instead have a flux weight proportional to $\cos\theta$. Under that event measure the mean flight time is $\int\cos\theta[L/(v\cos\theta)]d\theta/\int\cos\theta d\theta=\pi L/(2v)$, agreeing with the stored-population/flux result. The measure, rather than a verbal claim about an “average electron,” resolves the distinction.

## 3. Derive the density–velocity–mode relation [L22 10:31](https://www.youtube.com/watch?v=rO-MuOqYSQg&t=631s)

Let $D(E)dE$ count all channel states in the energy interval, including two spins and both directions. With symmetric dispersion the right-moving half has capacity $D(E)dE/2$. Ideal contacts populate right-moving incident states with $f_S$ and left-moving incident states with $f_D$. The net electron flux magnitude is therefore $Dv_x^+(f_S-f_D)dE/(2L)$.

Compare its current $q$ times that flux with the spin-degenerate Landauer form $(2q/h)M(E)(f_S-f_D)dE$. This gives

$$M(E)=\frac{h}{4L}v_x^+(E)D(E).$$

The factor four contains two distinct counting choices: half of the density belongs to each direction, and two spins have been placed in the Landauer prefactor rather than in $M$. If spin is instead included in the mode count, use $q/h$ in the current and modify the density-to-mode conversion accordingly. A numerical factor cannot be moved between definitions without tracking both sides of the equation.

The rate model's symmetric characteristic time can be calibrated by $\tau=L/v_x^+$ in this directed ballistic population problem. With its partial energy width $\gamma=\hbar/\tau$, the previous combination $\pi\gamma D/2$ becomes $hDv_x^+/(4L)$. Thus the geometric mode count supplies the extra physical calibration that dimensional analysis alone did not establish. An energy linewidth in joules and a de Broglie wavelength in meters remain different quantities even when a derivation relates their associated scales.

## 4. Obtain the continuum counts in one, two and three dimensions [L22 15:16](https://www.youtube.com/watch?v=rO-MuOqYSQg&t=916s)

Assume one isotropic parabolic valley, or multiply the following counts by an explicitly degenerate valley factor $g_v$. Set $k=\sqrt{2m^*\epsilon}/\hbar$. The spin-included one-dimensional density per length for one subband is $2g_v/(\pi\hbar v)$. Substituting $v_x^+=v$ into the conversion gives $M_{1D}=g_v$ above that subband threshold. The divergent density and vanishing velocity cancel exactly.

For a two-dimensional gas, density per area is $g_vm^*/(\pi\hbar^2)$. Using total area $LW$ and $v_x^+=2v/\pi$ gives $M_{2D}/W=g_vm^*v/(\pi\hbar)=g_vk/\pi$. In three dimensions, density per volume is $g_vm^*k/(\pi^2\hbar^2)$. Use cross-sectional area $A$ and $v_x^+=v/2$ to obtain $M_{3D}/A=g_vk^2/(4\pi)$.

Channel modelDOS energy dependence above thresholdOrbital mode dependenceOne 1D subband$\epsilon^{-1/2}$$M=g_v$Wide 2D sheet of width Wconstant$M\approx g_vW\sqrt{2m^*\epsilon}/(\pi\hbar)$Wide 3D cross section A$\sqrt\epsilon$$M\approx g_vAm^*\epsilon/(2\pi\hbar^2)$

All counts vanish below the corresponding propagation thresholds. A step function is a convenient notation for that onset, but its assigned value at an exact threshold does not settle a zero-velocity limiting case or a finite-temperature measurement. The continuum two- and three-dimensional expressions can be noninteger; they approximate a discrete sum when many transverse states fit. A wire with several occupied transverse subbands has several 1D modes, not one mode for its entire spectrum.

Valley degeneracy counts distinct band minima or equivalent sets of states. It does not let indistinguishable electrons evade Pauli exclusion in one complete quantum state. If valleys have different edges, masses or orientations, sum their separate counts instead of applying one constant multiplier.

## 5. Half-wavelength fitting is transverse state counting [L22 25:50](https://www.youtube.com/watch?v=rO-MuOqYSQg&t=1550s)

The de Broglie wavelength at the given parabolic energy is $\lambda_{\rm dB}=2\pi/k$. The smooth 2D expression becomes $M\approx g_vW/(\lambda_{\rm dB}/2)$. Its useful interpretation is that the transverse boundary conditions admit standing-wave patterns separated by a half-wavelength scale. It does not assign each electron an impenetrable physical width $\lambda_{\rm dB}/2$ or reserve a distinct lane for each electron.

For hard walls at $y=0$ and $y=W$, transverse wave numbers are $k_{y,n}=n\pi/W$ for positive integer $n$. The subband thresholds are $E_n=E_c+\hbar^2(n\pi/W)^2/(2m^*)$. A mode propagates longitudinally when $E>E_n$, since the remaining kinetic energy makes $k_x$ real. Therefore the exact count is $M(E)=g_v\sum_{n\ge1}\Theta(E-E_n)$, with the usual qualification at exact onsets.

### The 20 nm channel

For $m^*=0.2m_e$ and $W=20$ nm, the first thresholds above $E_c$ are approximately 4.70038, 18.8015, 42.3034, 75.2060 and 117.509 meV. At 100 meV, four modes are open. The continuum estimate is 4.61247, which smooths the staircase. With ideal unit transmission and two spins, low-temperature conductance is $4(2q^2/h)=309.924$ microsiemens.

An independently discretized transverse Hamiltonian with 300 interior grid points finds the same four open modes at 100 meV and reproduces the first eight thresholds within 0.1%. This checks the integer pattern without defining it by rounding the continuum expression after the fact.

For a rectangular 3D cross section with hard-wall widths $W_y,W_z$, thresholds have the form $E_{n_y,n_z}=E_c+\hbar^2\pi^2(n_y^2/W_y^2+n_z^2/W_z^2)/(2m^*)$. Count positive integer pairs within the allowed quarter ellipse. Its leading area approximation gives $Ak^2/(4\pi)$, but boundary corrections can be substantial when few pairs fit. For the 20 nm by 15 nm teaching cross section at 100 meV, exact counting gives nine modes while the continuum estimate is 12.5319; this is too large a discrepancy to hide in a precision device prediction.

## 6. Conductance plateaus test the mode picture

In the low-temperature, low-bias, nearly ideal transmission limit, opening one additional spin-degenerate orbital mode increases conductance by $2q^2/h$. The [1988 point-contact experiment of van Wees and collaborators](https://pure.rug.nl/ws/files/14504498/1988PhysRevLettvWees.pdf) and the [ballistic-constriction experiment of Wharam and collaborators](https://doi.org/10.1088/0022-3719/21/8/002) provide direct historical tests of subband-resolved quantization. They connect a transverse wave-pattern count to an electrical measurement rather than just a suggestive highway analogy.

Thermal smearing, imperfect transmission, spin splitting, interactions and nonadiabatic constrictions can alter a measured staircase. A continuum expression for $M(E)$ is useful for broad many-mode channels but cannot by itself predict the detailed shape of an individual threshold. If an applied gate changes both the transverse spectrum and the transmission, both effects must be included.

## 7. Scattering changes transmission before it changes the definition of a mode [L23 17:15](https://www.youtube.com/watch?v=1FsoCyco-9s&t=1035s)

A long channel can support the same incident transverse modes while scattering prevents some incident flux from reaching the other reservoir. Define a transmission probability $T_n(E)$ for each incoming mode. The effective throughput is $\sum_nT_n(E)$; if all modes share a common transmission $\mathcal T(E)$, it is $M(E)\mathcal T(E)$. A reduced throughput does not mean a mode has literally disappeared from the lead spectrum.

The scattering mean free path $\lambda$ is distinct from $\lambda_{\rm dB}$. The former characterizes a specified scattering process; the latter comes from the wave number. Elastic scattering changes direction or phase without transferring energy to another degree of freedom, while inelastic scattering redistributes energy. A two-reservoir energy-conserving transmission formula directly accommodates elastic scattering; energy-changing processes require an extended transport model or additional equilibrating regions.

The energy-level/random-walk picture introduced near the end of L23 motivates diffusion. It should not be read as an assertion that every collision loses energy or that an electron below a reservoir chemical potential is permanently trapped. Pauli occupation, detailed balance and energy-transfer mechanisms determine which transitions are allowed. The next module derives a controlled two-stream transmission model and identifies its mean-free-path convention.

![Integer transverse mode staircase compared with its continuum estimate, and the cancellation of inverse-square-root density with square-root speed](../assets/modes-counting.svg)

Figure 6. The upper panel counts hard-wall transverse eigenmodes for the declared 20 nm channel. The lower panel separately normalizes DOS and speed within one 1D subband; their product remains finite and constant above its threshold. The curves do not assign a geometrical diameter to an electron.

## 8. Reproduce the counts and angular weighting

[The mode-counting laboratory](../scripts/modes_lab.py) compares analytic transverse thresholds with an independent finite-difference Hamiltonian, checks integer versus continuum counts, evaluates the angular population mean and injection-weighted residence time, and counts a finite rectangular cross section. Its inputs and spin convention are explicit. [The numeric receipt](../modes-checks.json) records all values and assertions. It models hard boundaries, one isotropic parabolic valley and ideal propagation; no scattering rate or fabricated material fit is inferred.

## Exercises with worked solutions

**1. Derive the positive-direction average speed in 3D.**

At fixed speed, use the hemisphere measure $\sin\theta\,d\theta\,d\varphi$ for $0\le\theta\le\pi/2$. The azimuthal integral cancels between numerator and denominator. Then $v_x^+=v[\int_0^{\pi/2}\cos\theta\sin\theta d\theta]/[\int_0^{\pi/2}\sin\theta d\theta]=v(1/2)/1=v/2$. Uniform weighting of the polar angle alone would give the wrong answer.

**2. Explain why the 1D DOS singularity gives a finite mode contribution.**

For two spins and one valley, density per length is $2/(\pi\hbar v)$. Substitution into $M=(h/4)vD_{1D}$ gives $M=h/(2\pi\hbar)=1$. As energy approaches a subband onset from above, density diverges while velocity tends to zero and their product has a finite limit. This does not imply infinitely many populated states at the exact threshold.

**3. Which mass controls a wide anisotropic 2D mode count?**

For $E-E_c=\hbar^2k_x^2/(2m_x)+\hbar^2k_y^2/(2m_y)$, propagation along $x$ requires the transverse contribution to remain below the total energy. Thus $|k_y|<\sqrt{2m_y(E-E_c)}/\hbar$. Hard-wall transverse counting gives $M/W\approx\sqrt{2m_y(E-E_c)}/(\pi\hbar)$ per valley. The transverse mass controls the count; the longitudinal mass affects velocities and occupations but cancels out of this particular count.

**4. Does a noninteger effective throughput contradict integer mode counting?**

No. Four incident orbital modes with transmissions 1, 0.8, 0.6 and 0.2 have throughput sum 2.6. The number of incoming modes is still four. Their linear conductance in the stated spin convention is $2.6(2q^2/h)$. Integer mode count and noninteger transmission sum describe different objects.

**5. Why can a single global charge/current ratio fail near equilibrium?**

Filled states can store charge even when right- and left-moving currents cancel. As the bias tends to zero, net current tends to zero while that charge remains finite, so the ratio diverges. The residence argument used a matching directed population and directed flux, or a carefully specified source-filled/drain-empty energy window. It did not identify the entire Fermi sea with the net current-carrying population.

**6. Show that the exact hard-wall 2D count is the integer part of the continuum estimate, then size a five-mode channel.**

With one valley, a transverse mode $n$ propagates at energy $E$ when $E>E_n$, that is, when $n\pi/W<k$ with $k=\sqrt{2m^*(E-E_c)}/\hbar$. The open modes are the positive integers smaller than $Wk/\pi$. If $Wk/\pi$ is not an integer, their number is $\lfloor Wk/\pi\rfloor$, the integer part. The continuum estimate of Section 4 is $M_{2D}=Wk/\pi$ for one valley. The exact hard-wall count is therefore the continuum value rounded down, which explains why 4.612 became four in the 20 nm example. This simple relation is special to one transverse dimension with hard walls. In the 3D rectangular case, the count of integer pairs inside a quarter ellipse loses a boundary strip, and nine modes against a continuum value of 12.53 is not a rounding.

For the design, keep $m^*=0.2m_e$ and $E-E_c=100$ meV, so $k=0.7245$ nm$^{-1}$. Five modes require $W>5\pi/k=21.68$ nm. At exactly that width the fifth threshold sits at 100 meV and the mode is only marginally open. Choose $W=22$ nm. Its thresholds are 3.88, 15.54, 34.96, 62.15 and 97.12 meV, so the fifth threshold lies only 2.88 meV below the operating energy.

The temperature then decides whether the integer count is observable. The spacing between the fourth and fifth thresholds is 34.96 meV. At 300 K, $k_BT=25.85$ meV is comparable to that spacing, so the Fermi window smears the staircase and the fifth mode conducts only partially. At 4.2 K, $k_BT=0.362$ meV, and the step is sharp. A five-mode specification is therefore a statement about width, operating energy and temperature together. The model also assumes hard walls; a softer confining potential shifts every threshold.

Caption-based coverage includes L21's charge/current and angular-speed derivation; L22's dimensional counts and half-wavelength interpretation; L23's DOS-versus-mode comparison and introduction of diffusive transmission. Interpretations of transcribed dimensional or rate wording are qualified by explicit equations, without attributing a caption defect to an uninspected slide or recording. [Coverage ledger](../source-map.html) · [Markdown mirror](module-21-23.md)

[Next module](module-24-27.html) · [Markdown source](module-21-23.md) · [Source coverage](../source-map.html)
