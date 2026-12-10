"""ข้อ 8 — (x² + 2x + 5)(x² + px + q) matches x⁴ + mx³ + 4x² − 3x + n when q + 2p + 5 = 4 and 2q + 5p = −3: p = −1, q = 1, so m = 1, n = 5 and
m² + n² = 26.

The answer is m² + n² for the coefficients c2 = 4 and c1 = −3. ``check`` divides polynomials for integer m, n."""

from fractions import Fraction

PARAMS = {'c2': 4, 'c1': -3}
ANSWER = 26
VARIANTS = [{'c2': 9}, {'c1': 2}, {'c2': 0, 'c1': -1}]


def solve(c2=4, c1=-3):
    # q = c2 - 5 - 2p and 2q + 5p = c1
    p = Fraction(c1 - 2 * (c2 - 5), 1)
    q = c2 - 5 - 2 * p
    m, n = p + 2, 5 * q
    v = m * m + n * n
    return int(v) if v.denominator == 1 else float(v)


def check(c2=4, c1=-3):
    import numpy as np
    for m in range(-60, 61):
        for n in range(-200, 201):
            _, r = np.polydiv([1, m, c2, c1, n], [1, 2, 5])
            if np.allclose(r, 0, atol=1e-9):
                return m * m + n * n
    return None
