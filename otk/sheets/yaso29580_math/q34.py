"""ข้อ 2.6 — with t = √((x + 1)/x), t + 1/t = 5/2 gives t = 2 or 1/2, so (x + 1)/x = 4 or 1/4: x = 1/3 or −4/3, summing to −1.

The answer is the sum of the roots for right side p/q = 5/2. ``check`` finds sign changes of the left side minus the right."""

from fractions import Fraction

PARAMS = {'p': 5, 'q': 2}
ANSWER = -1
VARIANTS = [{'p': 10, 'q': 3}, {'p': 17, 'q': 4}, {'p': 26, 'q': 5}]
TOL = 1e-6
NOTE = 'The right side 2 1/2 is the mixed number 5/2; x must lie outside [−1, 0].'


def solve(p=5, q=2):
    import math
    disc = Fraction(p * p, q * q) - 4
    rt = math.sqrt(disc)
    tot = 0.0
    for t in ((p / q + rt) / 2, (p / q - rt) / 2):
        u = t * t                            # (x + 1)/x = u
        tot += 1 / (u - 1)
    v = tot
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(p=5, q=2):
    import math
    def g(x):
        r = (x + 1) / x
        return math.sqrt(r) + math.sqrt(1 / r) - p / q
    roots = []
    for lo, hi in ((1e-9, 50.0), (-50.0, -1 - 1e-9)):
        N = 200000
        xs = [lo + (hi - lo) * i / N for i in range(N + 1)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(80):
                    m = (a + b) / 2
                    a, b = (m, b) if g(a) * g(m) > 0 else (a, m)
                roots.append(a)
    v = sum(roots)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
