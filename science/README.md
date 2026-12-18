# Scientific account

[Repository overview](../README.md)

## Contribution and reading order

1. [Model and comparisons](model-and-comparisons.md) sets the supplied block-encoding contract and the exact regular-clock baseline, distinguishes the three quantifier regimes, and explains the different resource measures.
2. [Coherent phase bank](coherent-phase-bank.md) derives the exact Fourier mean, implements a coherent empirical mean, applies matrix Bernstein concentration to the compressed polynomial directly, and budgets the associated queries, selector memory, known gates, precision and input-encoding error.
3. [Universal dilation dimension](universal-dimension.md) proves fixed-error dimension orders for scalar and complete tests against the zero contraction. The scalar upper bound uses Gaussian embeddings with exact normalization. The lower bounds use spectrum-dependent bounded polynomial probes and are valid for any reusable unitary/isometry pair.

## Statements at a glance

In the oracle model, the polynomial must be fixed before random compilation (or belong to a specified finite family). For degree $`L`$ the clock is diagonalized into phase sectors. The exact Fourier mean is the target $`p(A)`$; the coherent empirical mean gives a block encoding with at most $`L`$ controlled forward input calls and a phase selector of size

```math
m=O(\varepsilon^{-2}\log(2d/\delta)).
```

In the uniform model the pair must be fixed before a polynomial is requested. At the zero contraction and any fixed error $`0\lt\varepsilon\leq1/2`$, the minimum scalar-uniform and complete dimensions respectively obey

```math
M_{\mathrm{sc}}=\Theta_{\varepsilon}(d+L),
\qquad
M_{\mathrm{co}}=\Theta(d(L+1)).
```

The complete lower bound is witnessed with coefficient dimension $`d`$. The exact cyclic-shift construction works for every coefficient dimension. The scalar-versus-complete distinction is about matrix coefficients, not merely allowing an untouched reference system.

## Evidence and scope

These are analytic proofs, not deductions from numerical fits. The [verification suite](../verification/README.md) independently illustrates the exact phase mean, empirical coherent block, scalar compressions and the finite-degree lower-bound mechanism. Numerical checks do not establish the universal orders; their proofs do.

The exact regular clock, generalized quantum signal processing, matrix concentration and classical finite-dimensional dilation theory are imported with attribution. The contribution here is the sampled coherent clock-sector construction and its resource guarantee, and the approximate scalar-versus-complete dimension separation. See [related work](../references/RELATED_WORK.md).

The phase-bank guarantee assumes controlled input access. The abstract dimension theorem is restricted to the zero contraction; it does not lower-bound target-dependent algorithms, establish an efficient generic compiler, or prove a hardware-level advantage. General nonzero contractions and efficient synthesis remain open in this account.
