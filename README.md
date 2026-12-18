# Quantum Polynomial Dilation Workspace

**How much coherent space is needed to represent ordinary analytic polynomials of a nonnormal matrix?** This project distinguishes the cost of transforming one prescribed polynomial from the size of a single unitary representation that must support every bounded polynomial.

## Problem and model

Let $`A`$ be a contraction on a $`d`$-dimensional signal space, and let $`U`$ be a supplied exact block encoding through the isometric embedding $`J`$. With $`P=JJ^\dagger`$,

```math
J^\dagger UJ=A,\qquad \|A\|\leq 1.
```

For an analytic polynomial $`p`$ of degree at most $`L`$, bounded in modulus by one on the closed unit disk, the target is the ordinary matrix polynomial $`p(A)`$, not a transformation of the singular values of $`A`$. An arbitrary nonnormal matrix is allowed. We charge controlled forward calls to the supplied $`U`$; making that oracle and synthesizing known gates are separate costs.

## Main results

### 1. A sampled coherent phase bank for a prescribed polynomial

The exact regular clock of [Gutiérrez, Laneve and Sanz](https://arxiv.org/abs/2604.19688v2) can be expressed as a uniform bank of phase-tagged unitaries,

```math
V(z)=(P+z(I-P))U,\qquad |z|=1.
```

On a sufficiently large root-of-unity grid, averaging the compressed polynomial $`J^\dagger p(V(z))J`$ gives $`p(A)`$ exactly. Instead of storing the whole grid, sample $`m`$ independent phases and encode the empirical operator average coherently using [generalized quantum signal processing](https://arxiv.org/abs/2308.01501).

For a fixed supplied block encoding and polynomial, error $`0\lt\varepsilon\leq1`$, confidence parameter $`0\lt\delta\lt1`$, and a power-of-two bank size satisfying

```math
m\geq\frac{2+4\varepsilon/3}{\varepsilon^2}
\log\frac{2d}{\delta},
```

the resulting top block $`B`$ obeys

```math
\Pr[\|B-p(A)\|\leq\varepsilon]\geq1-\delta.
```

The exact-gate circuit uses at most $`L`$ controlled forward calls to $`U`$, $`\log_2 m`$ selector qubits, and one GQSP processing qubit, in addition to the input block-encoding ancillas. The probability concerns compilation, not postselection on the data register. The bank's width is independent of $`L`$ for fixed $`d,\varepsilon,\delta`$; the explicit phase table, controlled phase gates, scratch space and synthesis cost are not. For shorter polynomials the full exact clock may be preferable.

A predetermined family of $`F`$ polynomials can use one bank at cost $`m=O(\varepsilon^{-2}\log(2dF/\delta))`$. This includes a family of monomials but **does not** imply a uniform guarantee for every bounded polynomial of that degree.

[Construction, concentration proof and precision accounting](science/coherent-phase-bank.md).

### 2. Sharp scalar versus matrix-uniform dimension bounds at the zero contraction

Change the task: choose one unitary $`D`$ and one isometry $`E`$ into a total dilation space of dimension $`M`$, before any test polynomial is chosen. Require the same pair to approximate every bounded scalar polynomial,

```math
\sup_{\deg p\leq L,\ \|p\|_\infty\leq1}
\|E^\dagger p(D)E-p(A)\|\leq\varepsilon.
```

The complete (matrix-uniform) contract instead allows matrix coefficients in an additional test register of arbitrary dimension $`r`$, with the corresponding disk operator norm bound. For $`Q(z)=\sum_k C_kz^k`$, define $`Q(D)=\sum_k C_k\otimes D^k`$ and require

```math
\|(I_r\otimes E^\dagger)Q(D)(I_r\otimes E)-Q(A)\|\leq\varepsilon.
```

For the zero contraction $`A=0_d`$, integers $`d,L\geq1`$ and fixed $`0\lt\varepsilon\leq1/2`$, the optimal dimensions satisfy

```math
M_{\mathrm{sc}}=\Theta_{\varepsilon}(d+L),
\qquad
M_{\mathrm{co}}=\Theta(d(L+1)).
```

The complete lower bound already needs only a coefficient register of dimension $`d`$; the cyclic-shift dilation supplies the matching exact upper bound. The scalar upper bound is an existence result obtained using Gaussian embeddings and a net over the disk-bounded scalar polynomials. The complete obstruction uses a bounded analytic matrix probe, a finite-degree positive-kernel approximation, and a maximally entangled test vector.

The charged quantity in these two results is total dimension, not the size of a specific clock register or the number of gate operations. The zero contraction isolates representation cost: evaluating any single given $`p(0_d)`$ is elementary. These bounds are not lower bounds against unrestricted polynomial-dependent circuits.

[Full proofs of both dimension bounds](science/universal-dimension.md).

## Resource comparison

| Promise | Resource |
| --- | --- |
| Exact regular clock | Logarithmic in degree additional clock qubits |
| Sampled coherent bank, fixed polynomial | Logarithmic in the bank size, with bank size independent of degree at fixed dimension, accuracy and confidence |
| Scalar-uniform reusable dilation at the zero contraction | Linear in the sum of signal dimension and degree at fixed accuracy |
| Matrix-uniform reusable dilation at the zero contraction | Linear in their product (including the constant power) |

The first two rows compare circuit registers for a supplied oracle; the last two optimize over abstract common unitary/isometry pairs. They are deliberately different promises and resource measures.

## Open question

For nonzero contractions, how does the minimum scalar-uniform approximate dilation dimension depend on the defect of the contraction, the polynomial degree and the desired accuracy? The exact finite-degree dimension is known; the fixed-error scalar compression proved here for the zero contraction does not settle its general approximate analogue. A separate algorithmic question is whether the existential low-dimensional dilation admits a useful efficient compiler. No end-to-end gate-count advantage is claimed.

## Repository map

- [Scientific overview](science/README.md) — result map, scope and proof route.
- [Model and comparisons](science/model-and-comparisons.md) — exact clock, quantifiers, costs and closest work.
- [Coherent phase bank](science/coherent-phase-bank.md) — circuit and fixed-target theorem.
- [Universal dilation dimension](science/universal-dimension.md) — scalar and complete bounds.
- [Learning bridge](learning/LIN_BRIDGE.md) — connections to Lin Lin's lecture notes.
- [30 learning milestones](learning/MILESTONES.md) — precise prerequisite and theorem path.
- [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib).
- [Verification](verification/README.md) — reproducible numerical checks and their limitations.
- [Machine-readable navigation](llms.txt).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
