LECTURE 03 · BASICS OF QUANTUM MECHANICS

# Quantum states before transport

A state, its probabilities, its measurable observables, and its boundary conditions answer different questions.

Source: [Lecture 3, 30:26](https://www.youtube.com/watch?v=kwHAFSLzfZU), Prof. Vishvendra Singh Poonia. The official English transcript supplies the sequence. Normalization, measurement, and delta-potential qualifications below explicitly repair oversimplifications in the captioned presentation.

## A nanometer channel needs a spectrum

Before a contact can populate a channel, the channel must have states to populate. Suppose an electron propagates in a region with no varying potential energy. We want to predict its allowed energy as a function of spatial wave number, then understand what a boundary would change. Treating the electron as a point following a single classical trajectory does not supply the required spectrum.

The recurring model is a nonrelativistic, spinless single electron in one spatial dimension. This deliberately restricted model isolates wave propagation. Spin degeneracy, many-electron statistics, realistic material bands, and open-contact boundary conditions will be added when the physical question needs them.

## 1. A wave function specifies a state, not a trajectory [05:11](https://www.youtube.com/watch?v=kwHAFSLzfZU&t=311s)

Let $x$ denote position in meters and $t$ time in seconds. The complex-valued function $\psi(x,t)$ is the position representation of a pure quantum state. Its allowed mathematical setting is a Hilbert space: a complete vector space with an inner product. For square-integrable one-dimensional wave functions, the inner product is $\langle\phi,\psi\rangle=\int\phi^*(x)\psi(x)\,dx$, where a star means complex conjugation.

For a normalized state, $\int|\psi(x,t)|^2\,dx=1$. Its probability density $|\psi|^2$ has units inverse meters, and $\psi$ has units inverse square root meters in this representation. Probability itself is dimensionless. For an interval from $a$ to $b$, with endpoints measured in meters, the position-measurement probability is

$$\Pr(a\le x\le b\mid t)=\int_a^b|\psi(x,t)|^2\,dx.$$

A density is not a probability at a mathematical point. The probability in a short interval $dx$ is approximately $|\psi(x,t)|^2dx$. In three dimensions the volume element replaces $dx$, and the density has units inverse cubic meters. Confusing these quantities creates both dimensional errors and incorrect interpretations of sharply peaked states.

A constant overall phase does not change the pure physical state. If $\theta$ is real, replacing $\psi$ by $e^{i\theta}\psi$ leaves every normalized expectation unchanged. Relative phases between components can change interference. It is therefore wrong to discard the complex phase on the grounds that probability uses only a modulus square.

### A check that phase matters

Let $\phi_1$ and $\phi_2$ be normalized orthogonal wave functions and consider $\psi=(\phi_1+e^{i\theta}\phi_2)/\sqrt2$. The position density is $(|\phi_1|^2+|\phi_2|^2+2\operatorname{Re}[e^{i\theta}\phi_1^*\phi_2])/2$. Orthogonality makes the integrated cross term zero, so normalization is unchanged, but the cross term can be nonzero locally. Relative phase can therefore move probability in space without changing the total probability.

## 2. Operators and measurement outcomes [09:43](https://www.youtube.com/watch?v=kwHAFSLzfZU&t=583s)

An observable is represented by a suitable self-adjoint operator on a specified domain. In the elementary differential models used here, position acts by multiplication, $(\hat x\psi)(x)=x\psi(x)$, and momentum acts as $\hat p\psi=-i\hbar\,\partial\psi/\partial x$. The reduced Planck constant is $\hbar=h/(2\pi)$ in joule-seconds; $i$ is the imaginary unit satisfying $i^2=-1$. Boundary conditions are part of the operator domain and cannot be omitted when making claims about self-adjointness.

For a normalized state and observable $\hat A$, the expectation is $\langle A\rangle=\langle\psi,\hat A\psi\rangle=\int\psi^*(\hat A\psi)\,dx$, provided the state is in the required domain. It is an ensemble average over identically prepared systems. Applying an operator algebraically to a wave function is not itself a physical measurement procedure.

An eigenstate $\phi_a$ of $\hat A$ satisfies $\hat A\phi_a=a\phi_a$, with eigenvalue $a$ a possible ideal measurement outcome. If a normalized state is expanded in an orthonormal discrete eigenbasis as $\psi=\sum_a c_a\phi_a$, the coefficients satisfy $\sum_a|c_a|^2=1$. An ideal projective measurement yields outcome $a$ with probability $|c_a|^2$, and its expectation is $\sum_a a|c_a|^2$.

The distinction matters operationally. Repeating measurements on freshly prepared copies tests the expectation. Measuring the same isolated system repeatedly after an ideal first measurement can give a different sequence because the first measurement changes its state. For a degenerate observable, the projection is onto the relevant eigenspace; it need not select one arbitrarily chosen basis vector inside that eigenspace. More general measurements require a broader model than the projective postulate used here.

### An average that is never observed in one trial

Take two energy eigenstates with energies $E_1=1$ eV and $E_2=4$ eV, where an electronvolt, eV, is the energy $q$ joules gained by charge magnitude $q$ through one volt. Prepare $\psi=\sqrt{3/4}\,\phi_1+\sqrt{1/4}\,\phi_2$. An ideal energy measurement gives 1 eV with probability 3/4 and 4 eV with probability 1/4. The expectation is $\langle E\rangle=1.75$ eV. It is not an available individual outcome in this two-level state.

The second moment is $\langle E^2\rangle=(3/4)1^2+(1/4)4^2=4.75$ eV$^2$. The variance, defined as $\langle E^2\rangle-\langle E\rangle^2$, is 1.6875 eV$^2$. This confirms that a precise expectation does not imply a sharply defined energy in each preparation.

## 3. Evolution and stationary states [14:25](https://www.youtube.com/watch?v=kwHAFSLzfZU&t=865s)

Let $m$ be the particle mass and $U(x,t)$ its potential energy in joules. The Hamiltonian operator, which generates time evolution and represents total energy in this model, is $\hat H=-\hbar^2\partial_x^2/(2m)+U$. The nonrelativistic time-dependent Schrödinger equation is

$$i\hbar\frac{\partial\psi}{\partial t}=\left[-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}+U(x,t)\right]\psi.$$

The first term on the right represents kinetic energy. Substituting the momentum operator into $\hat p^2/(2m)$ produces its minus sign and its second derivative. The term $U\psi$ is multiplication by the potential energy. Both sides have units energy times wave-function amplitude, so the equation is dimensionally consistent.

If the Hamiltonian is time independent, seek a separated energy eigenstate $\psi(x,t)=\phi(x)\chi(t)$. Substitution and division by the nonzero product give $i\hbar\chi'/\chi=(\hat H\phi)/\phi$. The left side depends only on time and the right only on position, so both equal a constant energy $E$. Solving the temporal equation yields $\chi(t)=e^{-iEt/\hbar}$ up to a constant normalization. The spatial equation is

$$\left[-\frac{\hbar^2}{2m}\frac{d^2}{dx^2}+U(x)\right]\phi(x)=E\phi(x).$$

An energy eigenstate's density is stationary because the time factor has unit modulus. A time-independent Hamiltonian does not force every state to be one stationary eigenstate. A superposition evolves with different phase rates for different energies, and interference can make its position density time dependent. Conservation of energy probabilities is a weaker statement than having one exact energy.

## 4. Normalization and boundary conditions must match the model [16:42](https://www.youtube.com/watch?v=kwHAFSLzfZU&t=1002s)

A bound one-particle state should be normalizable: the integral of $|\psi|^2$ is finite and can be scaled to one. This does not mean that every useful idealized solution is square-integrable over the entire real line. A momentum plane wave has constant density and cannot have finite total probability on an infinite line. Scattering theory uses generalized normalization, finite-box normalization, or normalizable wave packets to handle this distinction.

For constant mass and a finite nonsingular potential, both the wave function and its first derivative are continuous at an interface. To see the derivative condition, integrate the stationary Schrödinger equation from $-\epsilon$ to $+\epsilon$ across an interface at zero:

$$-\frac{\hbar^2}{2m}\big[\phi'(+\epsilon)-\phi'(-\epsilon)\big]+\int_{-\epsilon}^{+\epsilon}(U-E)\phi\,dx=0.$$

If the integrand remains bounded, its integral vanishes as $\epsilon$ approaches zero, forcing the derivative jump to vanish. The assumptions are doing the work. A singular potential or a spatially varying effective mass changes the matching problem. The correct boundary conditions come from the chosen Hamiltonian, rather than a universal instruction to differentiate any curve smoothly.

A useful counterexample is $U(x)=g\delta(x)$, where $\delta$ is the Dirac delta distribution and $g$ has units joule-meters. Integration gives

$$\phi'(0^+)-\phi'(0^-)=\frac{2mg}{\hbar^2}\phi(0).$$

The ordinary delta potential has a continuous wave function and a discontinuous first derivative. The retained caption text suggests a discontinuity of the wave function itself in this example; the matching calculation corrects that statement. The [UC San Diego course derivation](https://quantummechanics.ucsd.edu/ph130a/130_notes/node141.html) supplies an independently checked boundary-condition reference. More exotic point interactions exist, but are not the ordinary delta potential specified here.

## 5. The free electron supplies the baseline dispersion [20:36](https://www.youtube.com/watch?v=kwHAFSLzfZU&t=1236s)

For a free particle choose the potential-energy reference $U=0$. For positive energy $E$, define wave number $k=\sqrt{2mE}/\hbar$, with units inverse meters. The stationary equation reduces to $\phi''+k^2\phi=0$. Its general solution is $Ae^{ikx}+Be^{-ikx}$, equivalently a linear combination of sine and cosine with complex coefficients. These basis choices represent the same two-dimensional solution space at the specified positive energy.

Apply the momentum operator to the right-moving plane wave: $-i\hbar\,d(e^{ikx})/dx=\hbar k e^{ikx}$. Thus this component has momentum $p=\hbar k$ and energy

$$E(k)=\frac{\hbar^2k^2}{2m}.$$

The energy–wave-number relation is called the dispersion relation. It is parabolic for this free nonrelativistic particle. The signs $+k$ and $-k$ have the same energy but opposite momenta, so a state count must retain both directions. A sine standing wave combines opposite traveling waves and is not a one-direction current-carrying state.

For a narrow wave packet around wave number $k$, group velocity is $v=(1/\hbar)dE/dk=\hbar k/m$. The de Broglie wavelength is $\lambda_{\rm dB}=2\pi/|k|$ for nonzero wave number; it is different from the scattering mean free path $\lambda$ used in transport. At $k=1$ nm$^{-1}$ for a free electron, the retained calculation gives $E=0.0380998$ eV, $v=1.15768\times10^5$ m/s, and wavelength $6.28319$ nm.

A finite-box normalization clarifies the state. Impose periodic boundary conditions on a length $\ell$. A normalized traveling wave is $\phi=e^{ikx}/\sqrt\ell$, and periodicity requires $k=2\pi n/\ell$ for integer $n$. Its density is $1/\ell$. The one-dimensional probability current is $j=(\hbar/m)\operatorname{Im}(\phi^*\phi')=\hbar k/(m\ell)=v/\ell$. Multiplying by electron charge gives electrical current per occupied state, with the appropriate sign convention. This is the flux object used in Lecture 2's conductance counting.

As $\ell$ grows, adjacent wave numbers become arbitrarily close, giving the continuous free-space dispersion. Confinement by hard boundaries instead permits only certain standing waves, which will produce discrete energies in Lecture 4. Neither a discrete spectrum nor a band gap follows from the parabola alone; it is the combination of Hamiltonian and boundary conditions that determines the spectrum.

## 6. What must change for a semiconductor channel

The free-electron model omits the periodic lattice, carrier interactions, spin, disorder, and contacts. In a crystal, a periodic potential changes the dispersion and can create forbidden energy intervals. Near a suitable band extremum, an effective mass can sometimes restore a local parabolic approximation, but that mass must be derived from band curvature rather than silently identified with the vacuum rest mass.

The present Schrödinger equation is nonrelativistic. It assumes a fixed particle number and the stated potential model. It is not a complete treatment of electron creation, relativistic bands, or many-body correlations. For device calculations its usefulness comes from controlled approximations, not a claim that one scalar wave function is every electron in a transistor.

## Exercises with worked solutions

**1. Derive and interpret the free-particle velocity.**

Start from $E=\hbar^2k^2/(2m)$. Differentiate with respect to $k$ to get $dE/dk=\hbar^2k/m$. Dividing by $\hbar$ gives group velocity $v=\hbar k/m=p/m$. Reversing $k$ changes velocity's sign without changing the energy. This consistency check is specific to the free parabolic dispersion.

**2. Does a time-independent Hamiltonian imply a stationary density?**

No. Let $\psi=c_1\phi_1e^{-iE_1t/\hbar}+c_2\phi_2e^{-iE_2t/\hbar}$ with distinct energies. Its density has an interference term proportional to $c_1^*c_2\phi_1^*\phi_2e^{-i(E_2-E_1)t/\hbar}$ plus its complex conjugate. This generally oscillates. A single energy eigenstate, or a suitable incoherent mixture diagonal in energy, avoids this time-dependent interference.

**3. Normalize a plane wave on a finite periodic interval.**

Write $\phi=Ae^{ikx}$ on $0\le x\le\ell$. Then $\int_0^\ell|\phi|^2dx=|A|^2\ell=1$, so $|A|=1/\sqrt\ell$. The global phase of $A$ is immaterial. Periodicity separately gives $e^{ik\ell}=1$, hence $k\ell=2\pi n$. Normalization determines amplitude; the boundary condition determines allowed wave number. They answer different questions.

**4. Check an attractive delta-potential bound state.**

Take $U=-g\delta(x)$ with $g>0$, and propose $\phi=Ae^{-\kappa|x|}$, $\kappa>0$. Away from zero, the stationary equation gives $E=-\hbar^2\kappa^2/(2m)$. At zero, $\phi'(0^+)-\phi'(0^-)=-2\kappa A$. The matching condition for strength $-g$ requires $-2\kappa A=-2mgA/\hbar^2$, giving $\kappa=mg/\hbar^2$ and $E=-mg^2/(2\hbar^2)$. Normalization gives $1=2|A|^2\int_0^\infty e^{-2\kappa x}dx=|A|^2/\kappa$, so $|A|=\sqrt\kappa$. The wave function is continuous, while its slope changes abruptly as the singular potential requires.

**5. Derive the probability current of two counter-propagating plane waves.**

Take $U=0$ and $\phi(x)=Ae^{ikx}+Be^{-ikx}$ with real $k>0$ and complex constants $A$ and $B$. Section 5 defined the one-dimensional probability current as $j=(\hbar/m)\operatorname{Im}(\phi^*\phi')$. The derivative is $\phi'=ik(Ae^{ikx}-Be^{-ikx})$. Multiply by the conjugate $\phi^*=A^*e^{-ikx}+B^*e^{ikx}$:

$$\phi^*\phi'=ik\Big(|A|^2-|B|^2+AB^*e^{2ikx}-A^*Be^{-2ikx}\Big).$$

The two cross terms are $AB^*e^{2ikx}$ and minus its complex conjugate, so their sum $w-w^*$ is purely imaginary. Multiplied by $ik$, it becomes purely real and contributes nothing to the imaginary part. Hence $j=(\hbar k/m)(|A|^2-|B|^2)$, independent of $x$.

Three consequences follow. A standing wave $\sin kx$ has $|A|=|B|$ and carries zero current, as Section 5 stated. The density $|\phi|^2$ of this superposition does oscillate in space through the cross terms, but the current does not, so a spatially modulated density need not mean a spatially varying flow. Finally, the counter-propagating parts contribute separately to $j$, which justifies counting right- and left-moving states separately in Lecture 2. Constant $j$ is also what the continuity equation requires for any stationary state in one dimension.

**6. Compare a thermal electron wavelength with a 10 nm channel.**

Use a representative kinetic energy $E=k_BT=25.85$ meV at 300 K. The free-particle relation gives $k=\sqrt{2mE}/\hbar$ and $\lambda_{\rm dB}=2\pi/k$. For the free-electron mass, $\lambda_{\rm dB}\approx7.63$ nm. For an effective mass $0.26m_e$, the wavelength is larger by $1/\sqrt{0.26}$ and equals about 14.96 nm. Inverting the question, a 10 nm wavelength corresponds to a kinetic energy of 15.04 meV for $m_e$ and 57.85 meV for $0.26m_e$. Both energies lie within a few $k_BT$ of the representative energy.

The comparison shows that a 10 nm transverse dimension is of the same order as the relevant electron wavelengths. Wave effects such as discrete transverse levels therefore cannot be dismissed on size alone. Two assumptions limit the estimate. The effective-mass substitution requires a parabolic band near its extremum, as Section 6 warns. And $E=k_BT$ is one point of a distribution, not the distribution itself. The wavelength $\lambda_{\rm dB}$ is also unrelated to the scattering mean free path $\lambda$ of Lecture 1: the first decides whether confinement changes the spectrum, and the second decides whether collisions randomize transport.

Scope: the complete official transcript was read; no audiovisual slide audit. Boundary-condition and normalization repairs are research-supported teaching extensions. [Numerical check](../scripts/check_models.py) · [Markdown mirror](lecture-03.md)
