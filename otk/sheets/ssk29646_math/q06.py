"""ข้อ 1.6 — 6x⁴ − x³ + 4x + 2 ÷ (3x² + 4x + 3) leaves 5x − 4, so the area is (5x + 4)(5x − 4) = 25x² − 16 (option 2).

The answer is the option. ``check`` compares the options with the product at sample x."""

PARAMS = {'p': (6, -1, 0, 4, 2), 'q': (3, 4, 3), 'long': (5, 4)}
ANSWER = 2
VARIANTS = [{'long': (5, -4)}, {'p': (6, -1, 0, 4, 10)}, {'long': (2, 16)}]


def solve(p=(6, -1, 0, 4, 2), q=(3, 4, 3), long=(5, 4)):
    import numpy as np
    _, r = np.polydiv(p, q)
    area = np.polymul(r, long)
    opts = [(25, 0, 16), (25, 0, -16), (0, 25, 20), (0, 2, 16)]
    hit = [i + 1 for i, o in enumerate(opts) if np.allclose(np.polysub(area, o), 0)]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)


def check(p=(6, -1, 0, 4, 2), q=(3, 4, 3), long=(5, 4)):
    P = lambda x: sum(c * x ** (len(p) - 1 - i) for i, c in enumerate(p))
    Q = lambda x: sum(c * x ** (len(q) - 1 - i) for i, c in enumerate(q))
    # remainder r(x) = ux + v from two roots of Q (complex)
    import cmath
    a, b, c = q
    z1 = (-b + cmath.sqrt(b * b - 4 * a * c)) / (2 * a)
    z2 = (-b - cmath.sqrt(b * b - 4 * a * c)) / (2 * a)
    u = (P(z1) - P(z2)) / (z1 - z2)
    v = P(z1) - u * z1
    rem = lambda x: u * x + v
    opts = [lambda x: 25 * x * x + 16, lambda x: 25 * x * x - 16, lambda x: 25 * x + 20, lambda x: 2 * x + 16]
    area = lambda x: rem(x) * (long[0] * x + long[1])
    hit = [i + 1 for i, o in enumerate(opts) if all(abs(area(x) - o(x)) < 1e-6 for x in (0.3, 1.7, -2.2))]
    del Q
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)
