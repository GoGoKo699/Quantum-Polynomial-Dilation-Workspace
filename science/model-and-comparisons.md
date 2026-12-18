# Model and comparisons

## 1. Supplied block encoding and target

Let the data register have Hilbert space $`\mathcal H=\mathbb C^d`$. Let $`A`$ be a contraction on $`\mathcal H`$, so $`\|A\|\leq 1`$. No Hermiticity, normality, or diagonalizability is assumed. A unitary $`U`$ on the data register and an $`a`$-qubit ancilla register is supplied, with an **exact, unit-normalized block encoding**

```math
J^\dagger UJ=A,\qquad J|\psi\rangle=|0^a\rangle\otimes|\psi\rangle,\qquad P=JJ^\dagger.
```

Here $`J`$ is an isometry and $`P`$ is the projector onto the signal subspace. The identity on the data space is implicit in $`P=|0^a\rangle\langle0^a|\otimes I_d`$. If an application supplies a block encoding normalized by a factor $`\alpha`$, this model concerns its contraction $`A/\alpha`$ instead; the polynomial must be rescaled accordingly. The cost of manufacturing the supplied block encoding from another data-access model is not analyzed here.

We charge calls to **controlled-$`U`$**, assuming that this access is supplied rather than inferring it from an uncontrolled black box. The target is a scalar analytic polynomial

```math
p(z)=\sum_{k=0}^{L} c_k z^k,\qquad \max_{|z|\leq 1}|p(z)|\leq1,
```

of degree at most $`L`$, where $`L`$ is a positive integer. For the phase-bank approximation take $`0\lt\varepsilon\leq1`$ and $`0\lt\delta\lt1`$. The confidence parameter is used only for randomized constructions. The constant-polynomial case requires no signal query. We seek an output unitary $`R`$ with a specified clean ancillary state and resulting top block $`\widetilde p_A`$ satisfying

```math
\|\widetilde p_A-p(A)\|\leq\varepsilon.
```

The norm is the induced Euclidean operator norm throughout. The error is on a coherent linear map, not on a particular matrix element, state, or classical estimate. Applying the block to an input and measuring the ancillas in the specified clean state implements its action with the corresponding state-dependent success probability. The construction makes no general lower bound on that probability. A random failure probability $`\delta`$ in the phase-bank design is distinct from this heralding probability.

In particular, this is evaluation of the analytic **matrix polynomial** $`p(A)`$. For a Jordan block $`A=\lambda I+N`$ with $`N^s=0`$, this polynomial is $`\sum_{k=0}^{s-1}p^{(k)}(\lambda)N^k/k!`$; an eigenvalue-by-eigenvalue description alone would lose these terms. Ordinary singular-value transformation of a nonnormal matrix need not equal this operation.

## 2. Exact clock and its phase representation

Direct use of the supplied block encoding is insufficient for powers. For example,

```math
J^\dagger U^2J=A^2+J^\dagger U(I-P)UJ.
```

The second term allows amplitude that has left the signal subspace to return on a later query. The established solution of Gutiérrez, Laneve and Sanz [1, Theorems 2 and 5 and Appendix C] introduces a finite clock. For a power of two $`K\gt L`$, let $`S_K|t\rangle=|(t+1)\bmod K\rangle`$ be its cyclic incrementer and define

```math
W_{\mathrm{clk}}=\bigl(I_K\otimes P+S_K\otimes(I-P)\bigr)(I_K\otimes U).
```

Preparing the clock in $`|0\rangle`$ and compressing back to this clock state and the original signal subspace gives $`A^k`$ for $`0\leq k\leq L`$. Indeed, each departure into the complement contributes a positive clock increment, and fewer than $`K`$ steps cannot wrap a leaked amplitude back into the successful block. Consequently, this one clock construction handles **all** polynomials of degree at most $`L`$ exactly by linearity; it uses $`\log_2 K`$ additional clock qubits. We use the sufficient choice $`K\gt L`$ to avoid endpoint bookkeeping. Reference [1] also establishes the endpoint power $`k=K`$ by using the fact that a wrap on the final increment remains in the original ancillary complement.

Diagonalizing the clock gives the equally useful phase representation. Define

```math
V(z)=(P+z(I-P))U,\qquad |z|=1,
```

and $`\omega=\exp(2\pi i/K)`$. The clock becomes a direct sum of $`V(\omega^j)`$, with the clean clock state mapped to a uniform superposition. In particular,

```math
\frac{1}{K}\sum_{j=0}^{K-1} J^\dagger p(V(\omega^j))J=p(A).
```

Equivalently, each compressed power $`J^\dagger V(z)^k J`$ is a polynomial in $`z`$ of degree at most $`k`$, and its constant term is $`A^k`$. The Fourier grid annihilates all nonconstant coefficients up to degree $`L`$. The unitary phase representation is inherited from the clock construction in [1, Appendix D]; it is not introduced as a new exact dilation here.

## 3. Three different approximation promises

The quantifier order changes the problem, independently of how quantum operations are implemented.

### 3.1 Fixed target or predetermined finite family

For each fixed input block encoding and each fixed scalar polynomial $`p`$ obeying the disk norm bound, choose a classical random phase table. The phase-bank theorem uses $`m=O(\varepsilon^{-2}\log(d/\delta))`$ entries, rounded up to a power of two, and establishes

```math
\Pr\left[\left\|\frac{1}{m}\sum_{j=0}^{m-1}J^\dagger p(V(z_j))J-p(A)\right\|\leq\varepsilon\right]\geq1-\delta.
```

The entries are independent uniform samples from the exact clock grid. A bank defines a single reusable unitary with selector $`j`$ in coherent superposition. Generalized quantum signal processing (GQSP) [2], applied to that unitary, together with preparation and unpreparation of the selector, produces a **coherent** block of the empirical average. It is not an ensemble of separately executed circuits whose classical output statistics are averaged. There are $`L`$ controlled-signal queries, and hence at most $`L`$ calls to the supplied controlled-$`U`$. The phase selector has $`\log_2 m`$ qubits; the original $`a`$ signal ancillas, a GQSP qubit, the classical phase list of $`m\log_2 K`$ bits and the cost of preparing, implementing, and synthesizing the gates are accounted for separately. There is no QRAM or free phase-table lookup.

If the family $`p_1,\ldots,p_F`$ of bounded scalar polynomials is known **before** the phase table is drawn, the same bank can be valid for every member with failure probability at most $`\delta`$ by a union bound with $`m=O(\varepsilon^{-2}\log(dF/\delta))`$. For example, the family of monomials $`1,z,\ldots,z^L`$ yields simultaneous approximate-power tests; at fixed $`d,\varepsilon,\delta`$ it costs only $`O(\log\log(L+2))`$ selector qubits. This does not imply an equally accurate guarantee for every bounded polynomial. If monomials are accurate to $`\eta`$, linearity only gives an error bounded by $`\eta\sum_k|c_k|\leq\eta\sqrt{L+1}`$ for a general disk-bounded polynomial (Parseval's identity). In particular, the fixed-target concentration bound cannot be applied to a polynomial selected after inspecting the sampled bank.

### 3.2 Scalar-universal reusable dilation

Here we change the model from circuits implementing a specified target to the size of a **common representation**. A unitary $`D`$ on $`\mathbb C^M`$ and an isometry $`E:\mathbb C^d\to\mathbb C^M`$ must be chosen once, given $`A,L,\varepsilon`$, before any scalar polynomial is selected. The guarantee is

```math
\sup_{\substack{\deg p\leq L\\ \|p\|_\infty\leq1}}\|E^\dagger p(D)E-p(A)\|\leq\varepsilon.
```

The supremum norm is on the closed unit disk (equivalently its boundary). The isometry is not required to append a tensor-product clean register, and $`M`$ counts total Hilbert-space dimension, not additional qubits. Thus this model allows abstract reusable dilations more general than a particular supplied block-encoding circuit.

For the special contraction $`A=0_d`$ and fixed $`0\lt\varepsilon\leq1/2`$, this minimum total dimension scales as $`\Theta_\varepsilon(d+L)`$. The scalar upper bound is an existence statement using normalized Gaussian random embeddings; it supplies neither an efficient circuit implementation of $`E,D`$ nor a lower bound against a target-dependent algorithm. The guarantee is stronger than separately testing a prescribed list, because a violating scalar polynomial may depend on the chosen pair $`(D,E)`$.

### 3.3 Matrix-universal reusable dilation

To require stability in a further coherent coefficient register of dimension $`r`$, let

```math
Q(z)=\sum_{k=0}^L C_k z^k,\qquad C_k\in\mathbb C^{r\times r},\qquad \max_{|z|\leq1}\|Q(z)\|\leq1.
```

Define $`Q(D)=\sum_k C_k\otimes D^k`$, and similarly $`Q(A)=\sum_k C_k\otimes A^k`$. In the [universal dimension analysis](universal-dimension.md) the abstract pair $`(D,E)`$ is denoted $`(U,V)`$ and the data factor precedes the coefficient factor. A tensor swap identifies the two conventions exactly, so their norms and dimensions agree. The **complete**, or matrix-universal, requirement on the very same pair $`(D,E)`$ is

```math
\bigl\|(I_r\otimes E^\dagger)Q(D)(I_r\otimes E)-Q(A)\bigr\|\leq\varepsilon
```

for every positive integer $`r`$ and every admissible $`Q`$. Scalar universality is the restriction $`r=1`$. The lower bound proved here already needs only the test size $`r=d`$. At $`A=0_d`$, $`0\lt\varepsilon\leq1/2`$, the minimum total dilation dimension is $`\Theta(d(L+1))`$, with absolute constants uniform over this error interval. This dimension does **not** include the test coefficient register; that external register is an explicit resource of the stronger testing model.

The matrix-polynomial promise is a substantially stronger mathematical requirement than scalar GQSP on a unitary signal. No implementation of matrix-valued GQSP, and no general circuit lower bound for it, is asserted by this result.

## 4. What the comparison establishes

| Task, with its actual promise | Supported resource conclusion | Necessary qualification |
| --- | --- | --- |
| Exact regular clock [1] for all degree-$`L`$ scalar polynomials | $`O(\log(L+1))`$ extra clock qubits and at most $`L`$ controlled input calls for the corresponding scalar transformation | Exact for an exact supplied block encoding; polynomial-phase synthesis is a separate cost |
| Fixed scalar target, sampled coherent bank | $`O(\log(\varepsilon^{-2}\log(d/\delta)))`$ extra selector qubits and at most $`L`$ controlled input calls | High-probability bound for the target fixed before the draw; explicit table and gate costs |
| Predetermined family of $`F`$ scalar targets | $`O(\log(\varepsilon^{-2}\log(dF/\delta)))`$ selector qubits | One bank succeeds for the given list, not for all possible bounded polynomials |
| Scalar universal pair $`(D,E)`$ at $`A=0_d`$ | $`\Theta_\varepsilon(d+L)`$ total dimension | Fixed error; upper bound is existential; pair independent of the requested polynomial |
| Matrix universal pair $`(D,E)`$ at $`A=0_d`$ | $`\Theta(d(L+1))`$ total dimension | Constants uniform over $`0\lt\varepsilon\leq1/2`$; test coefficient dimension $`d`$ suffices for the lower bound |

These quantities are not all instances of one resource measure. For example, the exact regular construction started from a unitary on dimension $`2^a d`$ and an extra clock, whereas the universal-dimension problem optimizes over **all** abstract dilations, not just ones derived from that supplied unitary. If physically embedded in qubits, dimension $`M`$ requires at least $`\lceil\log_2 M\rceil`$ qubits, but a generic dimension bound is not an efficient compiler.

The useful regime for the sampled phase register is when $`m`$ is substantially smaller than $`K`$. At fixed system dimension, error and confidence, the selector width is independent of the polynomial degree, unlike the exact clock. For large $`d`$, high precision or short polynomials, the original clock may be preferable; its deterministic exactness and structured implementation remain valuable. Neither guarantee by itself establishes an end-to-end time or fault-tolerant gate-count advantage. Phase-table multiplexing and GQSP phase synthesis must be included in such a comparison.

A useful check on the universal problem is its known exact version. An exact finite-degree unitary dilation of a contraction $`A`$ exists in dimension $`d+L\,\mathrm{rank}(I-A^\dagger A)`$, [3, Theorem 1.3]. This dimension is minimal: for any exact $`L`$-power dilation, put $`F_j=D^jE`$. The residuals $`F_j-F_{j-1}A`$ for $`1\leq j\leq L`$ are orthogonal to all preceding $`F_i`$, and each has Gram matrix $`I-A^\dagger A`$. Their independent contributions to the span force the stated dimension. Exact scalar-power reproduction automatically extends to arbitrary matrix coefficients by tensoring and linearity. In particular, for $`A=0_d`$ the cyclic shift on $`L+1`$ copies of the data space, compressed to one copy, has exact dimension $`d(L+1)`$. Its first $`L`$ positive powers have zero signal block. This inherited upper bound matches the new matrix-universal dimension lower bound at fixed error. The approximate scalar compression, by contrast, can be much smaller than this exact requirement.

The $`A=0_d`$ example deliberately isolates the dimension of a reusable representation: for a specified individual $`p`$, evaluating $`p(0_d)=p(0)I_d`$ directly is elementary. The obstruction does not apply to that task or to unrestricted polynomial-dependent circuits. We do not prove analogous optimal universal dimensions for every contraction.

## 5. Relationship to the literature and limits

- Gutiérrez, Laneve and Sanz [1] give finite regular block encoding and scalar polynomial evaluation by GQSP for arbitrary square matrices. Their exact clock, and its Fourier phase description, are the baseline for the fixed-target phase bank. Their Lemma 4 also treats amplification of an input block-encoding approximation; here the starting block encoding is exact, so there is no assumed robustness to input-oracle error.
- Classical finite-dimensional dilation results [3] and the more general finite-dimensional subspace formulation of dilation theory [4] already explain exact polynomial compression. This work's dimension question concerns additive error, the order of quantification over bounded analytic polynomials, and the distinction between scalar and complete approximation. It does not claim a new exact Sz.-Nagy dilation theorem.
- Randomized matrix processing [5] samples terms in matrix-function approximations to estimate quantities via hybrid quantum-classical routines. Stochastic QSP [6] chooses a probabilistic mixture of polynomials to approximate an average quantum channel with reduced query cost. The sampled phase bank here instead compresses coherent clock sectors for a fixed matrix polynomial, yielding one unitary block encoding of an empirical operator average. The errors, outputs and charged objectives are different.
- Generalized QSP [2] supplies the scalar polynomial synthesis primitive; it is not a new theorem of this work. The concentration argument uses bounded matrices [7]. The universal-dilation obstructions complement those algorithmic tools rather than restricting all possible ways of evaluating analytic matrix functions.

Other restrictions matter: the analytic polynomials are bounded on the **whole disk**, not just on the eigenvalues of $`A`$; the result does not treat rational or nonanalytic functional calculus without additional estimates. The finite-precision phase implementation must be budgeted within the desired operator error. No state preparation, normalized-output guarantee, hardware-specific controlled-oracle cost, quantum advantage or optimality of the sampled-bank size is presumed. The resource bounds isolate the specified phase-register and reusable-dilation models, and do not claim unrestricted algorithmic optimality.

## References

See also the [annotated related work](../references/RELATED_WORK.md) and [BibTeX records](../references/references.bib).

1. X. Gutiérrez, L. Laneve and M. Sanz, *Quantum Eigenvalue Transformations for Arbitrary Matrices*, Phys. Rev. Research **8**, L042017 (2026), [DOI](https://doi.org/10.1103/sm6w-5ttl), [arXiv:2604.19688v2](https://arxiv.org/abs/2604.19688v2), [full text](https://arxiv.org/html/2604.19688v2). The relevant baseline is Theorems 2 and 5, Lemma 4, and Appendices C–D.
2. D. Motlagh and N. Wiebe, *Generalized Quantum Signal Processing*, PRX Quantum **5**, 020368 (2024), [DOI](https://doi.org/10.1103/PRXQuantum.5.020368).
3. E. Levy and O. M. Shalit, *Dilation theory in finite dimensions: The possible, the impossible and the unknown*, Rocky Mountain J. Math. **44**, 203–221 (2014), [DOI](https://doi.org/10.1216/RMJ-2014-44-1-203), [full text](https://galaxy.agh.edu.pl/~rudol/Operat/Dilations_fin_dim.pdf), especially Theorem 1.3.
4. M. Hartz and M. Lupini, *Dilation theory in finite dimensions and matrix convexity*, Israel J. Math. **245**, 39–73 (2021), [DOI](https://doi.org/10.1007/s11856-021-2202-5), [arXiv:1910.03549](https://arxiv.org/abs/1910.03549). See the finite-dimensional exact dilation formulation.
5. A. Tosta, T. de Lima Silva, G. Camilo and L. Aolita, *Randomized semi-quantum matrix processing*, npj Quantum Information **10**, 93 (2024), [DOI](https://doi.org/10.1038/s41534-024-00883-0).
6. J. M. Martyn and P. Rall, *Halving the cost of quantum algorithms with randomization*, npj Quantum Information **11**, 47 (2025), [DOI](https://doi.org/10.1038/s41534-025-01003-2).
7. J. A. Tropp, *User-friendly tail bounds for sums of random matrices*, Foundations of Computational Mathematics **12**, 389–434 (2012), [DOI](https://doi.org/10.1007/s10208-011-9099-z).
