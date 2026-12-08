"""ข้อ 13–16 — รูปของ y_p ในระเบียบวิธีเทียบสัมประสิทธิ์ สำหรับ y″ + p y′ + q y = x^n e^{rx}.

If r is a root of λ² + pλ + q of multiplicity s, then y_p = x^s(A₀ + … + A_n xⁿ)e^{rx}.
The answer is (lowest, highest) power of x in y_p: (s, s + n).
ข้อ 13: y″ + 6y′ + 9y = 12345e^{3x} → (0, 0), y_p = Ae^{3x}.

``check`` tries s = 0, 1, 2 in turn and solves for the coefficients by least squares
at sample points; the first s whose residual vanishes is the form.
"""

import numpy as np

PARAMS = {"p": 6.0, "q": 9.0, "r": 3.0, "n": 0, "k": 12345.0}
ANSWER = (0, 0)
VARIANTS = [{"r": -3.0, "k": 54321.0}, {"p": -4.0, "q": 3.0, "n": 1, "k": 888.0}, {"p": -4.0, "q": 3.0, "r": -3.0, "n": 2}]


def solve(p=6.0, q=9.0, r=3.0, n=0, k=12345.0):
    s = 0
    if r * r + p * r + q == 0:
        s = 2 if 2 * r + p == 0 else 1
    return (s, s + n)


def _apply(m, r, p, q, x):
    """L[x^m e^{rx}] at x, from the exact first and second derivatives."""
    e = np.exp(r * x)
    y = x ** m * e
    d1 = (m * x ** (m - 1) if m else 0 * x) * e + r * y
    d2 = ((m * (m - 1) * x ** (m - 2)) if m > 1 else 0 * x) * e + 2 * r * (m * x ** (m - 1) if m else 0 * x) * e + r * r * y
    return d2 + p * d1 + q * y


def check(p=6.0, q=9.0, r=3.0, n=0, k=12345.0):
    xs = np.linspace(0.3, 1.5, 12)
    target = k * xs ** n * np.exp(r * xs)
    for s in range(3):
        cols = np.column_stack([_apply(s + j, r, p, q, xs) for j in range(n + 1)])
        coef, *_ = np.linalg.lstsq(cols, target, rcond=None)
        if np.max(np.abs(cols @ coef - target)) <= 1e-8 * np.max(np.abs(target)):
            return (s, s + n)
    return None
