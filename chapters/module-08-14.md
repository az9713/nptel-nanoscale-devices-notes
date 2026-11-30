LECTURES 08–14 · BANDS, EFFECTIVE MASS, DENSITY OF STATES

# Effective mass and counting electronic states

Band curvature controls acceleration. The dimension of the available wave-vector space controls how state capacity grows with energy.

The source sequence runs from [L8: Bands, Effective Mass, DOS](https://www.youtube.com/watch?v=bO4zo0GyEio) and [L9: Effective Mass, DOS](https://www.youtube.com/watch?v=Osyk52NUiBQ) through [L10](https://www.youtube.com/watch?v=x31T5Y2ukkg), [L11](https://www.youtube.com/watch?v=q6WqANTfRm8), [L12](https://www.youtube.com/watch?v=dU6j6UmC8N8), [L13](https://www.youtube.com/watch?v=GKPsoXx_ZEw), and [L14](https://www.youtube.com/watch?v=puiRvNvWXsM) on density of states and the introduction of Fermi statistics. All seven official caption texts were read sequentially. Repeated introductory material is combined; the assumptions and counting corrections are developed explicitly.

## Does a larger density of states make a better channel?

Suppose two semiconductor channel designs have the same subband threshold but different band curvature, and one is confined into a wire while the other permits motion in a plane. A large state density near the threshold sounds attractive for carrying current. But the same band shape also determines velocity, and state capacity does not specify how strongly the contacts inject or extract electrons.

We will keep the spectrum, occupations, and transmission separate. The spectrum gives an effective mass and a density of states. Occupations determine charge. Current additionally needs directional motion and coupling to the reservoirs. This distinction keeps a divergent one-dimensional state density from becoming a fictitious infinite current.

## 1. Reduced and extended zones encode the same spectrum [L8 01:58](https://www.youtube.com/watch?v=bO4zo0GyEio&t=118s)

For lattice period $d$, reciprocal translation by $G=2\pi/d$ preserves the Bloch translation phase. In a reduced-zone representation, wave number $k$ is restricted to one interval of length $G$, while a band index distinguishes several energies at that same $k$. In an extended-zone representation, branches are displayed across successive reciprocal intervals. Moving a branch on the page changes its representation, not the physical state count.

A Brillouin zone is defined geometrically in reciprocal space. It is not generally synonymous with one energy band. In the simple one-dimensional extended-zone construction it is convenient to draw successive branches in successive intervals, but in the reduced representation every band has states in the same first zone. In two or three dimensions, zone boundaries are reciprocal-space planes rather than a universal statement about the slope of every energy branch.

For a nondegenerate, time-reversal-symmetric one-dimensional band, symmetry often makes the group velocity vanish at the zone center and boundary. Degenerate crossings, extra dimensions, and symmetry breaking require care. Likewise, a high-energy branch of a weak periodic potential can approach a free-particle dispersion away from gaps, but neither representation removes scattering, contacts, or confinement from a real device.

For an intrinsic semiconductor at zero temperature, the valence band is filled and the conduction band above its gap is empty. At finite temperature or under doping, occupation changes; the names still identify the relevant band structure. Metallic conduction can arise from a partially filled band as well as overlapping bands. A metal need not have allowed states at every conceivable energy—what matters for low-energy conduction is the spectrum and occupation near its chemical potential.

## 2. A localized electron is described by a wave packet [L8 14:55](https://www.youtube.com/watch?v=bO4zo0GyEio&t=895s)

A Bloch eigenstate extends through the ideal periodic crystal. To describe a localized electron within one band, form a superposition of nearby Bloch wave numbers. That superposition is a wave packet. It is still one wave function representing one pure state; it is not necessary to give an electron several separate simultaneous pure states. Its wave-number width supports spatial localization, and its band energies supply the relative phase evolution.

For a packet narrowly centered at $k_0$, expand $E(k)\approx E(k_0)+(k-k_0)E'(k_0)$. In the phase $kx-E(k)t/\hbar$, the part linear in $k-k_0$ is $(k-k_0)[x-E'(k_0)t/\hbar]$. The envelope therefore translates at group velocity

$$v_g(k_0)=\frac{1}{\hbar}\frac{dE}{dk}(k_0).$$

Quadratic and higher terms distort or spread the packet. The linear approximation describes its central velocity while its occupied wave-number range remains narrow enough for that expansion. The momentum-position uncertainty relation for ordinary canonical variables is $\Delta x\,\Delta p\ge\hbar/2$, using standard deviations. Crystal momentum and position on a periodic domain require the appropriate local packet interpretation. An energy-time relation is not an identical position-momentum operator statement and does not imply that knowing the clock time destroys a system's energy eigenstate.

This repairs an overly literal reading of the introductory uncertainty discussion. Stationary eigenstates remain useful in transport and can carry flux in an open scattering model. Wave packets provide one physically transparent route to semiclassical dynamics; they are not a claim that fixed-energy states become mathematically invalid whenever a device is measured.

## 3. Curvature gives the force-to-acceleration response [L8 23:05](https://www.youtube.com/watch?v=bO4zo0GyEio&t=1385s)

In the elementary single-band semiclassical approximation, a slowly varying external force $F$ changes crystal momentum according to $\hbar\dot k=F$. For an electron in an electric field $\mathcal E$ along $x$, $F=-q\mathcal E$, where $q$ is the positive charge magnitude. Differentiate the group velocity along the packet trajectory:

$$\dot v_g=\frac{1}{\hbar}\frac{d^2E}{dk^2}\dot k=\frac{1}{\hbar^2}\frac{d^2E}{dk^2}F.$$

Define the inverse curvature mass by $1/m^*(k)=E''(k)/\hbar^2$. Where that inverse is nonzero, $F=m^*(k)\dot v_g$ has the form of Newton's equation. The band calculation contains the periodic lattice's influence; the effective mass parametrizes a particular local dynamical response. It is not a change of the electron's vacuum rest mass.

Near a minimum at $k_c$, use a second-order Taylor expansion: $E(k)\approx E_c+\hbar^2(k-k_c)^2/(2m^*)$ with positive constant mass. A shallower energy parabola has smaller second derivative and larger effective mass, so it accelerates less under the same force. The derivative $E'$ is slope and determines velocity; the second derivative $E''$ is the relevant curvature and determines inverse mass. A zero slope at a band minimum does not mean zero curvature.

The same relation remains meaningful locally for a nonparabolic band, but the mass varies with wave number. A constant-mass approximation becomes inaccurate over a wide energy range; that does not automatically invalidate the more general equations $v_g=E'/\hbar$ and $\hbar\dot k=F$. At an inflection point $E''=0$, the inverse mass is zero and the corresponding scalar mass diverges. Using inverse mass avoids mistaking this coordinate singularity for an infinite force.

### One band with positive and negative curvature

Take the teaching dispersion $E(k)=E_c+2t_0[1-\cos(kd)]$, with positive hopping energy $t_0=0.1$ eV and period $d=0.5$ nm. Its velocity is $2t_0d\sin(kd)/\hbar$ after consistent energy and length conversion. Its curvature is $2t_0d^2\cos(kd)$. At the minimum, the mass is $1.52399m_e$. At $kd=\pi/2$, velocity reaches $1.51927\times10^5$ m/s while curvature and instantaneous acceleration under the specified force vanish. Near $kd=\pi$, curvature is negative and the electron's acceleration opposes the force.

The ordinary charge is still negative; there is no negative rest-mass particle. The response includes momentum exchange with the periodic lattice through the band structure. An almost filled valence band can equivalently describe missing electrons as positively charged holes with a positive curvature mass near the valence maximum. A completely filled symmetric band has cancelling velocities and no net semiclassical current.

In several dimensions, define the inverse-mass tensor by $(m^{-1})_{ij}=\hbar^{-2}\partial^2E/(\partial k_i\partial k_j)$. Different directions can therefore have different responses. A single scalar mass used for conductivity need not equal a density-of-states mass. The [nextnano charge-density model documentation](https://www.nextnano.com/docu/nextnanoplus/latest/reference/models/electrostatics/charge_densities.html) makes this distinction operational through dimensional and anisotropic density-of-states masses.

The elementary equations assume an isolated band, slowly varying perturbations, and negligible interband transitions and omitted geometric corrections. [Sundaram and Niu's wave-packet analysis](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.59.14915) demonstrates that Berry-phase terms add further contributions in more general band dynamics. Effective mass is a useful controlled reduction, not an instruction to ignore quantum mechanics in every subsequent device calculation.

## 4. State capacity is not occupation or transmission [L10 03:19](https://www.youtube.com/watch?v=x31T5Y2ukkg&t=199s) · [L11 08:36](https://www.youtube.com/watch?v=q6WqANTfRm8&t=516s)

Let $D_D(E)$ denote density of states per unit energy and per unit extent in $D$ freely propagating spatial dimensions. In three dimensions the extent is volume, in two it is area, and in one it is length. Its SI units are J$^{-1}$m$^{-D}$. A small interval $dE$ contains approximately $D_D(E)dE$ states per unit extent. A total density of states for a finite object instead has units J$^{-1}$ without this geometric normalization.

The dimensional label describes low-energy motion, not whether a material literally occupies zero thickness. A quantum well confines one direction while allowing two-dimensional motion in its plane. A wire confines two directions while allowing one-dimensional motion. A dot confines all three directions. Whether a dimension is effectively frozen depends on subband separations and occupied energies, not a universal nanometer cutoff.

A state may be empty or occupied. At equilibrium, carrier density per unit extent is $n_D=\int D_D(E)f(E)\,dE$, with occupation probability $f$ between zero and one per complete fermionic single-particle state. Neither $D_D$ alone nor $f$ alone determines this density. A reservoir's Fermi level specifies its occupation probabilities, but its actual particle density also needs its spectrum.

Under source-drain bias, the channel generally has an occupation set by both reservoirs, their coupling and scattering. It need not have one equilibrium Fermi function. States far below both chemical potentials can contribute substantial charge while their directional current contributions cancel. Equilibrium means zero net transport in this setting, not that every electron has stopped moving.

Conversely, a gap in an isolated infinite-crystal density of propagating states does not prove absolute zero current through every finite channel. Evanescent tunneling, contact-induced spectral broadening, inelastic channels and sufficiently large bias can change the conclusion. A state-counting argument must be combined with a specified transmission model before asserting an insulating I–V characteristic.

## 5. Count wave-vector cells before changing variables [L10 19:15](https://www.youtube.com/watch?v=x31T5Y2ukkg&t=1155s) · [L12 02:47](https://www.youtube.com/watch?v=dU6j6UmC8N8&t=167s)

Use an isotropic parabolic band with minimum $E_c$, positive effective mass $m^*$, and energy excess $\epsilon=E-E_c=\hbar^2k^2/(2m^*)\ge0$. Here $k$ is the magnitude of the wave-vector displacement from that minimum. Let $g=g_sg_v$ be total degeneracy: $g_s$ counts equivalent spin states and $g_v$ counts equivalent valleys, or symmetry-related band minima. Set $g_s=2$ and $g_v=1$ unless stated otherwise.

With periodic boundaries on a rectangular region of lengths $L_i$, the permitted components are $k_i=2\pi n_i/L_i$ for signed integers $n_i$. If its $D$-dimensional extent is $\mathcal V_D=\prod_iL_i$, one orbital state occupies wave-vector-space cell volume $(2\pi)^D/\mathcal V_D$. Both propagation directions are genuinely separate states in this traveling-wave convention.

For three dimensions, the number of states inside a radius-$k$ sphere is the sphere volume divided by that cell volume, multiplied by degeneracy. Divide by real-space volume and differentiate with respect to energy:

$$\frac{N_3(E)}{\mathcal V_3}=\frac{gk^3}{6\pi^2},\qquad D_3(E)=\frac{gk^2}{2\pi^2}\frac{dk}{dE}.$$

Because $dE/dk=\hbar^2k/m^*$, we have $dk/dE=m^*/(\hbar^2k)$. Substitution gives $D_3=gm^*k/(2\pi^2\hbar^2)$. Replace $k$ by $\sqrt{2m^*\epsilon}/\hbar$ to obtain the square-root energy dependence. Each factor has a physical origin: sphere geometry, reciprocal-cell volume, degeneracy and the conversion from wave number to energy.

The lecture instead develops hard-wall standing waves with component spacing $\pi/L_i$. In that convention count only the positive octant and then include spin. The octant contributes $1/8$, and spin contributes two. The final L12 correction supplies precisely these factors; an intermediate full-sphere calculation in L10 should not be used as the final expression. Counting a full sphere with hard-wall spacing without removing sign duplicates gives an erroneous multiplicity.

The two boundary conventions give the same leading bulk density: $[4\pi k^3/3]/(2\pi)^3$ equals the positive-octant count $[4\pi k^3/(3\cdot8)]/\pi^3$. Finite systems differ by surface and discrete-level corrections. This agreement is an independent counting check, not permission to mix the conventions partway through a calculation.

## 6. Derive the three continuum densities [L12 20:09](https://www.youtube.com/watch?v=dU6j6UmC8N8&t=1209s) · [L13 04:58](https://www.youtube.com/watch?v=GKPsoXx_ZEw&t=298s)

In two dimensions, states with magnitude below $k$ fill a disk of area $\pi k^2$. Thus $N_2/\mathcal V_2=gk^2/(4\pi)$. Differentiating gives $D_2=gk(dk/dE)/(2\pi)=gm^*/(2\pi\hbar^2)$. The extra radius from disk geometry exactly cancels the inverse radius in $dk/dE$. This cancellation, rather than dimensionality alone, makes the density constant for a parabolic two-dimensional band.

In one dimension, states with magnitude below $k$ fill the interval $[-k,k]$ of length $2k$. Hence $N_1/L=gk/\pi$. Differentiation gives $D_1=(g/\pi)dk/dE=(g/\pi\hbar)\sqrt{m^*/(2\epsilon)}$. The interval's two ends must both be counted. This is where it is particularly easy to remove a direction twice while converting from standing waves to traveling waves.

For one isotropic parabolic threshold, the results for $\epsilon>0$ are:

DimensionDensity per energy and dimensional extentCumulative states per extent
3D$\displaystyle D_3=\frac{g}{4\pi^2}\left(\frac{2m^*}{\hbar^2}\right)^{3/2}\sqrt\epsilon$$\displaystyle \frac{g}{6\pi^2}\left(\frac{2m^*\epsilon}{\hbar^2}\right)^{3/2}$
2D$\displaystyle D_2=\frac{gm^*}{2\pi\hbar^2}$$\displaystyle \frac{gm^*\epsilon}{2\pi\hbar^2}$
1D$\displaystyle D_1=\frac{g}{\pi\hbar}\sqrt{\frac{m^*}{2\epsilon}}$$\displaystyle \frac{g}{\pi\hbar}\sqrt{2m^*\epsilon}$

All entries vanish below the threshold in this ideal band model. With $g=2$, the two-dimensional result is $m^*/(\pi\hbar^2)$. The one-dimensional prefactor transcribed at the end of L13 corresponds to the per-spin result, whereas the three- and two-dimensional derivations include both spins. Here $g$ is explicit throughout. The retained exact finite-box count tests the integrated normalization rather than inheriting a possible convention mismatch from a caption.

The units of the three densities differ, so comparing their raw numerical heights is meaningless without a device geometry and consistent normalization. Figure 3 compares dimensionless shapes, each divided by its own value at a chosen positive reference energy. Its one-dimensional curve rises at threshold, the two-dimensional curve remains flat, and the three-dimensional curve rises with energy. These are properties of the assumed dispersion; for example, a linear two-dimensional dispersion does not have this constant parabolic-band density.

## 7. Subbands and threshold singularities are counted by integrals [L14 10:11](https://www.youtube.com/watch?v=puiRvNvWXsM&t=611s)

Confinement produces several transverse levels $E_j$, indexed by integer $j$. Each level supplies a subband for motion in the remaining free directions. A two-dimensional electron gas therefore has a sum of step contributions, $D_2(E)=\sum_j g_jm_j^*\Theta(E-E_j)/(2\pi\hbar^2)$, where the step function $\Theta$ is zero below its argument's zero and one above it. A wire has a sum of inverse-square-root onsets, one at each transverse threshold. The value assigned to a step at one exact energy does not affect an ordinary continuum integral.

The threshold energy must be subtracted before using a power law. Write $E_c+\hbar^2|\mathbf k-\mathbf k_c|^2/(2m^*)$ near a conduction minimum and $E_v-\hbar^2|\mathbf k-\mathbf k_v|^2/(2m_h^*)$ near a valence maximum, with positive hole mass $m_h^*$. A dispersion reference is not optional: replacing $E-E_c$ by an absolute energy can make a state density depend on the arbitrary zero of potential.

The square-root density in 3D tends to zero at the band edge. This says the number of states per volume in a shrinking energy interval tends to zero as the interval width to the power $3/2$. It does not prove that no eigenstate exists at the exact band minimum of a finite periodic crystal. A single state carries vanishing weight per macroscopic volume, and the continuum approximation smooths the discrete spectrum.

Similarly, the one-dimensional density diverges as $\epsilon^{-1/2}$, but its integral from zero to a small $\delta E$ is proportional to $\sqrt{\delta E}$ and tends to zero. There are not infinitely many states concentrated at the exact threshold, and the density alone does not show that most electrons occupy it. Occupation, finite length, contact broadening and scattering determine the physical energy distribution. This integral is the decisive repair to the overly literal band-edge interpretation in the introductory lecture.

### A finite energy bin has finite capacity

For a wire subband with $m^*=0.2m_e$, $g=2$, and length 100 nm, the continuum count from threshold to 0.1 eV is 46.1247 states. Direct periodic-box enumeration gives 46 complete spin states. Reducing that energy window by a factor 100 reduces the continuum count by a factor 10, to 4.61247. The divergence of the differential density has produced neither infinite capacity nor a state count independent of resolution.

## 8. A quantum dot has discrete spectral weight [L14 01:57](https://www.youtube.com/watch?v=puiRvNvWXsM&t=117s)

For a finite isolated dot with orbital energies $E_j$ and degeneracies $g_j$, the total density of states is $D_0(E)=\sum_jg_j\delta(E-E_j)$. The Dirac delta distribution has units inverse energy and unit integrated area. Its idealized infinite height is not a physical peak height to compare with a plotted continuum curve. Integrating over an interval that contains one level counts its degeneracy.

Zero-dimensional confinement does not mean the object has zero physical volume. It means the relevant low-energy electron has no free propagation direction within that object. One may divide its total spectrum by a chosen volume for a particular application, but that convention must be stated; the natural dot quantity is states per energy for the entire dot.

Coupling to contacts and finite lifetimes broaden ideal delta peaks. A normalized illustrative Lorentzian replaces $\delta(E-E_j)$ by $(\Gamma/2\pi)/[(E-E_j)^2+(\Gamma/2)^2]$, with positive full width at half maximum $\Gamma$ in energy units; this is the width convention that Module 17–20 uses for contact broadening. Integration over the entire energy axis remains one. This teaching broadening does not include Coulomb charging, additional many-body states or a self-consistent contact calculation; those become important in the course's later quantum-dot transport module.

## 9. The Fermi function turns capacity into equilibrium population [L14 27:33](https://www.youtube.com/watch?v=puiRvNvWXsM&t=1653s)

A fermion has half-integer spin. For identical electrons, the complete single-particle state includes the spatial and spin labels. Pauli exclusion limits occupation of one such state to zero or one. One spatial orbital can hold two electrons when its two spin states are available; those are different complete states, not an exception to exclusion.

At thermal equilibrium, let $\mu$ be the chemical potential, $T>0$ absolute temperature, and $k_B$ Boltzmann's constant. The mean occupation of a single fermionic state is

$$f(E)=\frac{1}{\exp[(E-\mu)/(k_BT)]+1}.$$

Because its only possible occupations are zero and one, the mean occupation equals the probability of being occupied. It lies between zero and one, is one half at $E=\mu$, and tends to a sharp step as temperature approaches zero. This distribution should multiply a density of states that counts the same spin convention. Multiplying a spin-included density by an extra factor of two would double-count again.

For a noninteracting bosonic state in its appropriate equilibrium domain, the corresponding mean occupation is $[\exp((E-\mu)/(k_BT))-1]^{-1}$. Bosons have integer spin and can have several particles in one state. Their mean occupation is therefore not generally a probability and can exceed one. The sign change in the denominator reflects a fundamentally different counting rule; it is not a minor numerical adjustment.

### A sheet-density check before finite-temperature statistics

For one 2D parabolic subband with mass $0.2m_e$ and $g=2$, the density of states is 0.835463 eV$^{-1}$nm$^{-2}$. At zero temperature and $\mu-E_1=0.05$ eV, integrate the constant density up to $\mu$: $n_2=D_2(\mu-E_1)=0.0417731$ nm$^{-2}=4.17731\times10^{12}$ cm$^{-2}$. This is a teaching sheet density, not a measured sample. Finite temperature rounds the occupancy step; higher transverse subbands add further populations if accessible.

The opening design question now has a precise boundary. Larger positive mass increases parabolic-band state density, but also reduces velocity at a fixed energy excess. A wire's threshold singularity increases differential capacity while velocity tends to zero there. Whether a device current improves requires the mode and transmission analysis that follows, plus electrostatics determining the threshold and the occupied energy window.

![Cosine band energy, slope, and inverse mass compared with separately normalized one-, two-, and three-dimensional parabolic densities of states](../assets/mass-dos.svg)

Figure 3. The upper panel separates energy, slope and curvature using a specified cosine band. The lower panel compares only dimensionless DOS shapes; raw 1D, 2D and 3D densities have different physical units and cannot be ranked by their heights. [Reproducible calculation](../scripts/dos_lab.py).

## 10. Exact counts test degeneracy and continuum assumptions

The [state-counting laboratory](../scripts/dos_lab.py) explicitly enumerates all signed integer wave-vector tuples in periodic boxes of length 100 nm per free direction, with mass $0.2m_e$, two spin states and energy window 0.1 eV. It compares exact discrete counts with the independently derived continuum sphere, disk and interval volumes. Counts are 46 versus 46.1247 in 1D, 842 versus 835.463 in 2D, and 12,806 versus 12,845.2 in 3D. The differences are finite-size effects below 0.8%, rather than a fitted correction factor.

The same script calculates the sheet-density and cosine-band examples and generates Figure 3. It accepts no external inputs and writes only declared numeric and figure artifacts. It verifies that exact counts and continuum integrals agree within a stated tolerance for these sufficiently large boxes. Shrinking a box until only a few levels fit invalidates the continuum approximation; the exact discrete spectrum must then replace a smooth power law.

## Exercises with worked solutions

**1. Derive the dependence on effective mass in each dimension.**

At fixed energy excess, $k=\sqrt{2m^*\epsilon}/\hbar$. The cumulative number per extent is proportional to $k^D$, so it scales as $(m^*)^{D/2}\epsilon^{D/2}$. Differentiating with respect to energy leaves the same mass power and changes the energy power to $D/2-1$. Thus the masses enter as $(m^*)^{3/2}$, $m^*$, and $(m^*)^{1/2}$ in 3D, 2D and 1D. The conclusion assumes one isotropic parabolic threshold and fixed degeneracy.

**2. Find the total density for two 2D subbands at zero temperature.**

Let their thresholds be $E_1=0$, $E_2=0.08$ eV, both with the teaching density $D_2=0.835463$ eV$^{-1}$nm$^{-2}$. For $\mu=0.10$ eV, the first contributes $D_2(0.10)$ and the second $D_2(0.02)$. Their sum is $0.1002556$ nm$^{-2}\approx1.00256\times10^{13}$ cm$^{-2}$. The second subband does not contribute over the first 0.08 eV because it has no allowed states below its own threshold.

**3. Explain why a one-dimensional DOS divergence need not yield divergent current.**

For a parabolic branch near threshold, density per energy is proportional to $1/\sqrt\epsilon$, while speed is proportional to $\sqrt\epsilon$. Their product, which enters directional flux with the proper state counting, is finite. Occupation imbalance and transmission remain bounded in the simple one-mode model. This is the same density–velocity cancellation that generated the conductance quantum in Lecture 2.

**4. Distinguish zero group velocity from infinite curvature mass.**

For the cosine band, at $kd=0$ the sine vanishes, so velocity is zero; curvature is $2t_0d^2$, so mass is finite and positive. At $kd=\pi/2$, velocity is maximal, but cosine and curvature vanish, so the inverse mass is zero. Confusing slope with curvature would reverse these conclusions. A plot of inverse mass is well behaved at the inflection point.

**5. Test invariance under a changed energy zero.**

Shift every energy, threshold and chemical potential by the same constant $C$. Then $E-E_j$ and $E-\mu$ are unchanged. Both the density-of-states formulas and the Fermi occupation retain their values, and a change of integration variable leaves particle density unchanged. A formula containing $\sqrt E$ without its specified threshold reference would fail this test when used with an arbitrary energy zero.

**6. Can a Fermi function alone determine a reservoir's electron density?**

No. Two materials may have the same temperature and chemical potential but different band spectra. Their occupation probabilities at a given energy coincide, but the integrals $\int D(E)f(E)dE$ differ. Likewise, a density of states alone determines capacity, not which states are populated. Both objects and compatible normalization are necessary.

Caption-based self-review covers L8–14. Explicit repairs distinguish Bloch state labels, a packet from multiple separate pure states, standard-deviation uncertainty factors, slope from curvature, DOS spin conventions, integrable edge singularities, and capacity from occupation/current. No audiovisual or independent subject-expert review is claimed. [Source ledger](../source-map.html) · [Numeric receipt](../dos-checks.json) · [Markdown mirror](module-08-14.md)
