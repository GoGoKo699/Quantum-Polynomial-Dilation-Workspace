# From Lin's lecture notes to polynomial dilation workspace

Given a matrix $`A`$ of operator norm at most one, imagine a unitary
device whose upper-left block is $`A`$. Applying that device once encodes
$`A`$, but applying it twice can bring amplitudes that left the designated
block back into it. This project asks how to represent ordinary analytic
matrix polynomials despite those return paths, and how the necessary
Hilbert-space dimension changes when the representation must work for
every polynomial rather than one specified polynomial.

The selected educational anchor is **Lin Lin, *Lecture Notes on Quantum
Algorithms for Scientific Computation***, [arXiv:2201.08309v1](https://arxiv.org/abs/2201.08309v1),
submitted 20 January 2022. The [132-page lecture notes](https://arxiv.org/pdf/2201.08309v1)
are dated 21 January 2022 and were developed for the fall 2021 applied
mathematics graduate course at UC Berkeley. Section and page references
below refer to that exact version.

Lin supplies the block-encoding interface, the coherent linear-combination
construction, and the idea of reducing matrix polynomial transformations
to one-qubit signal-processing sequences. The project adds the
disk-analytic power-dilation task, the coherent phase-bank estimator, and
the universal compression bounds. The [30-milestone map](MILESTONES.md)
organizes these into one learning story. The canonical scientific account
owns the exact theorem domains, constructions and proofs.

## Targeted reading from the single anchor

Follow the section numbers in the [lecture-notes PDF](https://arxiv.org/pdf/2201.08309v1);
there is no need to finish the entire course first.

| Project use | Lin (v1) sections | What to bring into this project |
|---|---|---|
| States, unitaries, registers and contractions (M01–M02) | §§1.1, 6.2 (pp. 7–10, 80–83) | Hilbert-space dimension, unitary evolution, projection, and the exact block-encoding definition. |
| Product, phase and Fourier operations (M03–M06) | §§1.3, 3.3, 6.2 (pp. 13–14, 45–47, 80–83) | Controlled circuits, finite Fourier orthogonality, compression and matrix product. Return-path analysis is supplied here. |
| Coherent sums (M07, M18) | §7.3, particularly Lemma 7.9 and Examples 7.14–7.15 (pp. 99–102) | Select and prepare oracles, compression of a coherent superposition of branches, and the cost of implementing those oracles. |
| Signal processing and matrix functions (M08–M09) | §§7.5–7.6 (pp. 105–114), §§8.1, 8.3 (pp. 119–120, 122–124) | Conventional QSP encodes polynomials by sequences of rotations; QSVT acts on singular values, not ordinary powers of a general nonnormal matrix. |
| Error and resource accounting (M10, M12, M17, M19–M20) | §§1.6, 1.7, 1.10 (pp. 19–25), §7.3 (pp. 99–102) | Linear accumulation of gate errors, queries versus primitive gates, and the cost of select and prepare. The matrix concentration step is supplied by the project. |
| Complete polynomial-dilation question (M11–M12, M23–M30) | §§6.2, 8.3 | Represent general matrices inside larger unitaries or Hermitian dilations. The project's exact quantifier order and lower probes are additional mathematics, not a theorem of these notes. |

The notes' conventional real-variable QSP is not the generalized unitary
signal processing (GQSP) used in the phase-bank circuit. GQSP is an
attributed imported theorem in the [coherent phase-bank account](../science/coherent-phase-bank.md);
the mathematical input is a bounded analytic polynomial on the unit disk.
The notes' Hermitian dilation of a matrix, in §8.3.3, is likewise a
different embedding from a unitary that preserves a sequence of ordinary
powers on compression.

## Notation and conventions

Lin usually labels the input dimension by a power of two. The project
allows a mathematical system of dimension $`d`$ and counts the dimension
and selector-qubit resources separately.

| Lin notation or convention | Project notation | Meaning |
|---|---|---|
| A scale-one block encoding of a matrix | $`U`$ with compression $`A`$ | A supplied exact scale-one block encoding; original encoding ancillas are counted separately. |
| $`\lvert0^m\rangle\otimes I`$ and its adjoint | The embedding $`J`$ and its adjoint | Inclusion of the designated block and compression back to it. |
| Quantum projector $`\Pi`$ | Signal-space projector $`P`$ | Projection onto the block where the encoded matrix lives. |
| Chebyshev or generalized singular-value function | Ordinary polynomial $`p(z)=\sum_{k=0}^L c_k z^k`$ | The present target is $`p(A)`$, not a singular-value transform. |
| LCU prepare and select operations | Uniform phase-bank register and controlled phase-twisted unitary | A coherent average of compressed polynomial blocks. |
| Circuit approximation error $`\epsilon`$ | $`\varepsilon`$ and failure probability $`\delta`$ | Operator-norm approximation and probability (over bank selection) of missing that approximation. |

A dimension bound and a qubit bound are different statements. A space of
dimension $`D`$ fits in $`\lceil\log_2D\rceil`$ qubits with
padding. A direct-sum bank of $`m`$ copies of a supplied device requires
$`\log_2m`$ selector qubits when the bank size is a power of two. Neither
number measures the required gate count, classical table size, or
postselection probability.

## Why one block encoding is not automatically a power dilation

Consider the one-dimensional contraction $`A=0`$ with supplied
block encoding $`U=X`$, the two-dimensional bit-flip matrix. The signal
space is spanned by $`\lvert0\rangle`$, and compression means taking
the upper-left entry.

```math
U=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\langle0\rvert U\lvert0\rangle=0,\qquad
\langle0\rvert U^2\lvert0\rangle=1.
```

The second number is zero as required by $`A=0`$. The third is not
the desired $`A^2=0`$. The device sends the signal outside the chosen
block and then returns it. Neither block encoding nor conventional LCU
alone removes that return path.

A phase twist marks the excursion. For a phase $`z`$ on the unit circle,
write

```math
V(z)=(P+z(I-P))U=\begin{pmatrix}0&1\\z&0\end{pmatrix}.
```

It is unitary for $`\lvert z\rvert=1`$. In this example the compression of its square
is simply $`z`$, so averaging the two phases $`1,-1`$ cancels the unwanted
return exactly. A general degree-two polynomial requires a full phase
grid with more than two nodes to cancel every possible coefficient
of positive degree. The two-phase illustration cancels this particular
matrix entry because only one unwanted frequency is present.

For a general signal block, every factor in a product of phase-twisted
unitaries carries either the signal projector with weight one or its
complement with weight $`z`$. The constant term is precisely the
product of signal-to-signal blocks; every excursion outside the block
has positive phase degree. Thus, on the signal subspace,

```math
J^\dagger V(z)^k J=A^k+\sum_{j=1}^{k}z^j B_{k,j}.
```

The constant Fourier coefficient of $`J^\dagger p(V(z))J`$ is $`p(A)`$.
Averaging over any equally spaced grid with more than $`L`$ phases
annihilates every positive frequency that can occur. This exact Fourier
representation is a starting identity; the new workspace question
begins when the full bank is replaced by a smaller one. See the
[coherent phase-bank account](../science/coherent-phase-bank.md).

## A coherent mean is not a mixture of output states

Section 7.3 of Lin's notes develops linear combination of unitaries with
a select operation and state preparation. In this project, the phases
select the device's twists. Let $`V_j=V(z_j)`$ and write

```math
W=\sum_{j=0}^{m-1}\lvert j\rangle\langle j\rvert\otimes V_j.
```

The polynomial of this direct sum is the direct sum of its polynomials.
A register prepared in the equal-amplitude bank state
$`\lvert s\rangle=m^{-1/2}\sum_j\lvert j\rangle`$, and projected back
onto that state, therefore yields the average block

```math
(\langle s\rvert\otimes J^\dagger)p(W)
(\lvert s\rangle\otimes J)
=\frac1m\sum_{j=0}^{m-1}J^\dagger p(V_j)J.
```

The polynomial of the bank unitary is implemented inside a larger
unitary by GQSP. The identity refers to the larger circuit's designated
block, not a physical instruction to apply the nonunitary polynomial
directly.

In the zero-contraction example with $`p(z)=z^2`$, each branch alone
gives a one-dimensional block of modulus one, but the coherent average
of the positive and negative phases is zero. Choosing a random branch and
forgetting it produces an incoherent mixture; that procedure cannot
realize cancellation of amplitudes as a zero block.

Why can the bank be small? The disk bound on the scalar polynomial
implies $`\lVert p(V_j)\rVert\le1`$ via the spectral theorem for
unitaries. This bounds each compressed random summand even for a
nonnormal $`A`$. Matrix concentration translates independent sampling
into an operator-norm estimate with logarithmic dependence on the signal
dimension. The phases are drawn once, classically, before running the
coherent circuit. The estimate controls all unit input vectors at once,
for the fixed $`A,p`$ pair.

The probability $`1-\delta`$ is over the bank draw, not a promise about
the measurement probability of the circuit's success flag. That flag's
probability on a particular input depends on the norm of the encoded
output. The [scientific account](../science/coherent-phase-bank.md)
charges controlled calls to the supplied block encoding, phase selection,
and approximation of rotations. If the supplied block is itself inexact,
the polynomial sensitivity to input error must also be included in the
operator error budget. The compression does not provide free
phase-table lookup or a bound on the cost of the supplied device.

## Why universality changes the question

The small-bank result quantifies over a polynomial chosen before
sampling the bank. A universal dilation instead fixes a unitary and an
isometry before a polynomial from the test class is chosen. Specialize
to the zero contraction on a $`d`$-dimensional space. Ordinary
polynomial evaluation then yields $`p(0)I_d`$. It may seem no dilation
is needed because this scalar is known. That would answer a different
question: the universal representation must compress the same
unitary's polynomial for every admissible test.

The scalar universal upper bound uses a large diagonal unitary whose
eigenvalues are roots of unity, together with an isometry into its
space. The uniform grid has the right normalized trace for every
polynomial in the bounded-degree class. Concentration for Gaussian
quadratic forms, finite approximating sets of polynomials and vectors,
and a final isometry normalization
translate that trace property into a simultaneous operator-norm bound.
This is an existence result, not an efficient compiler.

A stronger model allows polynomial coefficients to be matrices acting
on an additional system. Scalar compression tests every ordinary
polynomial separately; matrix-valued testing can probe many coefficients
coherently with an entangled vector. The proof in the
[universal dimension account](../science/universal-dimension.md) uses
the spectral vectors of the candidate unitary to construct a bounded
analytic matrix test. Positive trigonometric smoothing converts the test
to a finite-degree polynomial without losing the crucial separation.
A normalized maximally entangled vector converts the trace and
spectral-vector estimates into one operator-norm witness.

The matching upper construction uses a cyclic clock on $`L+1`$ time
positions times the $`d`$-dimensional signal. Compressing its nonzero
powers of degree at most $`L`$ gives zero. Every matrix-valued polynomial
of that degree therefore has exactly the required compressed value.
The common dilation retains that capability before any test is selected.

These arguments go beyond §8.3 of the lecture notes. They concern
ordinary powers, the order of choosing a dilation and a polynomial,
and the dimensional price of accommodating coherent tests. They do not
limit arbitrary polynomial-dependent algorithms.

## Put the resources together

Read the [model and comparisons](../science/model-and-comparisons.md) to
keep the three statements separate. For a fixed bounded analytic
polynomial and supplied block encoding, the phase bank has
$`m=O(\varepsilon^{-2}\log(d/\delta))`$ phases and
$`\log_2m`$ selector qubits; the coherent polynomial circuit uses
$`L`$ controlled calls for a polynomial of degree $`L`$.
For the zero contraction at fixed error $`0\lt \varepsilon\le1/4`$, the
universal scalar dilation requires total dimension
$`\Theta_{\varepsilon}(d+L)`$, and the matrix-coefficient test class
requires $`\Theta_{\varepsilon}(d(L+1))`$. These are different
resources with different quantifiers. The exact definitions, error ranges
and proof constants belong to the linked scientific pages.

The last milestones join these conclusions without turning a dimension
bound into a query lower bound, a successful random draw into a trial
outcome, or an existence proof into an efficient preparation circuit.
