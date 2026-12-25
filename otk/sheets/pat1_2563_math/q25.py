"""ข้อ 25 — z = 1 + yi, and z² − 4i is real when 2y = 4, so z = 1 + 2i and z z̄ = 5.

The point 1 + i is p + qi and 2 is ``k``. ``check`` bisects for the y that removes the imaginary part."""
PARAMS = {'p': 1, 'q': 1, 'k': 2}
ANSWER = 5
VARIANTS = [{'k': 3}, {'p': 2}, {'p': 3, 'q': -2, 'k': 5}]


def solve(p, q, k):
    return p * p + (k * q) ** 2


def check(p, q, k):
    imag = lambda y: (complex(p, y) ** 2 - k * complex(p, q) ** 2).imag
    lo, hi = -100.0, 100.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if imag(y) * imag(100.0) < 0 else (lo, y)
    z = complex(p, lo)
    assert abs((z - complex(p, q)).real) < 1e-12
    return (z * z.conjugate()).real
