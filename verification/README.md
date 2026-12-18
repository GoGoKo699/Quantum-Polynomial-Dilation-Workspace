# Numerical verification

[Coherent phase bank](../science/coherent-phase-bank.md) · [Uniform dilation dimension](../science/universal-dimension.md)

The accompanying Python scripts provide reproducible checks of finite matrix examples and the algebra used in the proofs. They require only Python and NumPy; no quantum hardware, network service, external data or proprietary simulator is needed.

## Run the checks

From the repository root, with Python and a virtual environment available:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python tests/run_verification.py
```

The recorded environment is Python 3.12.16 and NumPy 2.3.5. The dependency file pins NumPy for reproducibility. Do not run the scripts with Python's optimization flag, since they use assertions. The unified runner runs both verifiers as separate processes and stops on any nonzero exit status. It prints Python and NumPy versions, and finishes with a clear pass message only when both scripts succeed.

The two independent entry points are also available:

```sh
python tests/verify_phase_bank.py
python tests/verify_universal_dimension.py
```

## 1. Coherent phase-bank checks

Source: [verify_phase_bank.py](../tests/verify_phase_bank.py). See the [constructive theorem](../science/coherent-phase-bank.md).

The script verifies:

- A scalar zero-contraction example and a four-dimensional nonnormal contraction embedded by a Halmos unitary dilation.
- The exact root-of-unity mean identity for every power through degree 31 and for three selected bounded polynomials.
- Equality between coherent direct-sum compression and the corresponding arithmetic mean of selected blocks.
- Empirical sampling errors across 256 independently sampled compiler banks at each of four bank sizes. The fixed random seed is `20261218`.

Example output from the recorded environment:

| Check | Absolute operator-norm error |
|---|---:|
| Worst root-of-unity mean error, powers 1–31 | $`7.20\times10^{-16}`$ |
| Degree-31 Rudin–Shapiro polynomial, full-grid mean | $`2.57\times10^{-16}`$ |
| Direct-sum coherent compression versus sampled mean | $`9.38\times10^{-17}`$ |

The sampling example uses the bounded degree-31 Rudin–Shapiro polynomial applied to the same four-dimensional nonnormal contraction. It produces the following median errors:

| Phase-bank dimension | Median error |
|---:|---:|
| 4 | 0.3520 |
| 16 | 0.1785 |
| 64 | 0.0898 |
| 256 | 0.0452 |

These values illustrate sampling convergence. They are neither a proof of the matrix Bernstein tail inequality nor an independent estimate of the optimal required bank size.

## 2. Uniform scalar and complete polynomial tests

Source: [verify_universal_dimension.py](../tests/verify_universal_dimension.py). See the [dimension theorems](../science/universal-dimension.md).

The script reconstructs matrix-valued Blaschke–Potapov factors, checks the prescribed annihilation conditions and constant-coefficient trace bound, and numerically applies Jackson smoothing using an oversampled Fourier grid. It evaluates the resulting matrix polynomial on five small dilation examples, two of which include repeated eigenvalues. It checks that the Bell-state witness agrees with its direct spectral-vector expression and gives the predicted separation from the target block.

A separate example tests one random scalar dilation of dimension 1024 for a two-dimensional signal at degree 4, checking 128 normalized polynomials and a numerical-radius inequality using 1088 vector directions. Its computed Parseval error envelope is 0.113996; the worst individually tested polynomial error is 0.062509.

The script uses the fixed seed `19122026`. Representative witness results are:

| Logical dimension | Dilation dimension | Witness degree | Bell-state separation |
|---:|---:|---:|---:|
| 1 | 3 | 452 | 0.768386 |
| 2 | 4 | 300 | 0.767653 |
| 3 | 6 | 300 | 0.766711 |
| 4 | 8 | 300 | 0.765781 |
| 4 | 16 | 602 | 0.771947 |

The numerical lower-bound examples illustrate the witness construction; they do not show that those witness degrees are optimal. Different numerical-library versions or platforms can change the last few reported digits.

## What these checks establish — and what they do not

- The scripts verify numerical identities and illustrative instances with stated finite tolerances. All asymptotic dimension and probability conclusions rely on the analytic proofs.
- Evaluating the phase-bank matrix polynomial directly does not synthesize generalized quantum signal processing rotations or validate hardware execution.
- The Fourier reconstruction and dense-grid evaluation in the witness verifier do not by themselves certify the exact polynomial coefficients or the supremum norm on the continuous unit circle. The analytic construction supplies those guarantees.
- Neither verifier certifies physical acceptance probabilities for arbitrary later inputs, unknown oracle availability, or an elementary-gate advantage.

A numerical disagreement should prompt inspection of both the implementation and its corresponding mathematical identity, rather than reinterpretation of the theorem to match a simulation.
