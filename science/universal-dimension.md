# Polynomial-uniform dilation dimension

[Scientific overview](README.md) · [Model and comparisons](model-and-comparisons.md)

A unitary that approximates several individual powers need not approximate every bounded polynomial in those powers at the same accuracy. There is a further distinction between scalar polynomials, whose coefficients are complex numbers, and matrix-valued polynomials, whose coefficients act on an additional coherent register. The zero contraction already separates these two uniform approximation requirements.

## 1. Two uniform contracts

Let the signal space be $`\mathbb C^d`$, with target $`A=0_d`$. Let $`V:\mathbb C^d\to\mathbb C^M`$ be an isometry and $`U`$ a unitary on $`\mathbb C^M`$. The same pair $`(U,V)`$ must work for every subsequent polynomial. The charged dilation dimension $`M`$ includes the signal space.

For a scalar analytic polynomial $`p(z)=\sum_{k=0}^L a_k z^k`$, write

```math
\|p\|_{\infty}=\max_{|z|\le 1}|p(z)|,
\qquad p(A)=p(0)I_d.
```

The **scalar contract** at tolerance $`\varepsilon`$ is

```math
\sup_{\deg p\le L,\ \|p\|_{\infty}\le 1}
\|V^\dagger p(U)V-p(0)I_d\|\le\varepsilon.
```

For a matrix-valued polynomial $`Q(z)=\sum_{k=0}^L C_kz^k`$ with $`s`$-dimensional coefficient space, define

```math
Q[U]=\sum_{k=0}^L U^k\otimes C_k,
\qquad \|Q\|_{\infty}=\max_{|z|\le1}\|Q(z)\|.
```

The **complete contract** requires, for every finite $`s`$ and every such $`Q`$ of degree at most $`L`$ and norm at most one,

```math
\|(V^\dagger\otimes I_s)Q[U](V\otimes I_s)
  -I_d\otimes C_0\|\le\varepsilon.
```

The complete contract is stronger than testing a scalar polynomial on an entangled input: the scalar operator norm already permits an untouched reference, whereas $`C_k`$ in the complete contract can act nontrivially and differently on the coefficient register for each power. This is a uniform functional-calculus requirement. It is not a claim that every matrix-valued polynomial is realized by a specified single-qubit signal-processing circuit.

Denote the minimum admissible dimensions by $`M_{\mathrm{sc}}(d,L,\varepsilon)`$ and $`M_{\mathrm{co}}(d,L,\varepsilon)`$, respectively.

**Theorem 1 (scalar versus complete dimension).** For integers $`d,L\ge1`$ and fixed $`0\lt \varepsilon\le1/2`$,

```math
M_{\mathrm{sc}}(d,L,\varepsilon)
=\Theta_{\varepsilon}(d+L),
\qquad
M_{\mathrm{co}}(d,L,\varepsilon)
=\Theta(d(L+1)).
```

The constants in the complete order can be chosen uniform over $`0\lt \varepsilon\le1/2`$. The scalar upper bound holds in the more explicit form

```math
M_{\mathrm{sc}}(d,L,\varepsilon)
\le \left\lceil C\varepsilon^{-2}
\big[d+(L+1)\log(C/\varepsilon)\big]\right\rceil
```

for an absolute constant $`C`$. The lower bounds do not require any particular eigenbasis, dilation circuit, multiplicity pattern or random construction. The complete lower bound already uses coefficient dimension $`s=d`$.

At fixed accuracy and $`d=L`$ the required dimension is linear in $`d`$ under scalar testing but quadratic under complete testing. No gate-complexity lower bound follows from this dimension result. In a qubit embedding, dimension $`M`$ needs $`\lceil\log_2 M\rceil`$ qubits, and the encoding and known gates must be accounted for separately. These abstract dimension bounds do not restrict the oracle realization of the supplied unitary in the separate phase-bank model.

## 2. A common dilation for all scalar polynomials

We construct a random isometry into a space of dimension of order $`d+L`$ at fixed error; the unitary itself can be diagonal with prescribed roots of unity. No fresh randomness or change of encoding is needed when the later polynomial is selected.

### 2.1. Temporary Gaussian embedding

Choose $`M>L`$ and let $`\zeta_j=e^{2\pi i j/M}`$, $`j=0,\ldots,M-1`$. Set

```math
U=\mathrm{diag}(\zeta_0,\ldots,\zeta_{M-1}).
```

Draw independent standard complex Gaussian column vectors $`g_j\in\mathbb C^d`$ (each coordinate has density $`\pi^{-1}e^{-|z|^2}`$). Define the temporary embedding $`V_0`$ by its rows $`g_j^\dagger/\sqrt M`$. Then

```math
B_p=\frac1M\sum_j p(\zeta_j)g_jg_j^\dagger-p(0)I_d
=V_0^\dagger p(U)V_0-p(0)I_d.
```

The roots exactly average all nonconstant powers of degree at most $`L`$, hence

```math
\frac1M\sum_j p(\zeta_j)=p(0),
\qquad \mathbb E B_p=0.
```

For a fixed unit vector $`x\in\mathbb C^d`$, the quantities $`X_j=|g_j^\dagger x|^2`$ are independent mean-one exponential random variables, so

```math
x^\dagger B_p x=\frac1M\sum_j p(\zeta_j)(X_j-1).
```

For real $`a`$ with $`|a|\le1`$ and $`|t|\le1/2`$, the logarithmic series gives

```math
\log\mathbb E\,e^{ta(X_j-1)}
=-ta-\log(1-ta)\le t^2a^2\le t^2.
```

For real weights $`a_j`$ bounded by one, multiplication of these moment bounds and the exponential Markov inequality (using $`t=u/2`$ and its negative) give

```math
\Pr\left(
\left|\frac1M\sum_j a_j(X_j-1)\right|>u
\right)
\le2e^{-Mu^2/4},
\qquad 0\lt u\le1.
```

Applying this to real and imaginary parts of the weights $`p(\zeta_j)`$ yields, whenever $`\|p\|_{\infty}\le1`$,

```math
\Pr(|x^\dagger B_px|>u)\le4e^{-Mu^2/8},
\qquad 0\lt u\le1.
```

### 2.2. One draw works for the whole polynomial ball

The real dimension of the complex polynomial space of degree at most $`L`$ is $`2(L+1)`$. Its unit ball in the supremum norm has an $`\eta`$-net contained in the ball of size at most $`(1+2/\eta)^{2(L+1)}`$. Indeed, take a maximal $`\eta`$-separated subset, put disjoint radius-$`\eta/2`$ balls around its points, and bound their total volume by that of the containing radius-$`1+\eta/2`$ ball. Add the constant polynomial $`1`$ to the net if necessary. Also take a Euclidean $`1/8`$-net $`\mathcal N`$ of the unit vector sphere in $`\mathbb C^d`$ with at most $`17^{2d}`$ points, using the same packing argument.

For any matrix $`B`$, define its numerical radius

```math
w(B)=\sup_{\|x\|=1}|x^\dagger Bx|.
```

Since both Hermitian parts $`(B+B^\dagger)/2`$ and $`(B-B^\dagger)/(2i)`$ have norm at most $`w(B)`$, we have $`\|B\|\le 2w(B)`$. Approximating a unit vector by a net point changes its quadratic form by at most $`2\|B\|/8\le w(B)/2`$. Consequently

```math
\|B\|\le4\max_{x\in\mathcal N}
|x^\dagger Bx|.
```

Set $`\eta=\varepsilon/32`$ and $`u=\varepsilon/16`$. A union bound over the two nets and the concentration estimate shows that, with positive probability,

```math
\|B_q\|\le\varepsilon/4
\quad\text{for every polynomial net point }q,
```

provided

```math
4\cdot17^{2d}
\left[1+(1+64/\varepsilon)^{2(L+1)}\right]
e^{-M\varepsilon^2/2048}\lt 1.
```

A sufficiently large absolute constant in the dimension bound of Theorem 1 ensures this inequality, as well as $`M>L`$ and $`M\ge d`$.

Fix one successful draw. In particular, for $`S=V_0^\dagger V_0`$ the event at $`q=1`$ gives $`\|S-I_d\|\le\varepsilon/4`$. For an arbitrary polynomial $`p`$ in the ball choose a net point $`q`$ with $`\|p-q\|_{\infty}\le\eta`$. Since $`U`$ is unitary,

```math
\|B_p-B_q\|\le(\|S\|+1)\eta\le 3\eta.
```

Thus for the entire polynomial ball, simultaneously,

```math
\|B_p\|\le\varepsilon/4+3\varepsilon/32
=11\varepsilon/32.
```

### 2.3. Enforce the exact isometry constraint

The matrix $`S`$ is strictly positive and we may define $`V=V_0S^{-1/2}`$. This is a single fixed, exact isometry. For every scalar polynomial in the ball,

```math
V^\dagger p(U)V-p(0)I_d
=S^{-1/2}\big[B_p-p(0)(S-I_d)\big]S^{-1/2}.
```

Its norm is at most

```math
\frac{11\varepsilon/32+\varepsilon/4}{1-\varepsilon/4}
\le\frac{19}{24}\varepsilon\lt \varepsilon,
\qquad 0\lt \varepsilon\le1.
```

This proves the scalar upper bound. The Gaussian draw supplies an existence proof with a success event of positive probability; an efficient deterministic compiler and certificate for arbitrary large $`L,d`$ are not asserted. The embedding is independent of the later polynomial. If the model requires a fixed computational signal subspace, complete $`V`$ to a unitary basis change once and absorb that change into $`U`$. Padding to a power of two preserves the compression.

## 3. Lower bound: a bounded polynomial can test the dilation's spectrum

The argument below constructs a polynomial after the candidate pair $`(U,V)`$ has been fixed, as required for a worst-case uniform guarantee. It applies with matrix coefficients acting on a $`d`$-dimensional system. Applying the same reasoning with a one-dimensional signal space proves the scalar lower bound.

### 3.1. Spectral rows and their null directions

Diagonalize the candidate unitary in an orthonormal basis $`\{|e_j\rangle\}_{j=1}^M`$,

```math
U=\sum_{j=1}^{M}\zeta_j |e_j\rangle\langle e_j|,
\qquad w_j=V^\dagger |e_j\rangle,
\qquad \sum_{j=1}^M w_jw_j^\dagger=I_d.
```

Repeated eigenvalues are permitted; every eigenvector contributes a row. Fix a radius $`0\lt r\lt 1`$ and form scalar Blaschke factors

```math
b_j(z)=\frac{r-\overline{\zeta_j}z}
{1-r\overline{\zeta_j}z}.
```

They satisfy $`|b_j(z)|\le1`$ on the disk, $`b_j(r\zeta_j)=0`$ and $`b_j(0)=r`$. Explicitly, subtracting the squared numerator from the squared denominator gives $`(1-r^2)(1-|z|^2)\ge0`$.

Start with the matrix-valued analytic function $`F_0(z)=I_d`$. For each $`j`$, let $`P_j`$ be the orthogonal projection onto the span of $`F_{j-1}(r\zeta_j)w_j`$; let $`P_j=0`$ if that vector vanishes. Define

```math
F_j(z)=\big[I_d+(b_j(z)-1)P_j\big]F_{j-1}(z).
```

These are products of elementary Blaschke–Potapov factors: each factor acts as $`b_j(z)`$ on the projection range and as the identity elsewhere. Its norm is at most one. Left multiplication kills the required vector while keeping all earlier zeros. Therefore $`F=F_M`$ obeys

```math
\|F(z)\|\le1\quad(|z|\le1),
\qquad F(r\zeta_j)w_j=0\quad(1\le j\le M).
```

At zero each factor differs from the identity by the rank-at-most-one operator $`-(1-r)P_j`$. Telescoping the difference of the product from the identity, using that every factor has norm at most one, gives a trace-norm estimate

```math
\|I_d-F(0)\|_1
\le (1-r)\sum_{j=1}^M\|P_j\|_1
\le M(1-r).
```

In particular,

```math
\mathrm{Re}\,\mathrm{Tr}F(0)\ge d-M(1-r).
```

This is the dimension-sensitive step. Each spectral row costs at most one rank-one subtraction at zero, regardless of how the row vectors are arranged.

### 3.2. Smooth the analytic function into a bounded polynomial

The function $`F(rz)`$ is analytic on a neighborhood of the closed disk. We need a polynomial of degree at most $`L`$, not a rational function, and must preserve the unit-norm bound. A positive trigonometric Jackson kernel achieves both.

For $`h=\lfloor L/2\rfloor+1`$ set

```math
K_h(t)=\left(\frac{\sin(ht/2)}{\sin(t/2)}\right)^4,
\qquad J_h(t)=\frac{K_h(t)}{\int_{-\pi}^{\pi}K_h(u)\,du}.
```

The continuous value at $`t=0`$ is used. The kernel $`K_h`$ is a nonnegative trigonometric polynomial of degree $`2h-2\le L`$. In fact it is the square of $`|\sum_{k=0}^{h-1}e^{ikt}|^2`$; expanding the triangular Fourier coefficients gives

```math
\int_{-\pi}^{\pi} K_h(t)\,dt
=2\pi\left[h^2+2\sum_{k=1}^{h-1}k^2\right]
=\frac{2\pi}{3}(2h^3+h).
```

For $`|t|\le\pi`$, the magnitude of the sine ratio is bounded by $`\min(h,\pi/|t|)`$. Splitting the first absolute moment integral at $`\pi/h`$ gives

```math
\int_{-\pi}^{\pi}|t|K_h(t)\,dt\le2\pi^2 h^2,
\qquad
\int_{-\pi}^{\pi}|t|J_h(t)\,dt\le\frac{3\pi}{2h}.
```

Define the smoothed boundary function by averaging against this probability density,

```math
P(e^{it})=\int_{-\pi}^{\pi}J_h(u)F(re^{i(t-u)})\,du.
```

The analytic function being averaged has only nonnegative Fourier modes. The trigonometric kernel retains no modes above degree $`2h-2`$, so the result is the boundary value of an analytic matrix polynomial $`P`$ of degree at most $`L`$. Its constant term is $`P(0)=F(0)`$. Positivity of the averaging weights implies $`\|P(e^{it})\|\le1`$; the same bound holds inside the disk by applying the scalar maximum-modulus principle to every matrix element between unit vectors.

For points of magnitude $`r`$, Cauchy's derivative formula on a circle of radius $`(1-r)/2`$ yields the operator-norm bound $`\|F'(z)\|\le2/(1-r)`$. Along the boundary curve of radius $`r`$, this also bounds the derivative with respect to the angle. Hence

```math
\max_{|z|=1}\|P(z)-F(rz)\|
\le\frac{3\pi}{h(1-r)}
\le\frac{6\pi}{L(1-r)}
=:\delta_r.
```

In particular each $`P(\zeta_j)w_j`$ has norm at most $`\delta_r\|w_j\|`$. Take $`a=24\pi`$ and assume $`L\ge2a`$, so $`r=1-a/L\in[1/2,1)`$ gives $`\delta_r\le1/4`$. The bounded $`L`$ cases will instead use the trivial dimension bound.

### 3.3. Read the matrix polynomial with a Bell-vector test

Define $`Q(z)=P(z)^{\mathsf{T}}`$, the ordinary matrix transpose in the fixed signal basis (not the adjoint). Transposition preserves operator norm, and transposing the coefficients preserves analyticity. Thus $`Q`$ is an allowed matrix polynomial with coefficient dimension $`d`$.

On signal and coefficient spaces use the normalized maximally entangled vector

```math
|\Phi_d\rangle=\frac1{\sqrt d}\sum_{i=1}^d |i\rangle\otimes|i\rangle.
```

The identity $`\langle\Phi_d|X\otimes Y^{\mathsf{T}}|\Phi_d\rangle=\mathrm{Tr}(XY)/d`$ fixes the order and transpose convention. Since the compressed polynomial is $`\sum_{j} w_{j}w_{j}^{\dagger}\otimes Q(\zeta_{j})`$, its Bell-vector expectation equals

```math
\frac1d\sum_{j=1}^M w_j^\dagger P(\zeta_j)w_j.
```

Its absolute value is at most $`\delta_r`$, by the null-direction and approximation properties, together with $`\sum_j\|w_j\|^2=d`$. But the target $`I_d\otimes P(0)^{\mathsf{T}}`$ has Bell-vector expectation $`\mathrm{Tr}F(0)/d`$, with real part at least $`1-M(1-r)/d`$.

The operator norm of the difference is at least the absolute value of its expectation on this unit vector. Thus the complete contract can only hold if

```math
\varepsilon\ge1-\frac{M(1-r)}d-\delta_r.
```

For $`\varepsilon\le1/2`$ and the preceding choice of $`r`$ this implies

```math
M\ge\frac{dL}{4a},
\qquad a=24\pi.
```

When $`L\lt 2a`$, the isometry already requires $`M\ge d`$, which also implies this displayed lower bound. This proves a uniform complete dimension lower bound of order $`d(L+1)`$.

Only a single allowed polynomial with matrix coefficient dimension $`d`$ and a single Bell-vector expectation are needed for this converse. The witness need not be used as a laboratory measurement: its expectation certifies a violating operator-norm error.

### 3.4. Scalar lower bound

Fix any unit vector $`x`$ in the original signal space. If $`V`$ satisfies the scalar contract, the isometry $`v:\mathbb C\to\mathbb C^M`$ mapping $`1`$ to $`Vx`$ satisfies

```math
|v^\dagger p(U)v-p(0)|\le\varepsilon
```

for every allowed scalar polynomial. Apply the preceding proof to this one-dimensional signal space: the Blaschke–Potapov factors and the polynomial $`P`$ are now scalar, transposition is immaterial, and the Bell vector is one-dimensional. We obtain $`M\ge L/(4a)`$, without imposing any condition on the weights of the spectral measure of $`Vx`$. Combined with $`M\ge d`$, this proves $`M=\Omega(d+L)`$ uniformly for $`0\lt \varepsilon\le1/2`$.

The lower argument does not rely on the polynomial being chosen before the dilation. That order would be a weaker approximation requirement than the common-dilation contract.

## 4. Exact dilation and the matching complete upper bound

Let $`\{|0\rangle,\ldots,|L\rangle\}`$ be an auxiliary basis, set $`Vx=|0\rangle\otimes x`$, and take $`U`$ to be the cyclic shift of those $`L+1`$ basis states tensored with $`I_d`$. Then

```math
V^\dagger U^k V=
\begin{cases}
I_d,&k=0,\\
0,&1\le k\le L.
\end{cases}
```

Consequently all matrix polynomials of degree at most $`L`$ are compressed **exactly**, in total dimension $`(L+1)d`$. Exactness for all scalar polynomials also requires this dimension for $`A=0`$: the $`L+1`$ images $`U^jV\mathbb C^d`$ are pairwise orthogonal, because their cross-Gram operators are $`V^\dagger U^{j-i}V=0`$ for distinct $`0\le i\lt j\le L`$. In particular the strict scalar improvement in Theorem 1 uses nonzero tolerance.

Classical finite-horizon unitary dilation theorems provide exact finite-dimensional dilations much more generally. The zero-contraction cyclic shift here is their elementary special case. The new comparison concerns the minimum dimension under two *approximate uniform* contracts, not the existence of exact unitary power dilations.

## 5. Established ingredients and boundaries

The following are relevant established mathematical tools rather than claims of novelty:

- [McCarthy and Shalit, *Unitary N-dilations for tuples of commuting matrices*](https://arxiv.org/abs/1105.2020), and [Hartz and Lupini, *Dilation theory in finite dimensions and matrix convexity*](https://arxiv.org/abs/1910.03549) (especially the finite-dimensional disc-algebra subspace corollary): exact finite-dimensional dilation theory. These give existence for exact simultaneous identities, not the foregoing approximate scalar-versus-complete dimension comparison.
- [Dyn, Micchelli and Rivlin, *Blaschke products and optimal recovery in H∞*](https://doi.org/10.1007/BF02576413): established scalar Blaschke-product extremal methods for recovery and quadrature from interior samples. The proof here also uses elementary matrix Blaschke–Potapov factors and positive Jackson smoothing: the required null directions are spectral rows of an arbitrary isometry, with a dimension-sensitive trace-norm and Bell-vector estimate.
- [Kretschmann, Schlingemann and Werner, *A continuity theorem for Stinespring's dilation*](https://doi.org/10.1016/j.jfa.2008.07.023): continuity in completely bounded norm for completely positive maps on C*-algebras. The complete contract above concerns a finite-degree analytic-polynomial subspace, not the cb distance of the maps over all continuous functions on the circle.

The scalar random-embedding proof is entirely in the stated finite-dimensional model; it makes no efficient synthesis, oracle access, normalization improvement, or speedup claim. The lower bound fixes a tolerance independent of $`d,L`$ and compares total Hilbert-space dimension. It does not charge or restrict the coefficient register in the witness because that register is part of the stronger testing contract, not part of the reusable unitary's dilation space. The matching complete upper bound does not depend on it. Only the zero contraction has been analyzed in this chapter; the same sharp scalar bound for unrestricted matrix contractions with norm approaching one is not established here.
