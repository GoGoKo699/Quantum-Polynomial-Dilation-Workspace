#!/usr/bin/env python3
"""Illustrative numerical cross-checks of the universal-dilation proofs.

Dependencies: numpy. No optimization, network, or quantum SDK required.
This does not certify asymptotics, Haar probabilities, or a polynomial's
supremum over an infinite domain. Those claims use the analytical proofs.
"""
import math
import numpy as np


def haar_isometry(rng, m, d):
    z = rng.standard_normal((m, d)) + 1j*rng.standard_normal((m, d))
    q, r = np.linalg.qr(z, mode="reduced")
    # Remove QR's diagonal phase convention (to sample Haar).
    phase = np.diag(r) / np.abs(np.diag(r))
    return q * phase[None, :]


def bp_eval(zs, r, roots, projections):
    """Evaluate B(z) = E_M(z)...E_1(z) on a batch of points."""
    zs = np.atleast_1d(zs)
    d = projections[0].shape[0]
    values = np.broadcast_to(np.eye(d, dtype=complex), (len(zs), d, d)).copy()
    for zeta, proj in zip(roots, projections):
        b = (r - np.conj(zeta)*zs) / (1 - r*np.conj(zeta)*zs)
        e = np.eye(d)[None, :, :] + (b - 1)[:, None, None]*proj[None, :, :]
        values = e @ values
    return values


def checked_lower_case(rng, m, d, repeated=False):
    """Build the adversarial matrix polynomial using BP factors and FFT."""
    v = haar_isometry(rng, m, d)
    roots = np.exp(2j*np.pi*rng.random(m))
    if repeated:
        roots[1::2] = roots[::2][:len(roots[1::2])]
    r = 1 - d/(4*m)
    projections = []
    for j, root in enumerate(roots):
        w = v[j].conj()
        prior = (bp_eval(r*root, r, roots[:j], projections)[0]
                 if j else np.eye(d, dtype=complex))
        u = prior @ w
        length = np.linalg.norm(u)
        # In exact arithmetic skip only if u=0; use a roundoff threshold here.
        proj = np.outer(u, u.conj())/(length**2) if length > 1e-14 else np.zeros((d,d))
        projections.append(proj)
    b0 = bp_eval(0, r, roots, projections)[0]
    radial_values = bp_eval(r*roots, r, roots, projections)
    annihilation = max(np.linalg.norm(mat @ row.conj())
                       for mat, row in zip(radial_values, v))
    assert annihilation < 1e-11
    trace_norm = np.linalg.svd(np.eye(d)-b0, compute_uv=False).sum()
    assert trace_norm <= d/4 + 1e-11

    n = math.ceil(24*math.pi*m/d)
    degree = 2*(n-1)
    # Jackson weights: exact convolution of triangular Fourier coefficients.
    triangle = n - np.abs(np.arange(-(n-1), n))
    jackson = np.convolve(triangle.astype(float), triangle.astype(float))
    jackson /= jackson[degree]
    # Sample B(rz) to recover its analytic Taylor coefficients numerically.
    # Oversampling keeps the Fourier aliasing negligible for these examples.
    grid_size = 1 << math.ceil(math.log2(16*n))
    grid = np.exp(2j*np.pi*np.arange(grid_size)/grid_size)
    f = bp_eval(r*grid, r, roots, projections)
    coeff = np.fft.fft(f, axis=0)[:degree+1]/grid_size
    coeff *= jackson[degree:, None, None]
    coeff0_error = np.linalg.norm(coeff[0]-b0, ord=2)
    assert coeff0_error < 1e-11
    p_grid = np.fft.ifft(coeff, n=grid_size, axis=0)*grid_size
    grid_contraction = np.linalg.svd(p_grid, compute_uv=False)[:, 0].max()
    grid_approx = np.linalg.svd(p_grid-f, compute_uv=False)[:, 0].max()
    assert grid_contraction <= 1+1e-10
    assert grid_approx <= .25+1e-10

    p_roots = np.zeros_like(radial_values)
    for c in coeff[::-1]:
        p_roots = p_roots*roots[:, None, None] + c[None, :, :]
    e = [np.outer(row.conj(), row) for row in v]
    q_at_u = sum(np.kron(p.T, effect) for p, effect in zip(p_roots, e))
    target = np.kron(coeff[0].T, np.eye(d))
    bell = np.eye(d).reshape(-1)/np.sqrt(d)
    observed = np.vdot(bell, q_at_u @ bell)
    expected = np.vdot(bell, target @ bell)
    observed_direct = sum(np.vdot(row.conj(), p@row.conj())
                          for row, p in zip(v, p_roots))/d
    assert abs(observed_direct-observed) < 1e-12
    assert abs(observed) <= .25+1e-10
    assert expected.real >= .75-1e-10
    assert abs(expected-observed) >= .5-1e-10
    gap = np.linalg.norm(q_at_u-target, ord=2)
    assert gap+1e-10 >= abs(expected-observed)
    print(f"lower d={d}, M={m}, repeated={repeated}, degree={degree}: "
          f"annihilation={annihilation:.2e}, grid approximation={grid_approx:.6f}, "
          f"grid norm={grid_contraction:.6f}, "
          f"Bell separation={abs(expected-observed):.6f}, op separation={gap:.6f}")


def d2_vector_net():
    """A concrete radius-1/8 net of qubit directions modulo global phase."""
    theta = np.linspace(0, np.pi/2, 17)
    phi = np.arange(64)*(2*np.pi/64)
    return np.array([[np.cos(t), np.exp(1j*p)*np.sin(t)]
                     for t in theta for p in phi])


def normalize_polynomial(c):
    """Sufficient grid-and-derivative upper bound on the circle sup norm."""
    grid_size = 2048
    grid = np.exp(2j*np.pi*np.arange(grid_size)/grid_size)
    sup_bound = np.abs(np.polynomial.polynomial.polyval(grid, c)).max()
    sup_bound += np.pi/grid_size * np.dot(np.arange(len(c)), np.abs(c))
    return c/sup_bound if sup_bound else c


def checked_scalar_case(rng):
    """Check finite polynomial tests, vector net, and a Parseval envelope."""
    d, degree, m = 2, 4, 1024
    v = haar_isometry(rng, m, d)
    roots = np.exp(2j*np.pi*np.arange(m)/m)
    moments = np.array([v.conj().T @ (roots[:, None]**k*v)
                        for k in range(1, degree+1)])
    # By Cauchy--Schwarz and Parseval, this is an upper envelope for all
    # bounded scalar degree-L p. Numerical estimates only illustrate it.
    norms = np.linalg.svd(moments, compute_uv=False)[:, 0]
    envelope = np.linalg.norm(norms)
    assert envelope < .25
    vectors = d2_vector_net()
    worst = 0
    for _ in range(128):
        c = normalize_polynomial(rng.standard_normal(degree+1)
                                 + 1j*rng.standard_normal(degree+1))
        b = np.einsum("k,kij->ij", c[1:], moments)
        operator = np.linalg.norm(b, ord=2)
        net_w = np.abs(np.einsum("ki,ij,kj->k", vectors.conj(), b, vectors)).max()
        # Numerical radius plus net argument; this samples the norm
        # inequality, rather than enumerating a full polynomial ball.
        assert operator <= 4*net_w+1e-12
        assert operator <= envelope+1e-12
        worst = max(worst, operator)
    print(f"scalar d={d}, M={m}, degree={degree}: "
          f"Parseval envelope={envelope:.6f}, "
          f"worst tested error={worst:.6f}, vector directions={len(vectors)}")


def main():
    rng = np.random.default_rng(19122026)
    for m, d, repeated in [(3,1,False), (4,2,False), (6,3,True),
                           (8,4,False), (16,4,True)]:
        checked_lower_case(rng, m, d, repeated)
    checked_scalar_case(rng)
    print("PASS: illustrative numerical universal-dilation checks")


if __name__ == "__main__":
    main()
