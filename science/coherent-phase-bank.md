# Coherent phase-bank polynomial transformation

This section gives an oracle-level construction for a prescribed polynomial of a square, possibly nonnormal contraction. Its resource guarantee is probabilistic **at compilation**, not a probabilistic approximation on an individual quantum input.

## Model and theorem

Let $`A`$ act on a $`d`$-dimensional logical space, with $`\lVert A\rVert\leq 1`$. Supply a unitary $`U`$ and the standard block-encoding embedding $`J:|\psi\rangle\mapsto|0^a\rangle|\psi\rangle`$, so that $`J^\dagger UJ=A`$. Write $`P=JJ^\dagger`$ and $`Q=I-P`$ on the oracle space. Controlled forward calls to $`U`$ are available and each is charged; the construction does not call $`U^\dagger`$. We assume that the signal projector $`P`$ can be controlled using the all-zero test on the $`a`$ oracle ancillas.

Fix, before compilation, the supplied oracle $`U`$ and an analytic polynomial

```math
p(z)=\sum_{k=0}^{L}c_kz^k,\qquad
\max_{|z|=1}|p(z)|\leq 1.
```

The desired output is a unitary block encoding of $`p(A)`$ to additive operator-norm error $`\epsilon`$. This is not a request to estimate its matrix elements, nor to produce the normalized state $`p(A)|\psi\rangle`$ deterministically.

**Theorem (fixed-polynomial phase bank).** For $`0\lt \epsilon\leq 1`$ and $`0\lt \delta\lt 1`$, choose the power of two $`m`$ at least

```math
\frac{2+4\epsilon/3}{\epsilon^2}\log\frac{2d}{\delta}.
```

There is a randomized compiler using $`L`$ controlled forward calls to $`U`$, a bank of $`s=\log_2 m`$ additional qubits and one GQSP processing qubit. With probability at least $`1-\delta`$ over the compiler's choice of the phase bank, its exact-gate output block $`B`$ satisfies

```math
\lVert B-p(A)\rVert\leq\epsilon.
```

Here the bank and processing qubits are the additional encoding registers. Decomposing their controlled operations into elementary gates can require reusable scratch qubits, accounted for below. The theorem assumes a synthesized generalized quantum signal processing (GQSP) sequence for $`p`$, as in [Motlagh and Wiebe](https://arxiv.org/abs/2308.01501). It is a query and coherent-memory guarantee, not a bound on the classical cost of finding GQSP angles.

For fixed $`\epsilon`$ and $`\delta`$, the bank dimension is $`O(\log(2d))`$ and its qubit count is $`O(\log\log(2d))`$, regardless of polynomial degree. The other resources need not be degree independent. When the full root grid has fewer than $`m`$ entries, it is preferable to use every grid phase once: the expectation identity below then gives exact cancellation rather than sampling. Thus the bank offers a memory advantage over the degree-sized exact clock specifically when the degree is sufficiently large relative to the sampling bound.

## Tagging excursions outside the signal space

For a complex variable $`z`$, define

```math
V(z)=(P+zQ)U.
```

When $`|z|=1`$, $`V(z)`$ is unitary: the prefactor multiplies the complement of the signal space by a phase. For every $`k\geq 0`$ the compressed matrix $`J^\dagger V(z)^kJ`$ is an analytic polynomial of degree at most $`k`$. Its coefficient of $`z^0`$ is $`A^k`$, since at $`z=0`$ only the signal-space component survives each oracle application:

```math
J^\dagger V(0)^kJ=J^\dagger(PU)^kJ=A^k.
```

Thus displacement into the complement is tagged by a positive power of $`z`$. Averaging the tag over a full set of sufficiently many roots of unity suppresses every unwanted coefficient, without an intermediate measurement.

Let $`K=2^{\lceil\log_2(L+1)\rceil}`$ and take $`z`$ uniformly from the $`K`$-th roots of unity. For $`1\leq k\leq L`$, the discrete average of $`z^k`$ vanishes. It follows exactly, with no quadrature error, that

```math
X(z)=J^\dagger p(V(z))J,
\qquad
\mathbb E_z X(z)=p(A).
```

The spectral theorem for the unitary $`V(z)`$ and the bound on $`p`$ give $`\lVert X(z)\rVert\leq1`$ for every phase on the grid. This estimate does not require $`A`$ to be diagonalizable or its eigenvectors to be well conditioned. It also implies $`\lVert p(A)\rVert\leq 1`$.

## Coherent averaging

Draw $`m`$ phases $`z_j`$ independently from the above grid, with replacement. Use the bank in state

```math
|s_m\rangle=\frac{1}{\sqrt m}
\sum_{j=0}^{m-1}|j\rangle.
```

The reusable signal unitary on the bank and oracle space is

```math
W=\sum_{j=0}^{m-1}|j\rangle\langle j|\otimes V(z_j).
```

Each controlled call to $`W`$ factors into **one** controlled call to $`U`$, followed by the bank-selected phase operation. Since $`W`$ is unitary and $`p`$ is bounded on the circle, GQSP with one processing qubit and $`L`$ controlled calls to $`W`$ block-encodes $`p(W)`$ at normalization one. Prepare and unprepare the uniform bank with $`s`$ Hadamards each. The designated logical block of the resulting circuit is

```math
\begin{aligned}
B
&=(\langle s_m|\otimes J^\dagger)
p(W)(|s_m\rangle\otimes J)\\
&=\frac1m\sum_{j=0}^{m-1}X(z_j).
\end{aligned}
```

The last equality is a compression of one coherent circuit; it is not a classical mixture of states produced by separately applying $`p(V(z_j))`$. The sampled phase list is fixed and reused within the complete GQSP sequence. Re-randomizing the phase after each individual call would implement a different circuit and is not covered by this theorem.

## Operator-norm concentration

Let $`\mu=p(A)`$ and for any $`d`$-by-$`d`$ matrix $`Y`$ write its Hermitian dilation

```math
\mathcal D(Y)=
\begin{pmatrix}
0&Y\\
Y^\dagger&0
\end{pmatrix}.
```

The random self-adjoint matrices $`H_j=\mathcal D(X(z_j)-\mu)`$ are independent and mean zero. They have norm at most $`2`$. Moreover,

```math
\mathbb E[(X-\mu)(X-\mu)^\dagger]
=\mathbb E[XX^\dagger]-\mu\mu^\dagger
\preceq I,
```

and similarly $`\mathbb E[(X-\mu)^\dagger(X-\mu)]\preceq I`$. Because the square of a Hermitian dilation is block diagonal, $`\lVert\sum_j\mathbb E H_j^2\rVert\leq m`$.

Apply the self-adjoint matrix Bernstein inequality in dimension $`2d`$ with norm bound $`2`$, variance parameter $`m`$, and threshold $`m\epsilon`$; see [Tropp, 2012](https://arxiv.org/abs/1004.4389). Since the maximum eigenvalue of $`\mathcal D(Y)`$ is $`\lVert Y\rVert`$, this yields

```math
\Pr\big[\lVert B-p(A)\rVert\geq\epsilon\big]
\leq
2d\exp\left(
-\frac{m\epsilon^2}{2+4\epsilon/3}
\right).
```

The stated choice of $`m`$ makes the right-hand side at most $`\delta`$. The guarantee is uniform over logical input states of that fixed oracle. In particular, after a good bank is chosen the same circuit may be reused without sampling again. The compiler does not generally provide a classical certificate that a particular bank is good.

For $`q`$ specified polynomials of degree at most $`L`$ and bounded by one on the circle, a union bound gives a single bank that works for every member of that finite family with probability at least $`1-\delta`$ if the logarithm in the bank-size bound is replaced by $`\log(2dq/\delta)`$. Taking the family to be the powers $`p_k(z)=z^k`$ for $`1\leq k\leq L`$ gives approximate powerwise regularity at a bank cost logarithmic in $`L`$ in dimension, or doubly logarithmic in $`L`$ in qubit count (at fixed $`d`$, $`\epsilon`$, and $`\delta`$).

This finite-family statement does not allow the polynomial to be chosen adversarially after the phase bank is revealed. That is a different universality question.

## Gate, memory and precision accounting

In the ideal-gate model, there are $`a+s+1`$ nonlogical encoding qubits, $`L`$ controlled calls to the original oracle, $`L`$ controlled applications of the selected phase operation, $`L+1`$ GQSP processing rotations, and the bank preparation and unpreparation. The circuit is forward-only in the given controlled-oracle model. If controlled access is not available, it is an additional assumption rather than a free operation obtained from an arbitrary unknown unitary.

The bank's $`m`$ sampled root indices each have $`\log_2 K`$ classical bits. Although the number of coherent bank qubits does not grow with degree, the classical list and phase precision can. The root grid is chosen only to make the discrete expectation exact; the compiler does not prepare a coherent register of dimension $`K`$.

A direct elementary implementation of a selected phase is as follows.

1. Compute the predicate that the original $`a`$ oracle ancillas are **not** all zero into one temporary flag.
2. For each sampled index $`j`$, compute the conjunction of that flag, the GQSP control and the equality of the bank to $`j`$. Apply the phase $`z_j`$ conditioned on that conjunction, and uncompute it.
3. Uncompute the original predicate flag.

With standard Toffoli chains this uses $`O(a+m(s+1))`$ Toffoli gates and $`m`$ elementary phase rotations per controlled phase operation, with $`O(a+s)`$ reusable clean work qubits. This conservative explicit implementation does not require QRAM or an uncharged table lookup. Other multiplexor decompositions can reduce the selector cost; none is assumed in the theorem's query claim.

For finite synthesis precision, split the final target error into sampling and circuit-synthesis budgets, as well as input error if applicable. For example, for an exact input oracle and target error $`\eta`$, take sampling error $`\epsilon=\eta/2`$ and require total operator-norm synthesis error at most $`\eta/2`$. The direct implementation has $`O(L(m+1)+1)`$ continuous elementary rotations in the ideal circuit (including decomposition of each processing-qubit rotation). If $`R`$ such rotations are each synthesized with error at most $`\eta/(2R)`$, with the relevant relative phases preserved, a telescoping bound on the product of unitaries gives synthesis error at most $`\eta/2`$. If the controlled oracle is also approximate in operator norm, its $`L`$ call errors are charged to the synthesis budget by the same telescoping argument.

For a Clifford+T implementation, standard single-qubit rotation synthesis, such as the [Ross--Selinger Z-rotation method](https://arxiv.org/abs/1403.2975), can be used on a decomposition into elementary rotations, with known global phases tracked consistently (especially if the output itself will be controlled). This adds precision-dependent gate overhead. The circuit saves bank qubits relative to a degree-sized exact clock in the relevant large-degree regime; it does not automatically save total elementary or fault-tolerant gates.

## Approximate input encodings and application success

The exact expectation identity uses the actual compression $`\widetilde A=J^\dagger UJ`$. When the supplied oracle has $`\lVert\widetilde A-A\rVert\leq\epsilon_0`$ rather than equality, it approximates $`p(\widetilde A)`$, not directly $`p(A)`$. For contractions $`A`$ and $`\widetilde A`$, telescoping the powers and using Parseval's identity for $`p`$ yields

```math
\begin{aligned}
\lVert p(\widetilde A)-p(A)\rVert
&\leq\epsilon_0\sum_{k=1}^{L}k|c_k|\\
&\leq\epsilon_0
\left(L(L+1)(2L+1)/6\right)^{1/2}.
\end{aligned}
```

Consequently the total block-encoding error is bounded by the sum of this input-error term, the sampling error and the circuit-synthesis error. We do not claim that fixed precision in the input block is sufficient as the degree grows.

A block encoding is an operator-level result, not a deterministic implementation of a nonunitary map on every state. For a particular input state, accepting the designated ancilla outcome has probability $`\lVert B|\psi\rangle\rVert^2`$. The norm of $`p(A)|\psi\rangle`$ may be small; any later normalized-state preparation or amplitude-amplification protocol must account for its success and oracle costs separately. Compiler confidence $`1-\delta`$ is unrelated to this physical acceptance probability.

## Relation to regular block encodings

[Gutiérrez, Laneve and Sanz](https://arxiv.org/abs/2604.19688) use an exact regular block encoding, whose powers up to degree $`L`$ compress to those of the target contraction. Their clock-like construction, equivalent to exact discrete tag cancellation, uses a register of dimension proportional to $`L`$. The phase bank samples tags coherently rather than storing that entire cancellation register. Matrix concentration then controls the particular polynomial image directly, avoiding an error estimate obtained by summing worst-case errors of individual powers. It is not an exactly regular dilation, nor is it automatically accurate for every bounded polynomial chosen later.

The closest ingredients -- exact polynomial-processing circuits, concentration of matrix means, and finite unitary power dilations -- are established tools. The resource question is how they interact when one compares a fixed transformation, a bank shared across specified transformations, and a dilation that must work for every scalar or coherent matrix-valued polynomial test. See the other science sections for those distinct information-theoretic contracts and their dimensional limits.
