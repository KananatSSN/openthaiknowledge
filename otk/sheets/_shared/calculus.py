"""Numerical second routes for university calculus solvers (checks only, never solve).

Every routine here is a generic numeric method: Gauss-Legendre quadrature, RK4,
least-squares projection onto a basis, line integrals and polynomial residues.
A solver's ``solve`` uses its own closed form; its ``check`` uses these.
"""

from __future__ import annotations

import cmath
import math

import numpy as np

_NODES: dict[int, tuple[np.ndarray, np.ndarray]] = {}


def _rule(n):
    if n not in _NODES:
        _NODES[n] = np.polynomial.legendre.leggauss(n)
    return _NODES[n]


def gauss(f, a, b, n=64):
    """Integral of a scalar function f over [a, b] (Gauss-Legendre, n nodes)."""
    x, w = _rule(n)
    half, mid = (b - a) / 2, (a + b) / 2
    return half * sum(wi * f(mid + half * xi) for xi, wi in zip(x, w))


def gauss2(f, a, b, lo, hi, n=48):
    """Iterated integral of f(x, y) for x in [a, b], y in [lo(x), hi(x)]."""
    return gauss(lambda x: gauss(lambda y: f(x, y), lo(x), hi(x), n), a, b, n)


def gauss3(f, a, b, lo, hi, zlo, zhi, n=24):
    """Iterated integral of f(x, y, z) over x in [a,b], y in [lo(x),hi(x)], z in [zlo(x,y),zhi(x,y)]."""
    return gauss(
        lambda x: gauss(lambda y: gauss(lambda z: f(x, y, z), zlo(x, y), zhi(x, y), n), lo(x), hi(x), n),
        a, b, n)


def rk4(deriv, t0, state, t1, steps=4000):
    """Integrate state' = deriv(t, state) from t0 to t1 with classical RK4."""
    h = (t1 - t0) / steps
    t, y = t0, np.asarray(state, float)
    for _ in range(steps):
        k1 = np.asarray(deriv(t, y))
        k2 = np.asarray(deriv(t + h / 2, y + h / 2 * k1))
        k3 = np.asarray(deriv(t + h / 2, y + h / 2 * k2))
        k4 = np.asarray(deriv(t + h, y + h * k3))
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    return y


def trajectory(deriv, t0, state, points, steps=400):
    """Values of the first component of an RK4 solution at each of `points` (sorted, t0 first or beyond)."""
    out, t, y = [], t0, np.asarray(state, float)
    for p in points:
        y = rk4(deriv, t, y, p, steps) if p != t else y
        t = p
        out.append(float(y[0]))
    return out


def project(xs, ys, basis):
    """Least-squares coefficients of ys on the functions in `basis`, sampled at xs."""
    a = np.array([[f(x) for f in basis] for x in xs], float)
    coef = np.linalg.lstsq(a, np.asarray(ys, float), rcond=None)[0]
    return tuple(float(c) for c in coef)


def potential(p, q, x, y, n=48):
    """Line integral of p dx + q dy along the segment from (0, 0) to (x, y)."""
    return gauss(lambda t: p(t * x, t * y) * x + q(t * x, t * y) * y, 0.0, 1.0, n)


def inverse_laplace_quadratic(c, d, two_a, b):
    """f(t) for F(s) = (c s + d)/(s^2 + two_a s + b) with complex roots, by residues.

    Returns (lam, omega, C, S) with f(t) = e^{lam t}(C cos(omega t) + S sin(omega t)).
    """
    disc = cmath.sqrt(two_a * two_a - 4 * b)
    root = (-two_a + disc) / 2
    if root.imag < 0:
        root = (-two_a - disc) / 2
    residue = (c * root + d) / (2 * root + two_a)
    # residue e^{rt} + conjugate = e^{lam t}(2 Re r cos - 2 Im r sin)
    return (root.real, root.imag, 2 * residue.real, -2 * residue.imag)


def laplace(f, s, cut=(2.0, 8.0, 40.0)):
    """Numeric Laplace transform: integral of f(t) e^{-st} over [0, cut[-1]], in pieces."""
    total, lo = 0.0, 0.0
    for hi in cut:
        total += gauss(lambda t: f(t) * math.exp(-s * t), lo, hi, 96)
        lo = hi
    return total


def rational_fit(values, num_degree, den_degree=2):
    """Coefficients of a monic-denominator rational function through (s, F(s)) pairs.

    Fits F(s) = (m_k s^k + ... + m_0)/(s^d + p_{d-1}s^{d-1} + ... + p_0) by solving the
    linear system F(s)·den(s) = num(s). Returns (num coefficients high to low, den
    coefficients high to low with the leading 1).
    """
    rows, rhs = [], []
    for s, value in values:
        rows.append([s ** k for k in range(num_degree, -1, -1)] + [-value * s ** k for k in range(den_degree - 1, -1, -1)])
        rhs.append(value * s ** den_degree)
    sol = np.linalg.lstsq(np.array(rows, float), np.array(rhs, float), rcond=None)[0]
    num = tuple(float(v) for v in sol[: num_degree + 1])
    return num, (1.0, *(float(v) for v in sol[num_degree + 1:]))


def yp_powers(p, q, r, n, count=14):
    """Lowest and highest power of x in y_p for y'' + p y' + q y = x^n e^{rx} (r may be complex).

    Tries y_p = x^s (A_0 + ... + A_n x^n) e^{rx} for s = 0, 1, 2 (with the conjugate
    exponential when r is complex, so real forcing is covered) and returns (s, s + n) for
    the first s whose least-squares residual vanishes.
    """
    xs = np.linspace(0.3, 1.4, count)
    exps = [complex(r)] if complex(r).imag == 0 else [complex(r), complex(r).conjugate()]
    target = np.array([x ** n * np.exp(complex(r) * x) for x in xs]) + 0j
    if len(exps) == 2:
        target = target.real + 0j

    def apply(m, e, x):
        y = x ** m * np.exp(e * x)
        d1 = (m * x ** (m - 1) if m else 0.0) * np.exp(e * x) + e * y
        d2 = ((m * (m - 1) * x ** (m - 2)) if m > 1 else 0.0) * np.exp(e * x) \
            + 2 * e * (m * x ** (m - 1) if m else 0.0) * np.exp(e * x) + e * e * y
        return d2 + p * d1 + q * y

    for s in range(3):
        cols = np.column_stack([[apply(s + j, e, x) for x in xs] for e in exps for j in range(n + 1)])
        coef, *_ = np.linalg.lstsq(cols, target, rcond=None)
        if np.max(np.abs(cols @ coef - target)) <= 1e-8 * np.max(np.abs(target)):
            return (s, s + n)
    return None


def sample(a, b, count=9):
    return [a + (b - a) * k / (count - 1) for k in range(count)]


__all__ = ["gauss", "gauss2", "gauss3", "rk4", "trajectory", "project", "potential",
           "inverse_laplace_quadratic", "laplace", "rational_fit", "yp_powers", "sample", "math"]
