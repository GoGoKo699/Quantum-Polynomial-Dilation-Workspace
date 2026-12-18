# Project understanding map: 30 milestones

This map organizes the scientific story of quantum polynomial dilation workspace into exactly **30 milestones**. It is defined by the project and is common to every reader, including an LLM. Its targets and order do not depend on a particular reader's prior knowledge.

The allocation is **12 background/preliminaries milestones** and **18 narrative/innovation milestones**. The background establishes the difference between a block encoding, an ordinary polynomial, a coherent averaging circuit and a universal dilation. The narrative needs more space because the exact clock, sampled phase bank, finite-family caveat, scalar-universal upper construction and matrix-polynomial converse must become understandable before they can be joined into one resource hierarchy.

The single educational anchor is Lin Lin's *Lecture Notes on Quantum Algorithms for Scientific Computation* (2022). The [Lin bridge](LIN_BRIDGE.md) owns the verified source version, section mapping, notation conventions, and locally supplied steps. The scientific pages linked below remain authoritative for exact statements and proofs.

Each milestone gives a central question, an understanding target, earlier prerequisites, a conceptual connection, and relevant source pointers. The entire map supports global understanding; specialist details remain in their scientific homes.

## Route through the project

| Phase | Milestones | Connection established |
|---|---|---|
| Background/preliminaries | [M01](#m01-signal-space-and-enlarged-space)–[M06](#m06-clock-shifts-and-fourier-orthogonality) | Signal blocks, matrix functions, spectral bounds and phase cancellation |
| Background/preliminaries | [M07](#m07-coherent-selection-and-compression)–[M12](#m12-the-complete-problem-and-its-resources) | Coherent circuit primitives, error conventions, test classes and resource promises |
| Narrative/innovation | [M13](#m13-tag-every-complement-excursion)–[M17](#m17-a-non-hermitian-matrix-concentration-argument) | Excursion tags, inherited exact clock, direct polynomial sampling and operator concentration |
| Narrative/innovation | [M18](#m18-a-reusable-coherent-phase-bank-circuit)–[M21](#m21-predetermined-families-and-the-monomial-caveat) | Reusable coherent bank, query and gate resources, and limits of finite-family reuse |
| Narrative/innovation | [M22](#m22-the-zero-contraction-isolates-representation-cost)–[M24](#m24-from-individual-concentration-to-all-scalar-tests) | Zero-contraction task and scalar-universal isometry |
| Narrative/innovation | [M25](#m25-the-complete-contract-and-spectral-frame)–[M29](#m29-matching-exact-cyclic-construction-and-hierarchy) | Matrix tests, the lower witness and matching universal dimensions |
| Narrative/innovation | [M30](#m30-the-complete-polynomial-dilation-story) | Complete synthesis and limitations |

## Phase I: background/preliminaries

### M01 Signal space and enlarged space

**Central question.** What changes when a quantum algorithm embeds its data into a larger Hilbert space?

**Understanding target.** Distinguish a d-dimensional signal space, an enlarged oracle space, tensor-product ancillas, and the isometry that inserts a state into the signal block. Explain why adding one qubit doubles dimension rather than adding one dimension.

**Prerequisites.** None within this map.

**Conceptual connection.** Use a fixed encoding subspace to track where a polynomial block acts and where ancillary amplitude may go.

**Canonical sources.** [Lin §1.1, p. 7](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#1-supplied-block-encoding-and-target).

### M02 A contraction represented inside a unitary

**Central question.** How is a nonunitary linear map available as part of a quantum circuit?

**Understanding target.** Interpret an exact scale-one block encoding as compression of a supplied unitary by an isometry and its adjoint. Relate the operator norm of the block to preservation of norm in the whole space, and recognize that a measurement of clean ancillas gives a state-dependent success probability.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space).

**Conceptual connection.** Separate the physical unitary operation from its desired nonunitary block; the project studies block error, not deterministic state preparation.

**Canonical sources.** [Lin §6.2, p. 80](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#1-supplied-block-encoding-and-target).

### M03 Ordinary powers and excursions

**Central question.** Why can two uses of a block encoding fail to encode the square of its matrix?

**Understanding target.** Insert the decomposition of the identity into the signal projector and its complement between two unitary calls. Identify the wanted signal-to-signal product and the unwanted return after an excursion outside the signal. Use the bit-flip example to make this obstruction concrete.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M02](#m02-a-contraction-represented-inside-a-unitary).

**Conceptual connection.** Distinguish compression of a product from a product of compressions; this is the reason a power dilation is needed.

**Canonical sources.** [Lin §6.2, p. 80](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#2-exact-clock-and-its-phase-representation).

### M04 Analytic matrix polynomials

**Central question.** What ordinary matrix function is the target?

**Understanding target.** Read a degree-L polynomial with complex coefficients as a finite linear combination of powers of a matrix, including its constant multiple of the identity. Understand a disk-supremum bound on the polynomial, and explain why eigenvalues alone need not determine its action on a nonnormal Jordan block.

**Prerequisites.** [M02](#m02-a-contraction-represented-inside-a-unitary), [M03](#m03-ordinary-powers-and-excursions).

**Conceptual connection.** The target includes nonnormal contractions and ordinary powers, not only Hermitian or singular-value functions.

**Canonical sources.** [Lin §8.1, p. 119](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#1-supplied-block-encoding-and-target).

### M05 Unitary spectra and norm control

**Central question.** Why does a scalar polynomial bound control a polynomial of a unitary?

**Understanding target.** Use unitary diagonalization to identify the eigenvalues of the polynomial of a unitary and bound its operator norm. Recognize that compression cannot increase this norm. No corresponding diagonalization of the supplied contraction is assumed.

**Prerequisites.** [M02](#m02-a-contraction-represented-inside-a-unitary), [M04](#m04-analytic-matrix-polynomials).

**Conceptual connection.** The phase-bank proof obtains a uniform bound on each sampled summand from a unitary rather than the possibly ill-conditioned eigenvectors of the contraction.

**Canonical sources.** [Lin §1.1, p. 9; §7.5, p. 105](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#tagging-excursions-outside-the-signal-space).

### M06 Clock shifts and Fourier orthogonality

**Central question.** How do finite phases remember positive powers of a shift?

**Understanding target.** Recognize a cyclic shift as a unitary with roots-of-unity eigenvalues. Derive the discrete average of a nonconstant character with power smaller than the grid size. Relate a clean clock basis state to an equal superposition in the Fourier basis.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M03](#m03-ordinary-powers-and-excursions), [M04](#m04-analytic-matrix-polynomials).

**Conceptual connection.** Connect exact clock bookkeeping to a phase average that cancels all positive frequencies through the chosen degree.

**Canonical sources.** [Lin §3.3, p. 45](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#2-exact-clock-and-its-phase-representation).

### M07 Coherent selection and compression

**Central question.** How is a linear combination of blocks realized without measuring the branch label?

**Understanding target.** Explain prepare, select, unprepare as a coherent circuit. The designated block of a selected direct sum compressed against an identical uniform selector state is its arithmetic average. Distinguish amplitudes and operator averages from mixtures of density operators.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M02](#m02-a-contraction-represented-inside-a-unitary), [M05](#m05-unitary-spectra-and-norm-control).

**Conceptual connection.** A phase bank must produce one reusable unitary, not separate circuits with outcomes averaged classically.

**Canonical sources.** [Lin §7.3, pp. 99–102](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#coherent-averaging).

### M08 QSP, QET and QSVT

**Central question.** What does signal processing do, and why does the usual singular-value transform not solve this problem directly?

**Understanding target.** Recognize ordinary QSP as a polynomial representation by interleaved unitary operations. Compare the eigenvalue transformation of Hermitian matrices with the singular-value transformation of general matrices. Explain why alternating a block encoding with its adjoint generally changes the nonnormal ordinary-power target.

**Prerequisites.** [M03](#m03-ordinary-powers-and-excursions), [M04](#m04-analytic-matrix-polynomials), [M05](#m05-unitary-spectra-and-norm-control), [M07](#m07-coherent-selection-and-compression).

**Conceptual connection.** Use the proper imported synthesis theorem for the unitary signal in the phase bank instead of confusing p(A) with a generalized singular-value function.

**Canonical sources.** [Lin §§7.5–7.6, 8.1, 8.3](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#5-relationship-to-the-literature-and-limits).

### M09 Generalized unitary signal processing

**Central question.** What synthesis primitive is needed after a unitary signal has been built?

**Understanding target.** Understand the supplied GQSP theorem as encoding a disk-bounded scalar polynomial of a unitary signal with one processing qubit and degree-many controlled signal uses. Separate the existence of its angle sequence from the classical and finite-precision cost of computing and implementing that sequence.

**Prerequisites.** [M04](#m04-analytic-matrix-polynomials), [M05](#m05-unitary-spectra-and-norm-control), [M07](#m07-coherent-selection-and-compression), [M08](#m08-qsp-qet-and-qsvt).

**Conceptual connection.** Identify the boundary between the anchor's conventional real-variable QSP and the imported GQSP result on the complex circle.

**Canonical sources.** [Lin §7.6 (comparison), p. 109](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#model-and-theorem).

### M10 Random means and uniform operator error

**Central question.** What is the difference between concentration of one scalar estimate and concentration in operator norm?

**Understanding target.** Describe independent bounded matrix samples and their expectation. Interpret failure probability over the entire random bank rather than a particular quantum input. Recognize that a bound on operator norm controls all unit input vectors of the fixed map simultaneously.

**Prerequisites.** [M02](#m02-a-contraction-represented-inside-a-unitary), [M05](#m05-unitary-spectra-and-norm-control), [M07](#m07-coherent-selection-and-compression).

**Conceptual connection.** The project uses matrix concentration, not independent estimation of every matrix entry or output probability.

**Canonical sources.** [Lin §1.5 (measurement comparison), p. 16](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#operator-norm-concentration).

### M11 Scalar coefficients and coherent matrix coefficients

**Central question.** How can enlarging the class of polynomial tests change a mathematical representation problem?

**Understanding target.** Distinguish complex scalar coefficients from operators on a separate coefficient register. Recognize that testing a scalar operator norm already allows untouched reference entanglement; matrix coefficients additionally act nontrivially, and can depend on the power.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M04](#m04-analytic-matrix-polynomials), [M05](#m05-unitary-spectra-and-norm-control).

**Conceptual connection.** Prepare for the stronger complete approximation contract without confusing it with ordinary scalar GQSP.

**Canonical sources.** [Lin §§1.1, 8.1 (tensor products and generalized functions)](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#33-matrix-universal-reusable-dilation).

### M12 The complete problem and its resources

**Central question.** Which object is fixed before each polynomial, and which resource is charged?

**Understanding target.** State the difference between a fixed polynomial supplied to a randomized compiler, a predetermined finite family sharing one bank, and a reusable dilation chosen before every scalar or matrix-valued test. Separate selector qubits, total dilation dimension, oracle queries, primitive gates, phase-table bits, approximation and postselection.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M02](#m02-a-contraction-represented-inside-a-unitary), [M03](#m03-ordinary-powers-and-excursions), [M04](#m04-analytic-matrix-polynomials), [M06](#m06-clock-shifts-and-fourier-orthogonality), [M07](#m07-coherent-selection-and-compression), [M09](#m09-generalized-unitary-signal-processing), [M10](#m10-random-means-and-uniform-operator-error), [M11](#m11-scalar-coefficients-and-coherent-matrix-coefficients).

**Conceptual connection.** Integrate the background into the three precise promises; the subsequent milestones prove different guarantees rather than competing bounds for one unchanged model.

**Canonical sources.** [Lin §§1.6, 1.10, 6.2, 7.3](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#3-three-different-approximation-promises).

## Phase II: narrative/innovation

### M13 Tag every complement excursion

**Central question.** How can a phase mark an amplitude without making an intermediate measurement?

**Understanding target.** Define the phase-twisted unitary V(z) as the supplied unitary followed by the identity phase on the signal space and phase z on its complement. Check unitarity for unit-modulus z, and identify where a positive power of z appears when amplitudes leave the signal.

**Prerequisites.** [M03](#m03-ordinary-powers-and-excursions), [M05](#m05-unitary-spectra-and-norm-control), [M06](#m06-clock-shifts-and-fourier-orthogonality), [M12](#m12-the-complete-problem-and-its-resources).

**Conceptual connection.** Replace leakage-path bookkeeping by the algebra of analytic powers of a phase-tagged unitary.

**Canonical sources.** [Lin §§6.2, 3.3 (foundations)](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#tagging-excursions-outside-the-signal-space).

### M14 The constant coefficient is the intended power

**Central question.** Why does the positive-frequency tag remove the wrong paths?

**Understanding target.** Expand a compressed k-fold product as a polynomial in the tag. Show that its constant term selects the signal projector at every step and is the ordinary matrix power. Extend this equality by linearity to the entire target polynomial.

**Prerequisites.** [M03](#m03-ordinary-powers-and-excursions), [M04](#m04-analytic-matrix-polynomials), [M13](#m13-tag-every-complement-excursion).

**Conceptual connection.** The algebra solves the ordinary-power problem for every contraction without assuming eigenvectors of the contraction.

**Canonical sources.** [Lin §6.2 (compression interface)](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#tagging-excursions-outside-the-signal-space).

### M15 Exact clock and full-grid cancellation

**Central question.** What does the complete phase grid compute before any sampling?

**Understanding target.** Explain that a grid of K roots of unity, K greater than L, averages all nonconstant powers through L to zero. Relate it to the exact regular clock representation, its added clock width, and its simultaneous exactness for every polynomial in the degree class.

**Prerequisites.** [M06](#m06-clock-shifts-and-fourier-orthogonality), [M13](#m13-tag-every-complement-excursion), [M14](#m14-the-constant-coefficient-is-the-intended-power).

**Conceptual connection.** Identify the inherited exact baseline and the exact mean from which the sampled bank begins.

**Canonical sources.** [Lin §3.3 (Fourier foundation)](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#2-exact-clock-and-its-phase-representation).

### M16 Sample the polynomial image directly

**Central question.** Why can the bank size fail to depend on polynomial degree?

**Understanding target.** Define each sampled compressed polynomial as a matrix-valued random variable of operator norm at most one, whose exact expectation is p(A). Contrast sampling the whole polynomial image with approximating each monomial and summing its worst-case errors. Fix the oracle and polynomial before the independent draws.

**Prerequisites.** [M05](#m05-unitary-spectra-and-norm-control), [M10](#m10-random-means-and-uniform-operator-error), [M14](#m14-the-constant-coefficient-is-the-intended-power), [M15](#m15-exact-clock-and-full-grid-cancellation).

**Conceptual connection.** The disk norm, rather than the coefficient sum or degree, bounds each summand in the fixed-target problem.

**Canonical sources.** [Lin §7.3 (coherent sums)](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#tagging-excursions-outside-the-signal-space).

### M17 A non-Hermitian matrix concentration argument

**Central question.** How does the error become an operator-norm statement with logarithmic dimension dependence?

**Understanding target.** Interpret the self-adjoint Hermitian dilation of a centered random matrix: its largest eigenvalue is the matrix's largest singular value. Understand the uniform norm and variance bounds and their insertion into matrix Bernstein. Read why choosing bank size proportional to inverse squared tolerance times the logarithm of dimension over failure probability suffices.

**Prerequisites.** [M05](#m05-unitary-spectra-and-norm-control), [M10](#m10-random-means-and-uniform-operator-error), [M16](#m16-sample-the-polynomial-image-directly).

**Conceptual connection.** The random compiler succeeds simultaneously for all signal input vectors, with the given confidence for the fixed polynomial and oracle.

**Canonical sources.** [Lin §1.6 (error foundation)](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#operator-norm-concentration).

### M18 A reusable coherent phase-bank circuit

**Central question.** How is the random matrix mean returned as a designated block?

**Understanding target.** Prepare the selector uniformly over sampled phases, apply GQSP to the direct sum of corresponding phase-twisted signals, and unprepare the selector. Explain why the compressed block equals the empirical average. Preserve the same sampled phase in every call along a coherent branch.

**Prerequisites.** [M07](#m07-coherent-selection-and-compression), [M09](#m09-generalized-unitary-signal-processing), [M16](#m16-sample-the-polynomial-image-directly), [M17](#m17-a-non-hermitian-matrix-concentration-argument).

**Conceptual connection.** Convert a probability statement about a random matrix mean into a query-level constructive quantum algorithm.

**Canonical sources.** [Lin §7.3, Lemma 7.9](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#coherent-averaging).

### M19 Counting controlled forward oracle queries

**Central question.** How many calls to the original supplied device does the phase bank require?

**Understanding target.** Factor a controlled bank signal into a controlled forward call to the supplied unitary plus a selected phase. A degree-L GQSP sequence therefore needs at most L controlled calls without calling the original oracle inverse. Recognize the separate cost and assumption of controlled access.

**Prerequisites.** [M09](#m09-generalized-unitary-signal-processing), [M12](#m12-the-complete-problem-and-its-resources), [M18](#m18-a-reusable-coherent-phase-bank-circuit).

**Conceptual connection.** Distinguish one coherent selector from a classical bank that would run a full circuit for each phase independently.

**Canonical sources.** [Lin §1.10, §7.3](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#gate-memory-and-precision-accounting).

### M20 What the bank qubits do not pay for

**Central question.** Where can costs still grow when the selector width is degree-independent?

**Understanding target.** Track the original block ancillas, processing and selector qubits, reusable predicate scratch, explicit root-index bits, state preparation, conditional phases, and gate synthesis. Use a telescoping error budget for approximations to controlled gates and rotations. Separate success probability of the block measurement from bank confidence. Recognize that if the input encoding is inexact, the polynomial sensitivity to its error must be added to the same budget.

**Prerequisites.** [M10](#m10-random-means-and-uniform-operator-error), [M12](#m12-the-complete-problem-and-its-resources), [M17](#m17-a-non-hermitian-matrix-concentration-argument), [M18](#m18-a-reusable-coherent-phase-bank-circuit), [M19](#m19-counting-controlled-forward-oracle-queries).

**Conceptual connection.** Translate the memory result into a realistic accounting of charged operations without inferring a time or fault-tolerant advantage from fewer selector qubits.

**Canonical sources.** [Lin §§1.6, 1.7, 1.10, 7.3](https://arxiv.org/pdf/2201.08309v1); [Coherent phase-bank construction](../science/coherent-phase-bank.md#gate-memory-and-precision-accounting).

### M21 Predetermined families and the monomial caveat

**Central question.** Does a phase bank that works for every listed power also work for every bounded polynomial?

**Understanding target.** Use a union bound for one bank compiled for a finite family selected before its random draw. Understand the doubly logarithmic selector-width consequence for the list of monomials, and derive why coefficient accumulation can amplify a per-power error by a factor of the square root of L+1. Reject adaptive choice of an arbitrary polynomial after a bank has been tested.

**Prerequisites.** [M10](#m10-random-means-and-uniform-operator-error), [M12](#m12-the-complete-problem-and-its-resources), [M15](#m15-exact-clock-and-full-grid-cancellation), [M16](#m16-sample-the-polynomial-image-directly), [M17](#m17-a-non-hermitian-matrix-concentration-argument).

**Conceptual connection.** Precisely separate finite-family reuse from the universal quantifier required in the next problem.

**Canonical sources.** [Lin §7.3 (polynomial combinations)](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#31-fixed-target-or-predetermined-finite-family).

### M22 The zero contraction isolates representation cost

**Central question.** Why study a matrix whose individual polynomial values are trivial?

**Understanding target.** Observe that ordinary polynomial evaluation on the zero contraction gives the constant coefficient times the identity. Formulate the stronger demand that one unitary and one isometry, independent of all later tests, realize this value by compression of the same polynomial. Distinguish an arbitrary mathematical representation from a supplied block-encoding circuit.

**Prerequisites.** [M02](#m02-a-contraction-represented-inside-a-unitary), [M04](#m04-analytic-matrix-polynomials), [M11](#m11-scalar-coefficients-and-coherent-matrix-coefficients), [M12](#m12-the-complete-problem-and-its-resources), [M21](#m21-predetermined-families-and-the-monomial-caveat).

**Conceptual connection.** The example strips away algorithmic difficulty and isolates how much dimension a reusable representation needs.

**Canonical sources.** [Lin §6.2 (block-encoding distinction)](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#1-two-uniform-contracts).

### M23 Scalar-universal upper bound by Gaussian embedding

**Central question.** How can a common dilation average every scalar polynomial on one fixed enlarged space?

**Understanding target.** Understand the roots-of-unity unitary and temporary random Gaussian embedding. For each fixed unit vector and bounded polynomial, its compressed quadratic form minus the constant coefficient is a centered weighted sum of scalar random variables. Explain why the relevant concentration does not depend on the number of terms in the monomial expansion.

**Prerequisites.** [M05](#m05-unitary-spectra-and-norm-control), [M06](#m06-clock-shifts-and-fourier-orthogonality), [M10](#m10-random-means-and-uniform-operator-error), [M12](#m12-the-complete-problem-and-its-resources), [M22](#m22-the-zero-contraction-isolates-representation-cost).

**Conceptual connection.** Prepare the existential construction of one random embedding that succeeds for all polynomials, rather than for one bank-specified target.

**Canonical sources.** [Lin §3.3, §6.2 (unitary and compression foundations)](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#2-a-common-dilation-for-all-scalar-polynomials).

### M24 From individual concentration to all scalar tests

**Central question.** What converts the temporary random embedding into one isometry valid for the whole polynomial ball?

**Understanding target.** Cover the bounded complex polynomial ball and the signal unit sphere by finite nets. Use the numerical-radius estimate, a union bound over both nets and continuity to obtain an operator-norm guarantee simultaneously, then normalize the Gram matrix of the embedding to an exact isometry. Read the resulting fixed-accuracy order d+L.

**Prerequisites.** [M05](#m05-unitary-spectra-and-norm-control), [M10](#m10-random-means-and-uniform-operator-error), [M12](#m12-the-complete-problem-and-its-resources), [M23](#m23-scalar-universal-upper-bound-by-gaussian-embedding).

**Conceptual connection.** The scalar-universal proof pays separately for signal dimension and polynomial-class complexity; it is existential and does not assert cheap Gaussian isometry synthesis.

**Canonical sources.** [Lin §6.2 (isometry foundation)](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#2-a-common-dilation-for-all-scalar-polynomials).

### M25 The complete contract and spectral frame

**Central question.** What information about a proposed common dilation can a later matrix-polynomial test use?

**Understanding target.** Express the unitary in an orthonormal eigenbasis and compress each spectral vector into the signal space. Their outer products sum to the identity because the embedding is an isometry. Recognize that a test coefficient can operate on a separate register and can be chosen after the common representation is fixed.

**Prerequisites.** [M01](#m01-signal-space-and-enlarged-space), [M05](#m05-unitary-spectra-and-norm-control), [M11](#m11-scalar-coefficients-and-coherent-matrix-coefficients), [M22](#m22-the-zero-contraction-isolates-representation-cost).

**Conceptual connection.** Convert a universal compression requirement into a family of spectral weights and vectors against which one adversarial polynomial can be designed.

**Canonical sources.** [Lin §1.1 (spectral and tensor-product foundations)](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#31-spectral-rows-and-their-null-directions).

### M26 Build a bounded analytic matrix test

**Central question.** How can a disk-contractive function vanish along many specified spectral directions?

**Understanding target.** Interpret each Blaschke factor as a bounded analytic scalar function with one interior zero. Acting only on a rank-one direction gives a matrix-valued contractive factor. Compose factors using the transformed spectral vectors so that a new zero is installed while earlier zero-vector constraints persist.

**Prerequisites.** [M04](#m04-analytic-matrix-polynomials), [M05](#m05-unitary-spectra-and-norm-control), [M25](#m25-the-complete-contract-and-spectral-frame).

**Conceptual connection.** Use the spectral frame to create a test tailored to the proposed universal pair without relaxing its disk norm bound.

**Canonical sources.** [Lin §8.1 (matrix-function comparison); project-specific construction](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#31-spectral-rows-and-their-null-directions).

### M27 Preserve the constant term while enforcing finite degree

**Central question.** Why does the adversarial test still expose a large target after analytic approximation?

**Understanding target.** Choose the radial parameter so each contractive factor changes the constant matrix by only a small trace-norm amount. Track the total trace loss. Understand radial evaluation and positive Jackson-kernel convolution as a way to truncate to a bounded-degree analytic polynomial, preserving the constant term and controlling the approximation on the unit circle.

**Prerequisites.** [M04](#m04-analytic-matrix-polynomials), [M10](#m10-random-means-and-uniform-operator-error), [M25](#m25-the-complete-contract-and-spectral-frame), [M26](#m26-build-a-bounded-analytic-matrix-test).

**Conceptual connection.** Tie the permitted polynomial degree to the ratio of dilation dimension to signal dimension while retaining the large constant coefficient tested at zero.

**Canonical sources.** [Lin §7.6 (polynomial representation comparison); project-specific estimates](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#32-smooth-the-analytic-function-into-a-bounded-polynomial).

### M28 A coherent Bell-vector obstruction

**Central question.** How does the analytic matrix test force a universal error of constant size?

**Understanding target.** Use a normalized maximally entangled vector between the signal and coefficient spaces. Explain how the transpose convention turns its expectation into compressed spectral-vector quadratic forms and how these are small while the constant coefficient has large normalized trace. Infer the required complete-model dimension, and apply the one-dimensional restriction to obtain a scalar-model lower bound in degree.

**Prerequisites.** [M11](#m11-scalar-coefficients-and-coherent-matrix-coefficients), [M22](#m22-the-zero-contraction-isolates-representation-cost), [M25](#m25-the-complete-contract-and-spectral-frame), [M26](#m26-build-a-bounded-analytic-matrix-test), [M27](#m27-preserve-the-constant-term-while-enforcing-finite-degree).

**Conceptual connection.** The coefficient register of dimension d suffices to establish a complete lower bound of order d times L; adding the trivial isometry dimension bound to the scalar degree obstruction matches the scalar upper order.

**Canonical sources.** [Lin §1.1 (tensor-product foundation); project-specific lower witness](https://arxiv.org/pdf/2201.08309v1); [Universal dimension](../science/universal-dimension.md#33-read-the-matrix-polynomial-with-a-bell-vector-test).

### M29 Matching exact cyclic construction and hierarchy

**Central question.** Why do the scalar and complete universal dimensions have different orders?

**Understanding target.** Compress the cyclic shift on L+1 signal copies back to its initial clock block. All positive powers through L vanish there, making the polynomial compression exact for any matrix coefficients. Compare its dimension d(L+1) with the new lower bound, and compare the common scalar upper/lower order d+L. Distinguish these approximate statements from the established exact dilation dimension law.

**Prerequisites.** [M06](#m06-clock-shifts-and-fourier-orthogonality), [M15](#m15-exact-clock-and-full-grid-cancellation), [M22](#m22-the-zero-contraction-isolates-representation-cost), [M24](#m24-from-individual-concentration-to-all-scalar-tests), [M28](#m28-a-coherent-bell-vector-obstruction).

**Conceptual connection.** Connect the two converse-and-construction pairs and identify the regime where many coherent coefficients impose a genuinely larger reusable representation.

**Canonical sources.** [Lin §§3.3, 6.2 (clock and embedding foundations)](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md#4-what-the-comparison-establishes); [Universal dimension](../science/universal-dimension.md#4-exact-dilation-and-the-matching-complete-upper-bound).

### M30 The complete polynomial-dilation story

**Central question.** What is gained, and what does the project not prove?

**Understanding target.** Synthesize exact Fourier cancellation, target-specific coherent random compression, finite predetermined families, scalar-universal dimension and complete-universal dimension. State the fixed-error and zero-contraction qualifications of the uniform results. Distinguish explicit query-level synthesis from existential dimension bounds and inherited ingredients from the new combination and separation.

**Prerequisites.** [M12](#m12-the-complete-problem-and-its-resources), [M17](#m17-a-non-hermitian-matrix-concentration-argument), [M18](#m18-a-reusable-coherent-phase-bank-circuit), [M19](#m19-counting-controlled-forward-oracle-queries), [M20](#m20-what-the-bank-qubits-do-not-pay-for), [M21](#m21-predetermined-families-and-the-monomial-caveat), [M24](#m24-from-individual-concentration-to-all-scalar-tests), [M28](#m28-a-coherent-bell-vector-obstruction), [M29](#m29-matching-exact-cyclic-construction-and-hierarchy).

**Conceptual connection.** Reach a global resource interpretation: smaller target-specific coherent memory can coexist with a larger mathematical dimension needed to serve every downstream polynomial, without asserting an unrestricted circuit lower bound.

**Canonical sources.** [Lin §§6.2, 7.3, 7.6, 8.3 (integrated foundation)](https://arxiv.org/pdf/2201.08309v1); [Model and comparisons](../science/model-and-comparisons.md); [Coherent phase-bank construction](../science/coherent-phase-bank.md); [Universal dimension](../science/universal-dimension.md).

