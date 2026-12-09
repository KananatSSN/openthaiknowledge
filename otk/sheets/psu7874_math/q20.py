"""ข้อ 20 — the product is zero when ad = p, c = ap and b = −pd; over (a, d) = (1, p), (p, 1), (−1, −p), (−p, −1) the sum a + b + c + d
is largest at (p, 1): p² + 1 (option 3).

The answer is the option. ``p`` is a sample prime. ``solve`` uses the divisor pairs; ``check`` searches whole a, b, c, d."""

PARAMS = {'p': 3}
ANSWER = 3
VARIANTS = [{'p': 2}, {'p': 5}, {'p': 7}]


def solve(p=3):
    best = max(a - p * d + a * p + d for a, d in ((1, p), (p, 1), (-1, -p), (-p, -1)))
    opts = [p * p - 2 * p + 1, p * p - p + 1, p * p + 1, p * p + p + 1, p * p + 2 * p + 1]
    good = [i + 1 for i, o in enumerate(opts) if o == best]
    return good[0] if len(good) == 1 else tuple(good)


def check(p=3):
    import numpy as np
    best = None
    R = p * p
    for a in range(-p, p + 1):
        for d in range(-p, p + 1):
            if a * d != p:
                continue
            for b in range(-R, R + 1):
                for c in range(-R, R + 1):
                    if not np.any(np.array([[1, a], [b, -R]]) @ np.array([[-p, c], [d, -p]])):
                        best = a + b + c + d if best is None else max(best, a + b + c + d)
    opts = [p * p - 2 * p + 1, p * p - p + 1, p * p + 1, p * p + p + 1, p * p + 2 * p + 1]
    good = [i + 1 for i, o in enumerate(opts) if o == best]
    return good[0] if len(good) == 1 else tuple(good)
