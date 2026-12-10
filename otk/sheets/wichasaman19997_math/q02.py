"""ข้อ 2 — 1/(1 + i) = (1 − i)/2, so (1 + i)/2 − (1 − i)/2 = i and i³ = −i.

The answer is ((p + qi)/2 − 1/(p + qi))ⁿ as (real part, imaginary part). ``solve`` works with exact
fractions; ``check`` uses Python's complex numbers."""

from fractions import Fraction

PARAMS = {'p': 1, 'q': 1, 'n': 3}
ANSWER = (0, -1)
VARIANTS = [{'n': 4}, {'p': 2, 'q': 1}, {'p': 1, 'q': -3, 'n': 2}]


def _mul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def solve(p=1, q=1, n=3):
    d = Fraction(p * p + q * q)
    z = (Fraction(p, 2) - p / d, Fraction(q, 2) + q / d)        # 1/(p + qi) = (p − qi)/(p² + q²)
    out = (Fraction(1), Fraction(0))
    for _ in range(n):
        out = _mul(out, z)
    return out


def check(p=1, q=1, n=3):
    w = ((complex(p, q)) / 2 - 1 / complex(p, q)) ** n
    return (w.real, w.imag)
