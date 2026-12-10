"""ข้อ 34 — each fraction is linear plus a remainder: the equation becomes a/((a + 1)(a + 2)) = a/((a + 3)(a + 4)), so a = 0 or
a = −5/2; the sum is −5/2.

The answer is the sum. ``check`` scans the original equation for roots."""

PARAMS = {'k': 1}
ANSWER = -2.5
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 0.5}]
TOL = 1e-5
NOTE = 'Variants scale every shift by k (k = 1 is the printed item).'


def solve(k=1):
    # with shifts scaled by k: a/((a + k)(a + 2k)) = a/((a + 3k)(a + 4k))  ->  a = 0 or 3k a + 2k^2 = 7k a + 12k^2
    return 0 + (-10 * k * k) / (4 * k)


def check(k=1):
    def f(a):
        if min(abs(a + j * k) for j in (1, 2, 3, 4)) < 1e-12:
            return float("nan")
        L = (a * a + 4 * k * a + 6 * k * k) / (a + 2 * k) - (a * a + 2 * k * a + 2 * k * k) / (a + k)
        R = (a * a + 8 * k * a + 20 * k * k) / (a + 4 * k) - (a * a + 6 * k * a + 12 * k * k) / (a + 3 * k)
        return L - R
    roots = []
    xs = [-20 * k + i * 0.0007 * k for i in range(int(40 / 0.0007))]
    for a, b in zip(xs, xs[1:]):
        fa, fb = f(a), f(b)
        if fa != fa or fb != fb:
            continue
        if (fa == 0 or fa * fb < 0) and abs(fa) < 10 and abs(fb) < 10:
            for _ in range(80):
                m = (a + b) / 2
                if f(a) * f(m) <= 0:
                    b = m
                else:
                    a = m
            if abs(f(a)) < 1e-6:
                roots.append(round(a, 6))
    return sum(set(roots))
