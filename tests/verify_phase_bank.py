#!/usr/bin/env python3
"""Numerical checks for coherent phase-bank compression (NumPy only).

This verifies exact discrete expectations and coherent direct-sum compression,
and reports compiler sampling errors for a fixed nonnormal input. It evaluates
matrix polynomials directly, not a synthesized GQSP angle sequence; the
existence of that sequence is a separate analytic input to the theorem.
"""

import math
import numpy as np

SEED = 20261218
TOL = 1e-11


def halmos_dilation(a):
    """Unitary with top-left block a, for any contraction a."""
    left, singular, right_h = np.linalg.svd(a)
    assert np.max(singular) <= 1
    defect = np.sqrt(np.maximum(0.0, 1 - singular**2))
    dl = (left * defect) @ left.conj().T
    dr = (right_h.conj().T * defect) @ right_h
    return np.block([[a, dl], [dr, -a.conj().T]])


def poly(c, a):
    """Matrix polynomial in ascending coefficient order."""
    identity = np.eye(a.shape[0], dtype=complex)
    out = np.zeros_like(a, dtype=complex)
    for coefficient in reversed(c):
        out = out @ a + coefficient * identity
    return out


def rudin_shapiro(level):
    """Rudin--Shapiro polynomial, divided by sqrt(2 * coefficient count).

    The companion identity on the circle is |P|^2 + |Q|^2 = 2 * count,
    so the normalized P is bounded by one on the full unit circle.
    """
    p = np.array([1.0])
    q = np.array([1.0])
    for _ in range(level):
        p, q = np.r_[p, q], np.r_[p, -q]
    return p / np.sqrt(2 * len(p))


def phases_for_degree(degree):
    k = 1 << degree.bit_length()
    return np.exp(2j * np.pi * np.arange(k) / k)


def sampled_blocks(u, d, z, c):
    blocks = []
    for phase in z:
        phased = u.copy()
        phased[d:, :] *= phase
        blocks.append(poly(c, phased)[:d, :d])
    return np.array(blocks)


def check_identity(u, a, c):
    d = a.shape[0]
    roots = phases_for_degree(len(c) - 1)
    x = sampled_blocks(u, d, roots, c)
    target = poly(c, a)
    assert max(np.linalg.norm(t, 2) for t in x) <= 1 + TOL
    err = np.linalg.norm(np.mean(x, axis=0) - target, 2)
    assert err < TOL
    print(f"degree {len(c)-1:2d}, roots {len(roots):2d}, discrete-mean error {err:.3e}")
    return roots, x, target


def check_coherent_block(u, roots, indices, c, x, d):
    dimension = u.shape[0]
    m = len(indices)
    direct_sum = np.zeros((m * dimension, m * dimension), dtype=complex)
    for j, index in enumerate(indices):
        v = u.copy()
        v[d:, :] *= roots[index]
        direct_sum[j*dimension:(j+1)*dimension, j*dimension:(j+1)*dimension] = v
    j = np.vstack((np.eye(d), np.zeros((dimension-d, d))))
    embed = np.kron(np.ones((m, 1)) / np.sqrt(m), j)
    direct = embed.conj().T @ poly(c, direct_sum) @ embed
    direct_error = np.linalg.norm(direct - np.mean(x[indices], axis=0), 2)
    assert direct_error < TOL
    print(f"coherent block versus sampled mean: {direct_error:.3e}")


def main():
    d = 4
    a = 0.25 * np.eye(d) + (0.65 * np.exp(0.37j)) * np.diag(np.ones(d-1), 1)
    assert np.linalg.norm(a, 2) < 1
    assert np.linalg.norm(a @ a.conj().T - a.conj().T @ a, 2) > 0.1
    u = halmos_dilation(a)
    assert np.linalg.norm(u.conj().T @ u - np.eye(2*d), 2) < TOL

    # Elementary scalar example: A=0, U=X, and V(z)^2=z I.
    scalar_u = np.array([[0, 1], [1, 0]], dtype=complex)
    scalar_zero = np.array([[0]], dtype=complex)
    check_identity(scalar_u, scalar_zero, np.array([0, 0, 1]))

    # Non-normal four-level matrix, individually test all powers through 31.
    roots = phases_for_degree(31)
    current_a = np.eye(d, dtype=complex)
    states = []
    for phase in roots:
        phased = u.copy()
        phased[d:, :] *= phase
        states.append(phased)
    states = np.array(states)
    current = np.broadcast_to(np.eye(2*d, dtype=complex), states.shape).copy()
    worst = 0.
    for _ in range(1, 32):
        current_a = current_a @ a
        current = current @ states
        worst = max(worst, np.linalg.norm(current[:, :d, :d].mean(axis=0)-current_a, 2))
    assert worst < TOL
    print(f"worst mean error among powers 1..31: {worst:.3e}")

    # Three bounded polynomials, including sign-changing Rudin--Shapiro.
    check_identity(u, a, np.r_[np.zeros(15), 1.0])
    check_identity(u, a, np.array([0.2j, 0.3, -0.5j]))
    p = rudin_shapiro(5)
    roots, x, target = check_identity(u, a, p)
    rng = np.random.default_rng(SEED)
    indices = rng.integers(len(roots), size=8)
    check_coherent_block(u, roots, indices, p, x, d)

    print("Fixed-seed sampling experiment (256 compiled banks per size; descriptive only):")
    for m in (4, 16, 64, 256):
        indices = rng.integers(len(roots), size=(256, m))
        errors = np.linalg.norm(x[indices].mean(axis=1)-target, 2, axis=(1, 2))
        eps = 0.35
        tail = min(1.0, 2*d*math.exp(-m*eps**2/(2+4*eps/3)))
        print(f"  m={m:3d}   median {np.median(errors):.4f}   "
              f"max {np.max(errors):.4f}   fraction >= {eps:.2f}: "
              f"{np.mean(errors >= eps):.4f}   Bernstein upper {tail:.4f}")

    print("All exact-identity and coherent-compression assertions passed.")


if __name__ == "__main__":
    main()
