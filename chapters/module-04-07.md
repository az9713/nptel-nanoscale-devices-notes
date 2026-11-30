LECTURES 04–07 · CONFINEMENT, PERIODIC SOLIDS, KRONIG–PENNEY MODEL

# Confinement and the origin of energy bands

Boundary conditions discretize a finite well; coherent coupling among repeated wells produces allowed bands separated by gaps.

Source spine: [L4: Electron in a Potential Well](https://www.youtube.com/watch?v=IeyzDIwkhWo), [L5: Electrons in Solids](https://www.youtube.com/watch?v=43MW3cUsvH0), [L6: KP Model](https://www.youtube.com/watch?v=Gk017lsvVdI), [L7: KP Model, Effective Mass](https://www.youtube.com/watch?v=n0O6-6KZ2ao). The final title anticipates material: L7 ends with bands and finite-crystal wave-number counting; effective-mass development follows in L8. The entire official caption sequence of L4–7 was read. Calculations below are independently constructed teaching examples.

## Can a thin channel be treated as a smaller bulk solid?

A channel only 5 nm thick can restrict electronic motion across its thickness even when electrons still propagate along its length. Separately, the atomic lattice is a periodic potential rather than empty space. These two facts can both restrict energy, but they do so differently. A device designer needs to distinguish transverse confinement levels from the allowed bands of the underlying crystal.

Retain the single-electron Schrödinger model of Lecture 3, with electron mass $m$, reduced Planck constant $\hbar$, coordinate $x$ in meters, and potential energy $U(x)$ in joules. We first solve one hard-wall interval, then a repeated finite-barrier cell. A bound-state quantum number, a local oscillation wave number, and a Bloch wave number will receive different symbols.

## 1. A hard-wall interval selects standing waves [L4 03:23](https://www.youtube.com/watch?v=IeyzDIwkhWo&t=203s)

Define an interval of width $w>0$ with $U=0$ for $0<x<w$, and impose impenetrable boundaries at zero and $w$. The infinite exterior potential is an idealized limiting description. The corresponding Hamiltonian on this interval has Dirichlet boundary conditions $\phi(0)=\phi(w)=0$. It is these boundary conditions, not an attempt to assign an ordinary finite value to an infinite potential, that define the hard-wall problem.

At positive energy $E$, define $\alpha=\sqrt{2mE}/\hbar$, a spatial wave number in inverse meters. Inside the well the stationary equation is $\phi''+\alpha^2\phi=0$, so $\phi=A\sin(\alpha x)+B\cos(\alpha x)$ with complex amplitudes $A,B$. The left boundary gives $B=0$. A nonzero state has $A\ne0$, and the right boundary then requires $\sin(\alpha w)=0$, hence $\alpha w=n\pi$.

Choose $n=1,2,3,\ldots$ to label distinct states. The value zero gives the identically zero function and cannot be normalized. Negative integers merely change the sine's overall sign; they are not additional independent states of this one-dimensional hard-wall well. The energies are

$$E_n=\frac{\hbar^2\pi^2n^2}{2mw^2},\qquad n=1,2,3,\ldots.$$

The unchanged local differential equation and changed boundary conditions have selected a discrete spectrum from the free-particle parabola. These standing-wave states are not simultaneously momentum eigenstates: each sine contains traveling components with opposite momenta. Plotting both $+n\pi/w$ and $-n\pi/w$ as independent hard-wall states would double-count this spectrum. Periodic boundaries, considered later, have a different state-counting rule.

The first derivative is not required to match a zero exterior derivative at an infinite hard wall. Doing so would force the interior solution to vanish as well. The finite-potential continuity argument of Lecture 3 assumed a bounded potential at the interface; the infinite-wall limit lies outside that assumption. One must carry the correct operator domain into the limiting model.

## 2. Normalization, nodes, and the scale of confinement [L4 15:06](https://www.youtube.com/watch?v=IeyzDIwkhWo&t=906s)

The probability density is $|\phi|^2$, with units inverse length. Normalize by requiring $|A|^2\int_0^w\sin^2(n\pi x/w)\,dx=1$. Using $\sin^2z=(1-\cos2z)/2$, the integral is $w/2$: the sine of an integer multiple of $2\pi$ removes the oscillating boundary term. Choosing an irrelevant overall phase so $A$ is positive gives

$$\phi_n(x)=\sqrt{\frac{2}{w}}\sin\!\left(\frac{n\pi x}{w}\right).$$

A node is a position where this amplitude, and therefore its density, vanishes. There are $n-1$ interior nodes at $x=jw/n$ for integers $j=1,\ldots,n-1$. The ground-state density peaks at the center; the first excited state's density vanishes there. This is a property of a particular state, not a forbidden spatial point for every electron state in the well.

For a continuous position distribution, the probability of any exact mathematical point is zero even where the density is nonzero. The observable distinction is the probability of a finite measurement window. For the first excited state near its central node, let $u=x-w/2$ and use $\sin(2\pi x/w)\approx-2\pi u/w$. Integrating the resulting density over $|u|<\delta$ gives probability approximately $16\pi^2(\delta/w)^3/3$ for $\delta\ll w$. A window centered on a node is therefore suppressed cubically with its half-width, rather than linearly as at a nonzero-density point.

### A 5 nm teaching well

For the vacuum electron mass, $\hbar^2/(2m_e)=0.0380998$ eV·nm$^2$. A hard-wall width $w=5$ nm gives $E_1=15.0412$ meV, $E_2=60.1648$ meV, and $E_3=135.371$ meV. Here one millielectronvolt, meV, is $10^{-3}$ eV. The first excitation energy is $E_2-E_1=45.1236$ meV. Halving the width multiplies every energy and every level spacing by four because the spectrum scales as $w^{-2}$.

In a semiconductor envelope model, an appropriate effective mass may replace $m_e$, giving an additional inverse-mass scaling. That replacement assumes a band-based effective Hamiltonian; it is not justified by changing a symbol alone. Finite barriers permit penetration and generally lower bound-state energies relative to the corresponding infinite-wall model. A thermal comparison also requires occupation statistics and chemical potential, rather than a bare assertion that a level spacing is “large.”

Figure 2 separates state shape from the subsequent periodic-lattice calculation. Its upper panel uses a dimensionless density $w|\phi_n|^2$, so the curves can be compared without confusing amplitude units with probability. The lower panel will test which energies support propagating Bloch states.

## 3. A lattice changes the potential, not just the box size [L5 09:42](https://www.youtube.com/watch?v=43MW3cUsvH0&t=582s)

A crystalline solid has a repeating arrangement of atomic cores. In a simplified valence-electron model, a core includes a nucleus and tightly bound electrons, leaving an effective positive charge attracting the remaining electron. The potential energy near an unscreened positive core varies as a negative constant divided by separation. A real crystal also contains the other electrons, screening, and quantum core structure. Summing unscreened Coulomb wells without charge neutrality is not a complete quantitative crystal Hamiltonian.

The useful structure for this module is periodicity: write $U(x+d)=U(x)$ for lattice period $d>0$. Ignore defects and lattice vibrations, use constant mass, and treat one electron in an effective static potential. The Kronig–Penney model replaces the complicated periodic profile by alternating rectangular segments, retaining the spatial repetition while making the differential equation solvable within each segment. Its band structure illustrates a mechanism; it does not reproduce every feature of silicon or another real crystal.

[Kronig and Penney's original 1931 paper](https://doi.org/10.1098/rspa.1931.0019) explicitly develops this simplified periodic problem. A useful modern extension is the [derivation of tight-binding behavior from the exact periodic square-well solution](https://pmc.ncbi.nlm.nih.gov/articles/PMC5719031/): it shows how a familiar approximate lattice model can emerge from a specified continuum potential. This provides a productive check on intuition—isolated atomic-like levels can broaden into narrow bands when neighboring cells communicate.

## 4. Translation symmetry reduces the problem to one cell [L5 25:33](https://www.youtube.com/watch?v=43MW3cUsvH0&t=1533s)

Define the translation operator by $(\hat T_d\phi)(x)=\phi(x+d)$. For a periodic potential, translating by one cell commutes with the Hamiltonian. One may choose energy eigenstates that are also translation eigenstates, including a suitable choice within degenerate energy subspaces. Translation preserves norm, so its eigenvalues for propagating bulk states have modulus one. Write that eigenvalue as $e^{ikd}$ with real Bloch wave number $k$.

The resulting Bloch condition and equivalent factorization are

$$\phi_k(x+d)=e^{ikd}\phi_k(x),\qquad \phi_k(x)=e^{ikx}u_k(x),\qquad u_k(x+d)=u_k(x).$$

To verify the factorization, define $u_k=e^{-ikx}\phi_k$ and substitute the translation condition; the factors $e^{-ikd}$ and $e^{ikd}$ cancel. Conversely, a periodic $u_k$ directly implies the translation condition. Differentiating with respect to $x$ gives the same phase relation for $\phi_k'$, assuming the differentiability required by the Hamiltonian.

The amplitude need not itself be periodic: it acquires a phase from cell to cell. Its probability density is periodic for a single Bloch eigenstate because $|e^{ikd}|=1$. A superposition of different Bloch states can have a density that is not cell-periodic. This distinction prevents a symmetry property of a chosen eigenbasis from becoming an unjustified statement about every possible state.

The quantity $\hbar k$ is crystal momentum, or quasimomentum, defined modulo reciprocal-lattice vectors. It is not generally the eigenvalue of the ordinary differential momentum operator. Applying that operator to $e^{ikx}u_k$ also differentiates $u_k$. The local wave numbers inside constant-potential segments will be called $\alpha$ and $\beta$; equating either of them with $k$ would discard the very periodic modulation being modeled.

## 5. Four matching conditions become a transfer matrix [L6 05:21](https://www.youtube.com/watch?v=Gk017lsvVdI&t=321s)

Use a cell with a well of width $a>0$ and potential zero, followed by a barrier of width $b>0$ and potential $U_0>0$, with $d=a+b$. This origin choice is a translation of the lecture's cell from $-b$ to $a$ and gives the same spectrum. Define $\alpha^2=2mE/\hbar^2$ and $\beta^2=2m(E-U_0)/\hbar^2$. For energies above the barrier both wave numbers are real; below it, $\beta=i\kappa$ with $\kappa=\sqrt{2m(U_0-E)}/\hbar$ real and positive.

In the well, $\phi=A\sin\alpha x+B\cos\alpha x$. In a barrier-local coordinate, the analogous solution has two more coefficients. Continuity of the amplitude and derivative at their interface supplies two conditions. Bloch matching of amplitude and derivative across the entire cell supplies two more. The resulting homogeneous linear system has a nonzero solution only when its coefficient determinant vanishes. Normalization subsequently fixes an overall amplitude; matching alone cannot fix the absolute scale of a homogeneous wave equation.

A two-component state packages the same calculation more transparently. Let $\mathbf y=(\phi,\phi')^{\mathsf T}$, where the superscript denotes transpose. Over a constant-potential segment of width $s$, with local wave number $q_s$, direct differentiation of the sinusoidal solution gives $\mathbf y(x+s)=P(q_s,s)\mathbf y(x)$, where

$$P(q_s,s)=\begin{pmatrix}\cos(q_ss)&\sin(q_ss)/q_s\\-q_s\sin(q_ss)&\cos(q_ss)\end{pmatrix}.$$

The off-diagonal entries have dimensions length and inverse length, respectively, as required because the second component is a spatial derivative. At $q_s=0$, take the limit $\sin(q_ss)/q_s\to s$. The segment matrix becomes $\begin{pmatrix}1&s\\0&1\end{pmatrix}$ rather than a numerical division by zero. The cell matrix is $M(E)=P(\beta,b)P(\alpha,a)$. Each segment has determinant one because $\cos^2z+\sin^2z=1$, so $\det M=1$.

Bloch matching asks for an eigenvector of $M$ with eigenvalue $z=e^{ikd}$. Its characteristic equation is $z^2-(\operatorname{tr}M)z+1=0$. Divide by $z$ and use $z+z^{-1}=2\cos(kd)$. Defining $F(E)=\operatorname{tr}M(E)/2$, we obtain the scalar dispersion constraint

$$F(E)=\cos(kd).$$

The hinge is not a mysterious determinant simplification: current-conserving propagation makes the transfer matrix unimodular, and translation symmetry fixes its eigenvalue. Multiplying the two segment matrices explicitly gives, when both wave numbers are nonzero,

$$F(E)=\cos(\alpha a)\cos(\beta b)-\frac{\alpha^2+\beta^2}{2\alpha\beta}\sin(\alpha a)\sin(\beta b).$$

For $0<E<U_0$, substituting $\beta=i\kappa$ yields $F=\cos(\alpha a)\cosh(\kappa b)+(\kappa^2-\alpha^2)\sin(\alpha a)\sinh(\kappa b)/(2\alpha\kappa)$. A below-barrier segment therefore has evanescent local solutions, but an entire repeated structure can still support propagating Bloch states through coherent tunneling between wells. The [TU Graz teaching calculation](https://lampz.tugraz.at/~hadley/ss1/KronigPenney/KronigPenney.php) provides an independently inspectable periodic-cell formulation. Here the transfer calculation, its units, and its limiting values are developed explicitly.

## 6. Allowed bands are a real-wave-number condition [L7 06:51](https://www.youtube.com/watch?v=n0O6-6KZ2ao&t=411s)

For a propagating bulk state, $k$ is real, so $-1\le\cos(kd)\le1$. Therefore the allowed energies satisfy $|F(E)|\le1$. Energies with $|F(E)|>1$ have no real Bloch wave number and lie in a band gap of this infinite perfect periodic model. The boundaries $F=+1$ and $F=-1$ correspond to cell phases zero and $\pi$, respectively.

A gap does not mean that the local Schrödinger equation has no mathematical solution at that energy. Complex $k$ gives solutions growing in one direction and decaying in the other. They are excluded as extended bulk eigenstates over the entire infinite crystal, but decaying solutions are essential at interfaces and in tunneling calculations. Defects and surfaces may also support states in a bulk gap. The qualification “no propagating bulk state in the ideal periodic model” is the useful physical statement.

### Bands below the barrier are still bands

The retained calculation takes $a=1$ nm, $b=0.5$ nm, $U_0=1$ eV, and $m=m_e$. Its first allowed band extends from 0.172550646 to 0.209901573 eV, a width of 37.3509 meV. The next extends from 0.630383132 to 0.824371532 eV. Both lie below the local barrier height. The finite tunneling connection has broadened isolated-well levels into nonzero-width bands.

An independent finite-difference Hamiltonian with the same periodic or antiperiodic cell phase checks the first two edges. At 150 grid points their numerical errors are about 37.7 and 34.4 microelectronvolts. At 300 points the errors fall to about 9.43 and 8.59 microelectronvolts. The roughly fourfold reduction supports second-order spatial discretization convergence. It is stronger evidence than evaluating the same closed formula twice.

![Normalized hard-wall densities for three states, and the computed periodic-cell half-trace with an allowed interval between minus one and one](../assets/confinement-bands.svg)

Figure 2. The upper panel displays state-dependent nodes. The lower panel shows computed F(E) for a 1 nm well, 0.5 nm barrier and 1 eV barrier height; portions inside the shaded horizontal strip correspond to allowed bands. This scalar teaching potential is not a fitted semiconductor band structure.

A uniform potential is a useful limiting check. Set $U_0=0$, so $\beta=\alpha$. The addition formula reduces $F$ to $\cos[\alpha(a+b)]$. There are no forbidden energy intervals in the positive free-particle spectrum. Folding that free dispersion into a Brillouin zone can make several plotted branches, but folding by itself does not create a physical gap. A nonzero periodic potential mixes components and can open gaps.

## 7. Reciprocal equivalence and finite-crystal counting [L7 17:02](https://www.youtube.com/watch?v=n0O6-6KZ2ao&t=1022s)

Define the one-dimensional reciprocal-lattice vector $G=2\pi/d$. The Bloch translation eigenvalue is unchanged by $k\to k+G$ because $e^{iGd}=1$. Choose one interval of length $G$, commonly $-\pi/d\le k<\pi/d$, as the first Brillouin zone. Distinct energy bands at the same reduced $k$ still exist; a Brillouin zone is a domain for the wave-number label, not a restriction to one energy band.

The same physical Bloch wave can be relabeled using $k+G$ if its periodic factor is simultaneously changed to $u_{k+G}(x)=e^{-iGx}u_k(x)$. Keeping the periodic factor fixed while changing $k$ would generally change the wave function. The equality of translation eigenvalues alone does not say that every state with the same cell phase is identical. The band index and the appropriate periodic factor also matter.

For a large but finite crystal, impose periodic boundary conditions over $N$ cells: $\phi(x+Nd)=\phi(x)$. Repeated Bloch translation then gives $e^{ikNd}=1$, so

$$k_j=\frac{2\pi j}{Nd},\qquad \Delta k=\frac{2\pi}{Nd}.$$

One Brillouin zone contains exactly $N$ distinct values under a consistent non-double-counting endpoint convention. Each band supplies $N$ orbital states, or $2N$ when a twofold spin degeneracy is included. As $N$ grows, the spacing tends to zero and the band is treated as continuous. Periodic boundaries model bulk counting; they are not literal physical boundary conditions for a finite transistor attached to reservoirs.

For $N=100$ cells of period 1.5 nm, crystal length is 150 nm and $\Delta k=0.0418879$ nm$^{-1}$. A nonmagnetic time-reversal-symmetric one-dimensional band generally has equal energies at $k$ and $-k$. Away from special points this gives paired directions. The claim of “two k values per energy” needs that band structure and qualification; zone boundaries, extrema, degeneracies, and multiple bands can change how a particular energy is counted.

## 8. Reproduce the spectrum and test its assumptions

[The confinement laboratory](../scripts/confinement_lab.py) has explicit fixed inputs: SI constants, the 5 nm hard-wall example, and the 1/0.5 nm periodic-cell potential. It computes transfer-matrix edges, checks unit determinant, compares the first band edges with a separately discretized Hamiltonian at two grid resolutions, verifies probability normalization, and writes [numeric results](../confinement-checks.json) plus Figure 2. It performs no network calls and modifies only its declared course artifacts. Assertions reject a non-real half-trace, failed determinant conservation, bad normalization, or a nonconvergent edge check.

The laboratory tests one electron with constant mass in a one-dimensional static periodic potential. It does not model scattering, self-consistent charge, many-body correlations, or real crystal chemistry. Numerically exact solution of an idealized model is not empirical validation of a device. The next stage uses band curvature to define an effective mass, then counts states in different dimensions.

## Exercises with worked solutions

**1. Determine the center-window probability for the first two well states.**

Let the half-width be $\delta=0.01w$. For the ground state, density near the center is approximately $2/w$, giving probability $4\delta/w\approx0.04$. For $n=2$, the node expansion gives $16\pi^2(0.01)^3/3\approx0.00005264$. The pointwise density difference therefore produces an experimentally meaningful difference in finite-window probabilities. These are leading small-window approximations; direct integration supplies higher-order corrections.

**2. Why does a hard-wall well have n = 1, 2, … rather than all signed integers?**

Zero gives the zero function, which cannot represent a normalized state. Negative $n$ changes $\sin(n\pi x/w)$ to its negative, an overall phase representing the same pure state. There is one orbital eigenfunction per positive integer in this one-dimensional hard-wall spectrum. A periodic box instead permits independent traveling waves of both signs, so its counting must not be transplanted unchanged.

**3. Prove the free-potential limit of the cell constraint.**

If $U_0=0$, the two local wave numbers coincide. The coefficient $(\alpha^2+\beta^2)/(2\alpha\beta)$ becomes one, and $F=\cos\alpha a\cos\alpha b-\sin\alpha a\sin\alpha b=\cos\alpha(a+b)$. Therefore $|F|\le1$ for every positive energy. A plot that still reports forbidden positive-energy intervals in this limit has a numerical classification or formula error.

**4. Does a below-barrier energy imply localization in one cell?**

No. An isolated finite well may have bound states, but an infinite periodic array permits coherent tunneling between cells. The exact first band of the teaching example lies entirely below its 1 eV barrier, yet has a finite width. Bulk Bloch eigenstates extend across the lattice. Localized wave packets can be constructed from their superpositions; localization is a separate state-preparation or disorder question.

**5. Count states without duplicating the Brillouin-zone endpoints.**

For $N$ even, take integers $j=-N/2,\ldots,N/2-1$. There are $N$ entries and their wave numbers span $[-\pi/d,\pi/d)$. Including both endpoint labels would count the same cell phase twice. Multiplying by two for spin gives $2N$ states in one orbital band, provided spin degeneracy actually holds.

**6. How fast does the first band narrow as the barrier thickens?**

Keep the teaching cell of Section 6: well width $a=1$ nm, barrier height $U_0=1$ eV and mass $m_e$. Increase only the barrier width $b$. Find the first band edges as the roots of $F(E)=+1$ and $F(E)=-1$, using the below-barrier form of $F$ from Section 5. The results are a width of 37.35 meV for $b=0.5$ nm, 3.724 meV for $b=1.0$ nm and 0.3718 meV for $b=1.5$ nm. Each additional 0.5 nm of barrier reduces the width by a factor of about 10.0 (10.03 and 10.02 for the two steps).

To explain the factor, solve one isolated finite well of the same width and height. Its even ground state satisfies $\alpha\tan(\alpha a/2)=\kappa$, which gives $E_0=0.19076$ eV and $\kappa=4.609$ nm$^{-1}$ inside the barrier. The bound-state tail outside the well decays as $e^{-\kappa x}$, so its overlap with the neighboring well changes by $e^{-\kappa\Delta b}$ when the barrier grows by $\Delta b$. For $\Delta b=0.5$ nm this factor is $e^{-2.30}=0.0998$, the reciprocal of the computed width ratio. The band at $b=1.5$ nm runs from 0.19057 to 0.19095 eV and contains $E_0$. The bands therefore form around the isolated-well level, with a width set by tunneling between neighbors.

The design consequence is direct. A superlattice intended to carry current along the stacking direction needs thin barriers, because band width limits the range of group velocities. A stack intended to keep wells electronically independent needs thick barriers, because a 0.37 meV band is much narrower than $k_BT\approx25.9$ meV at 300 K, and disorder of that size can localize the states. The exponential rule is the leading tight-binding behavior of this model. It assumes the energy stays well below $U_0$, and it ignores the band-structure and interface details of real heterostructures.

Coverage: all substantive L4–7 topics, including finite-well motivation, atomic-core idealization, Bloch matching and finite-crystal counting. Infinite-wall signed-state counting, ordinary momentum versus crystal momentum, and below-barrier band qualifications are explicit teaching repairs. Review is caption-based self-review, without audiovisual slide verification. [Source ledger](../source-map.html) · [Markdown mirror](module-04-07.md)
