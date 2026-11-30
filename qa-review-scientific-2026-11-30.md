# Separate scientific review: all 19 chapters (lectures 1–60)

Date: 2026-11-30. Scope statement: Separate AI scientific editorial pass; not human expert certification or formal verification.

## Verdict

Yes, after the localized repairs recorded below. A graduate reader who is new to nanoscale device physics can follow the derivations, solve the 114 exercises from the chapter text and reproduce the laboratory numbers. The review found no blocking scientific defect: no wrong sign, wrong factor of 2 or π, wrong spin or valley factor, wrong limit or wrong central result in the 19 chapters. It found 18 low or medium-low defects in 8 chapters and repaired all 18 in place: one wrong printed number, one wrong rounding, two percentages stated more tightly than their computed values, one unstated approximation, one notation collision, three corrupted TeX thin spaces, one quantity that omitted its integration window, one wrong cross-reference, one lecture attribution, one citation author, one ambiguous limit statement, one unit mix, one unlabelled extension beyond the captions, one claim larger than its numbers and one statement that was correct only at one parameter value. Eleven of the 18 defects were in 9 of the 38 exercises added on 2026-11-30 (repairs 2–10 and 14, each marked "new exercise"); only repair 2 changed a printed value (4.32% to 4.31%), and the other 29 new exercises had no defect. The other 7 defects were in older text: one older exercise (repairs 1 and 17) and chapter body text (repairs 11–13, 15, 16). The reviewer was a different AI agent from the course author, not a human subject expert.

## Scope and evidence

Reviewer arrangement. The reading was split across four parallel instances of the same reviewer model (Opus 5.5), each read-only on the course: chapters L1–14, L15–32, L33–49 and L50–60. Each instance read every paragraph, displayed derivation, exercise and solution of its chapters, the labs that those chapters link and the matching parts of `scripts/exercise_checks.py` and `scripts/scaling_lab.py`. The coordinating instance then rederived or recomputed every reported defect before applying it, and rejected none. No instance edited a file while reading. The project brief was assembled from `HANDOFF.md` (conventions: q>0; spin in 2q/h; normalized F_j with 1/Γ(j+1); I_c=−qJ_N only in module-57-58), `QA.md` and `coverage.md`. No `EDITOR_DOMAIN.md` exists.

Main results rederived independently, by chapter and route:

- lecture-01: 2^(10/1.5)=101.59 and area/length scaling; exponential free-flight survival e^(−L/λ), λ ln2, and additive scattering rates (λ_c=33.3 nm).
- lecture-02: Drude sign chain p=−qτE, J=(−qn)v_d, σ=nq²τ/m (σ=1.0838×10⁴ S/m, R=9226.6 Ω); flux-per-energy dE/h per spin, G₀=77.4809 μS; new Exercise 5 by direct quadrature of f_S−f_D (38.37 nA, 1.3470 μA, saturation 1.3884 μA); new Exercise 6 (λ=22.905 nm, mobility 676.5 cm²/(V·s)).
- lecture-03: delta-potential slope jump (2mg/ħ²)φ(0); bound state κ=mg/ħ², E=−mg²/(2ħ²); probability current (ħk/m)(|A|²−|B|²); new Exercise 6 by λ=1.2264 nm/√(E[eV]).
- module-04-07: Kronig–Penney half-trace and the U₀=0 limit; hard-wall levels 15.0412, 60.1648, 135.371 meV; new Exercise 6 band widths 37.351, 3.7244, 0.37177 meV by a root scan, and 37.351, 3.7245 meV by a 600-point complex Bloch-phase finite-difference Hamiltonian (independent of the KP formula).
- module-08-14: 3D, 2D and 1D DOS prefactors; brute-force lattice counts 46, 842 and 12,806; D₂=0.835463 eV⁻¹nm⁻²; cosine-band m*=1.52399 mₑ.
- module-15-16: all 30 microstates of the six-orbital example by enumeration; grand-canonical fit μ=4.9505 eV, k_BT=1.69806 eV; 2k_BT ln9 width; author-corrected Exercise 6 errors 1.21, 0.87, 0.56 k_BT confirmed.
- module-17-20: stationary mixture and series rate (38.4522 nA); Lorentzian normalization, FWHM Γ, lifetime ħ/Γ=0.506317 ps; peak transmission 0.710059; full-axis electron count 1.27821 by analytic tail integral.
- module-21-23: angular averages 2v/π and v/2; M=hvD/(4L) in 1D, 2D, 3D; 20 nm channel thresholds and 309.92 μS.
- module-24-27: two-stream T=λ/(λ+L), diffusion coefficient v_x⁺λ/2; recombination exercise via coth 1 − csch 1 = tanh ½; extraction exercise 32.27 Ω/nm and λ=100 nm.
- module-28-32: 300 K running example with mpmath polylog (η=−0.5296, G=3.3983 mS); power-law mean free path Γ(r+3/2)/Γ(3/2); new Exercise 5 μ_bal symbolic derivation and 131.04 cm²/(V·s); new Exercise 6 hard-wall pair count 13.
- module-33-34: hard-wall wire thresholds; G/G₀=0.87414 and 2.43336 by summed Fermi factors and by kernel quadrature; delta-filter drain heat fraction (E₀−μ_D)/(μ_S−μ_D).
- module-35-37: barrier current identical to module-44-49's qW N₂D v₀ F_{1/2}/2 by algebra; exact versus nondegenerate currents by quadrature (26.132 against 27.316 μA at 0.45 V); r_o with and without the rigid term (51.26 against 51.7 kΩ).
- module-38-40: half-Maxwellian v_inj=1.2030×10⁵ m/s; DIBL 0.08 V/V; swing 59.53 and 79.37 mV/dec; capacitor divider α_G=0.7407.
- module-41-43: square law and pinch-off profile; smooth velocity law maxima by a 200,001-point grid search (V_sat 0.46725 V and 1/3 V); transit time 88.9 ps by integral and by charge/current.
- module-44-49: v⁺=v₀F_{1/2}/F₀ including Γ(3/2); degenerate limit 4v_F/(3π); all 15 injection-table entries; −k_BT ln2=−17.92 meV; 1D wire 4.2603 against 4.0061 μA.
- module-50-53: PB sign and first integral; depletion width, V_TH=0.9297 V, body factor; author-corrected Exercise 5 confirmed, including the exact excess electron charge by profile integration (2.644×10⁻⁵, 4.514×10⁻⁴, 4.402×10⁻³ C/m², which the split estimate approximates to within 0.9–1.7%); strip mode sinh ratios.
- module-54-56: λ_geom=√(1.5 t_s t_ox) from flux balance; Airy exercise by a 4000-point finite-difference Hamiltonian (175.56, 306.95, 294.84 meV); A(x_c)=x_c f(x_c)+ln(1+e^(−x_c)) and A/f=264, 35.7, 119.5, 517 μV/K.
- module-57-58: moments by a 2,000,001-point trapezoid (m₀=0.214097, m₁=0.463124, m₂=1.368514); G=16.5885 μS, S=−186.405 μV/K (negative for electron transport above μ under I_c=−qJ_N), κ_e=63.2973 pW/K, ZT 2.732, 1.526, 0.657; step-edge Lorenz ratios 1.3681 and 1.0643.
- module-58-60: C_Q, series capacitance and charging cost; resonant ∫𝒯dE=2πΓ_SΓ_D/Γ against the rate result with Γ=ħr; two-site dimer by full 6-state Fock-space diagonalization with explicit fermion signs (E₀=−0.85952, n_L=0.93626 and 0.85294), a different route from the author's 3×3 singlet block.

Caption spans read in this review (`sources/lecture-NN.transcript.txt`, timestamps mm:ss). Every chapter has at least one span:

- L1 20:21–20:31 (18–24 month doubling); L1 29:54–31:01 (mean free path definition, about 0.1 μm).
- L2 22:23–25:19 (G₀=2e²/h, R=R_B(1+L/λ); the lecturer's "cannot be less than that" justifies the chapter's correction).
- L3 16:42–20:36 (continuity of ψ and ψ′; delta-potential statement corrected in the chapter).
- L6 05:05–06:56 (one-period cell, Bloch theorem); L7 16:54–18:55 (two k values per energy; k+2π/a).
- L13 28:00–31:34 (1D DOS prefactor is per spin, as the chapter says).
- L15 13:09–24:37 (six orbitals, 8 electrons, (2,2,1,1,1,1) configuration).
- L20 24:03–28:12 (N/I=(τ/q)(f₁+f₂)/(f₁−f₂)).
- L22 16:43–20:35 (M₂D/W=(h/4)⟨v_x⁺⟩D₂D; the lecturer leaves the 1D and 3D forms to the students, which module-21-23 Section 4 derives).
- L24 33:13–34:58 (stored population W·L·δn/2, τ=N/I).
- L27 09:03–15:00 and 16:38–22:35 (linear quasi-Fermi profile, τ=L²/2D_n, dF_n/dx=qE).
- L29 10:00–13:06; L30 05:57–08:48 (F_j with 1/Γ(j+1)); L31 26:57–32:02 (power-law mean free path); L32 15:35–24:46 (apparent and ballistic mobility).
- Keyword searches only, with matching cue lines read: L16, L21, L22, L25; L32 for "root", "2 pi m", "degenerate" (0 hits).
- L33 04:18–06:48; L34 23:43–25:19; L36 18:18–20:23 (secant gain −8); L38 18:11–19:26; L39 14:33–15:34; L40 23:59–25:25; L41 10:43–12:15; L42 14:39–16:00; L43 09:33–10:23.
- L45 07:39–12:40 and 29:32–34:11 (v_T=√(2kT/πm*)F_{1/2}/F₀); L46 28:08–29:53; L47 24:01–25:54; L48 17:23–18:25; L49 15:03–16:48.
- L51 27:40–29:40 (threshold at ψ_s=2ψ_B; the lecturer names the depletion width W_T; 0 hits for "maximum" in L51).
- L53 41:04–46:45 (concave barrier, N_A,eff<N_A, homework).
- L54 19:11–20:05 and 32:16–33:47; L55 34:48–35:56; L56 43:18–45:55.
- L57 34:43–36:40 (Seebeck definition); L58 18:27–19:39 (Peltier ∝ I against Joule ∝ I²); keyword scans of L57 and L58 for "phonon" (0 and 1 hits; the L58 hit at 11:48 is contact thermalization), "merit", "ZT" and "Z T" (0 hits in each lecture).
- L59 41:46–44:00 (contacts as C_S and C_D); L60 09:30–12:40 (contact and molecule currents).

Captions not read in this review: L4, L5, L8–L12, L14, L17–L19, L23, L26, L28, L35, L37, L44, L50, L52. The author's record states that all 60 caption texts were read sequentially. This review did not inspect audio, boards, slides or displayed equations.

Primary references opened (relevant portions only; this is not a full audit of each reference or of every citation):

- UCSD ph130a node141, whole page: derivative jump proportional to delta strength times ψ(0).
- Moore 1965 (Stanford PDF), "Costs and curves": "a factor of two per year".
- Bardeen and Brattain, Phys. Rev. 74, 230 (1948): APS landing page only.
- Datta, *Lessons from Nanoelectronics*, Lecture 19 §19.1, pp. 299–304 (Cornell PDF): rate equation, N and I forms, γ=ħν, Lorentzian integral 2π.
- Wharam et al., J. Phys. C 21, L209 (1988): abstract. van Wees et al., PRL 60, 848 (1988): repository cover page only.
- Natori, J. Appl. Phys. 76 (1994), Tsukuba repository PDF: abstract and opening text.
- Lee et al., Nature 498, 209 (2013): abstract. Büttiker, PRL 57, 1761 (1986): abstract.
- Peacock and Robertson, PRL 92, 057601 (2004): APS abstract page, author line read by the coordinating instance.
- Thompson et al. 2002 strained-channel report (PDF): abstract.
- Mahan and Sofo, PNAS: abstract. Whitney, arXiv:1306.0826 (PRL 112, 130601): abstract.
- Hohenberg and Kohn 1964; Kohn and Sham 1965: abstracts.

Not opened, so unverified by this review: Kronig–Penney 1931, PMC5719031, Datta lecture notes outside Lecture 19, nextnano documentation, Sundaram–Niu, the NIST constants page (constants were checked against the exact SI values instead), Purdue LNS Chapter 12, Cornell `5_fgr_bte_transport.pdf`, the MIT 6.012 gradual-channel handout body, and the TU Graz Kronig–Penney equations (page text read; equations did not render).

## Located repairs

Line numbers are those of the final files. Each `.md` mirror was regenerated from its `.html`.

### 1. Wrong number (older exercise) — `chapters/module-44-49.html:20`

Evidence: k_BT ln[2/(1+e⁻¹)] = 25.852 meV × 0.379886 = 9.8208 meV. The same chapter uses k_BT ln2 = 17.92 meV, that is k_BT = 25.852 meV. No assert or receipt printed this value.

- Original: `$-k_BT\ln[2/(1+e^{-1})]\approx-9.83$ meV`
- Replacement: `$-k_BT\ln[2/(1+e^{-1})]\approx-9.82$ meV`

### 2. Wrong rounding and loose assert (new exercise) — `chapters/module-50-53.html:21`, `scripts/exercise_checks.py:409`

Evidence: the sentence follows "the exact sinh ratio", and sinh(π)/sinh(2π) = 1/(2 cosh π) = 0.043133, which is 4.31%. The value 4.32% is the exponential estimate e^(−π) = 0.043214. The assert target 0.0432 at rel=2e-3 accepted both.

- Original: `A 10 nm body would leave 4.32% of $V_D$ at mid-channel`
- Replacement: `A 10 nm body would leave 4.31% of $V_D$ at mid-channel`
- Assert original: `assert close(math.sinh(math.pi * 10 / 10) / math.sinh(math.pi * 20 / 10), 0.0432, rel=2e-3)`
- Assert replacement: `assert close(math.sinh(math.pi * 10 / 10) / math.sinh(math.pi * 20 / 10), 0.0431, rel=1e-3)`

### 3. Unstated approximation (new exercise) — `chapters/module-35-37.html:18`

Evidence: the total output conductance is the drain-coupling term plus the rigid term, 19.34 + 0.169 = 19.51 μS, which gives r_o = 51.26 kΩ and gain 10.90. The printed 51.7 kΩ and 11.0 keep only the first term. The wording now states the approximation, so every printed number and assert stays valid.

- Original: `its contribution to the output conductance is $g_{ds}=\alpha_DqI_D/(k_BT)=19.34$ μS, so $r_o=51.7$ kΩ.`
- Replacement: `its contribution to the output conductance is $g_{ds}=\alpha_DqI_D/(k_BT)=19.34$ μS. Neglecting the rigid term (0.169 μS, under 1% of it), as $u\gg1$ permits, gives $r_o=51.7$ kΩ.`

### 4. Percentages stated more tightly than computed (new exercise) — `chapters/module-44-49.html:22`

Evidence: F_{1/2}(−3)/F₀(−3) = 1.007128, which is 0.71% above v₀. At η=10 the zero-temperature value 4v_F/(3π) is 1.230% below the exact speed. "Within 0.7%" and "within 1.2%" are both false as inequalities.

- Original: `At $\eta=-3$ the speed is within 0.7% of $v_0$`
- Replacement: `At $\eta=-3$ the speed is 0.71% above $v_0$`
- Original: `underestimates at moderate degeneracy and is within 1.2% at $\eta=10$.`
- Replacement: `underestimates at moderate degeneracy and is 1.2% below the exact value at $\eta=10$.`

### 5. Unlabelled extension beyond the captions (new exercise) — `chapters/module-57-58.html:13`

Evidence: L57 and L58 have 0 caption hits for "merit", "ZT" and "Z T"; L57 has 0 hits for "phonon" and L58 has 1 (11:48, electron–phonon thermalization in the contacts, not lattice heat conduction). The figure-of-merit and phonon paragraphs that open Section 5 carry no caption timestamp; the section cites Whitney's study and calls phonon modelling "a useful next project", but it does not state that these paragraphs go beyond the lectures. Section 5's last paragraph is caption-grounded (L58 20:11, bulk diffusive transport), so the label is restricted to the opening paragraphs.

- Original: `<p>Use the filter of the first worked check:`
- Replacement: `<p>Phonon heat conduction and the figure of merit are not discussed in the L57–58 captions; this exercise extends the figure-of-merit and phonon paragraphs that open Section 5, which are additions to the lectures. Use the filter of the first worked check:`

### 6. Claim larger than its numbers (new exercise) — `chapters/module-57-58.html:13`

Evidence: κ_ph = 50 pW/K is 0.79 κ_e and lowers ZT from 2.732 to 1.526, a 44% reduction, not "most". κ_ph = 200 pW/K lowers it to 0.657, a 76% reduction.

- Original: `A phonon leak comparable to $\kappa_e$ removes most of the filter's advantage, which is why`
- Replacement: `A phonon leak of 50 pW/K, 0.79 of $\kappa_e$, lowers $ZT$ by 44%, and 200 pW/K lowers it by 76%, which is why`

### 7. Statement correct only at x_c = 0 (new exercise) — `chapters/module-57-58.html:13`

Evidence: E_c is defined at the start of the same exercise (𝒦=Θ(E−E_c), x_c=(E_c−μ)/(k_BT)). At x_c = 2 the edge also removes the energies from μ to μ+2k_BT, not only the half of the window below μ.

- Original: `The edge cuts off the half of the thermal window below $\mu$, so the transported energies`
- Replacement: `The edge removes every energy below $E_c$, which at $x_c\ge0$ includes the whole half of the thermal window below $\mu$, so the transported energies`

### 8. Ambiguous limit statement (new exercise) — `chapters/module-54-56.html:13`

Evidence: as t_ox → 0, √(1.5 t_s t_ox) → 0. It does not stay above t_s/π; it crosses t_s/π = 1.5915 nm at t_ox = 1.5915²/(1.5×5) = 0.338 nm for t_s = 5 nm. "Does not reach" can be read as "stays above".

- Original: `It averages the potential across the body, so it does not reach the ideal-gate strip scale $t_s/\pi=1.59$ nm for $t_s=5$ nm as $t_{\rm ox}\to0$; the exact transverse mode takes over there.`
- Replacement: `It averages the potential across the body, so as $t_{\rm ox}\to0$ it tends to zero, whereas the exact ideal-gate decay length stays at the strip scale $t_s/\pi=1.59$ nm for $t_s=5$ nm. For $t_s=5$ nm the formula already falls below that scale at $t_{\rm ox}\approx0.34$ nm, and the exact transverse mode takes over there.`

### 9. Unit mix (new exercise) — `chapters/module-54-56.html:13`

Evidence: k_B A/f is an energy per kelvin (86.17 μeV/K × 0.3653/0.1192 = 264 μeV/K). The value in μV/K is (k_B/q)A/f.

- Original: `The hot side's electrochemical potential must be lower by $k_BA/f$ per kelvin, which is 264 μV/K for $x_c=2$.`
- Replacement: `The hot side's electrochemical potential must be lower by $k_BA/f$ per kelvin, that is $(k_B/q)A/f=264$ μV/K in voltage units, for $x_c=2$.`

### 10. Lecture attribution (new exercise) — `chapters/module-50-53.html:19`

Evidence: L51 27:40–29:40 names this quantity W_T, "the thickness of the depletion region at the onset of the inversion"; L51 has 0 hits for "maximum".

- Original: `so its value at the criterion is the maximum depletion width of L51: $W_{\max}=`
- Replacement: `so its value at the criterion is the depletion width at threshold, which L51 denotes $W_T$ and which is usually called the maximum depletion width: $W_{\max}=`

### 11. Citation author — `chapters/module-54-56.html:10`

Evidence: the APS abstract page for PRL 92, 057601 (2004), "Bonding, Energies, and Band Offsets of Si–ZrO₂ and HfO₂ Gate Oxide Interfaces", lists P. W. Peacock and J. Robertson.

- Original: `Robertson's high-permittivity interface study`
- Replacement: `Peacock and Robertson's high-permittivity interface study`

### 12. Notation collision — `chapters/module-08-14.html:55`

Evidence: Γ/[π(x²+Γ²)] falls to half its peak at |x|=Γ, so Γ was the half width at half maximum. `module-17-20.html:34` and the HANDOFF conventions use Γ as the full width at half maximum. The replacement (Γ/2π)/[x²+(Γ/2)²] integrates to 1 and has FWHM Γ. No number in module-08-14 depends on Γ.

- Original: `A normalized illustrative Lorentzian replaces $\delta(E-E_j)$ by $\Gamma/[\pi((E-E_j)^2+\Gamma^2)]$, with positive half-width $\Gamma$ in energy units.`
- Replacement: `A normalized illustrative Lorentzian replaces $\delta(E-E_j)$ by $(\Gamma/2\pi)/[(E-E_j)^2+(\Gamma/2)^2]$, with positive full width at half maximum $\Gamma$ in energy units; this is the width convention that Module 17–20 uses for contact broadening.`

### 13. Quantity without its integration window — `chapters/module-17-20.html:42`

Evidence: `transport_lab.py` integrates on `np.linspace(-1, 1, 200001)` eV. The Lorentzian tail below −1 eV, where both reservoirs are filled, adds 2×(1/π)[arctan((−1−0.05)/0.00065)+π/2] = 3.94×10⁻⁴, so the full-axis value is 1.27821. The current (58.0462 nA) is unaffected because f_S−f_D vanishes in both tails.

- Original: `Integrating the broadened spectrum with its weighted channel occupation gives approximately 1.27782 electrons in the two spin states.`
- Replacement: `Integrating the broadened spectrum with its weighted channel occupation over the laboratory's energy window from −1 to 1 eV gives approximately 1.27782 electrons in the two spin states. The Lorentzian tail below −1 eV, where both reservoirs are filled, adds about $4\times10^{-4}$, so the full-axis value is 1.2782.`

### 14. Wrong cross-reference (new exercise) — `chapters/module-28-32.html:36`

Evidence: the previous module in the navigation is module-24-27, which does not contain the 3D mode count. The count Ak²/(4π) is in module-21-23, Section 4 (`id="dimensions"`, line 20).

- Original: `and the previous module's continuum mode count is $M/A=k_F^2/(4\pi)$`
- Replacement: `and the continuum mode count derived in <a href="module-21-23.html#dimensions">module 21–23, Section 4</a>, is $M/A=k_F^2/(4\pi)$`

### 15–17. Corrupted TeX thin spaces — `chapters/module-17-20.html:13, 24, 48`

Evidence: a comma was written where `\,` was meant, so a stray comma rendered inside each expression. Line 29 of the same file has the correct form. A search of all 19 chapter HTML files found the pattern only at these three places.

- Line 13: `$dN=Df_c,dE$` → `$dN=Df_c\,dE$`
- Line 24: `$D,dE$` → `$D\,dE$`
- Line 48: `$q,dN/dI=1/r_D$` → `$q\,dN/dI=1/r_D$`

No scientific repair was needed in lecture-01, lecture-02, lecture-03, module-04-07, module-15-16, module-21-23, module-24-27, module-33-34, module-38-40, module-41-43 or module-58-60. No finding was manufactured to fill those chapters.

The Kronig–Penney barrier-width exercise in module-04-07 (Exercise 6) was checked as an extension: the chapter header states that its calculations are independently constructed teaching examples, and the exercise attributes nothing to the captions. It was left unchanged.

## Commands and results

All runs were fresh Python processes with `-B`, after the repairs.

- New asserts in `scripts/exercise_checks.py` for the values that the repairs print in new solutions (each block is commented "2026-11-30 separate review"): 0.71% and 1.2% (module-44-49), 0.34 nm (module-54-56), 0.79, 44% and 76% (module-57-58); the 4.31% assert was tightened (repair 2). The value 1.2782 in repair 13 is body text, not a new solution; it was computed above by the analytic tail integral and has no assert.
- `python -B -X utf8 scripts/export_markdown_mirrors.py --write`: the changed chapters were rewritten (8 DIFF in the first pass, then module-57-58 again after the final wording change to repair 5). Final run without `--write`: 19/19 MATCH.
- Every lab, `scripts/exercise_checks.py` and `scripts/check_models.py` (18 scripts: confinement, confinement_strain, diffusion, dos, dot_dft, fermi, fermi_transport, gradual_channel, injection, modes, mos_electrostatics, mosfet, scaling, subband_heat, thermoelectric, transport labs, plus the two check scripts): all exit 0. `exercise_checks.py` was run again after its final edit: exit 0. All JSON receipts, `exercise-checks.json` included, are byte-identical to the pre-review files. The lab reruns rewrote 16 SVG figures. The pre-review SVG bytes were not kept, so the comparison with them is inferred: two post-review runs of all labs gave SVG files that are identical for all 17 figures after removal of the matplotlib `<dc:date>` stamp and random clip-path ids, the lab code is unchanged, and every JSON receipt is byte-identical.
- `python -B -X utf8 scripts/validate_topup.py` on the 8 changed chapters, run on their final bytes: passed. 56/56 static checks (checktex, checklt, check_links, check_svg, check_prose, check_proofs, check_code), both linked scripts exit 0, 0 broken local links across index and all 19 chapters, 16 offline Edge layouts at 1440 and 390 px with every `<details>` open: 0 MathJax errors, 0 exposed inline scrollers, 0 blocked overflow, no page overflow, no page errors, no remote requests. The script always writes `qa-topup-2026-11-30.json`; its output was saved as `qa-review-scientific-2026-11-30-validate.json` (scope field rewritten to say so) and the author's receipt was restored byte-identical (sha256 eb120e54…ff8d4).
- Formula parity with the logic of `_coordination/audit_markdown_math.py`, reimplemented in a scratch script (nothing imported from or written to `_coordination/`): 19 pairs, 2657 HTML expressions (2648 before, plus 9 added by repairs 3, 6–10 and 13), 0 mismatches, 0 invalid control bytes.
- Not run, as instructed: `finalize_course.py`, `build_catalog.py`, `batch_validate_50_60.py`.
- File-change control: sha256 of every chapter, script and the two top-up receipts was taken before the review. After the review, exactly the 16 edited chapter files and `scripts/exercise_checks.py` differ. A search of every course-root and `sources/` JSON file for the pre-review sha256 of those 17 files and of the 16 rewritten SVGs found no receipt that binds them.
- The author's receipts `qa-topup-2026-11-30.json` and `markdown-math-parity-topup-2026-11-30.json` were left unchanged and describe the pre-review bytes (for example 2648 expressions, against 2657 now). `qa-review-scientific-2026-11-30-validate.json` and `review-hashes.json` describe the final bytes.

## Remaining limits

- This is a separate AI scientific editorial pass, not human expert certification or formal verification. Four parallel instances of the same model did the reading; their findings were rederived by the coordinating instance, but they share one model's blind spots.
- Caption checking was selective (the spans listed above). No audio, board, slide or displayed-equation review was done.
- References were checked only in the portions listed; several were abstracts or landing pages, and the items listed as unverified were not opened.
- The labs were rerun but their models were not rewritten or extended. Each lab checks a declared teaching model, not a fabricated device.
- A note for the author record, not a page defect: QA.md's top-up section says L32's nondegenerate ballistic mobility "was stated without derivation". L32 has 0 caption hits for "root", "2 pi m" and "degenerate"; the formula μ_bal=qL/√(2πm*k_BT) is the chapter's own extension of the lecture's proportionality, and the chapter does not attribute it to L32.
