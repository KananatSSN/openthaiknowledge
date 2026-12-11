"""ข้อ 17 — the power is 1 when the base is 1 (x² + 5x + 5 = ±1: x = −1, −4, −2, −3) or the exponent is 0 with a
non-zero base (x = 5, base 55). The sum is −1 − 4 − 2 − 3 + 5 = −5.

|x² + bx + c|^(x − e) = 1. ``check`` finds the zeros of (x − e)·ln|x² + bx + c| by sign changes on a grid."""
import math

PARAMS = {'b': 5, 'c': 5, 'e': 5}
ANSWER = -5
TOL = 1e-8
VARIANTS = [{'e': 0}, {'b': -3, 'c': 1}, {'b': 0, 'c': -3, 'e': 1}]


def solve(b=5, c=5, e=5):
    sols = set()
    for t in (1, -1):                                    # x² + bx + c = t
        disc = b * b - 4 * (c - t)
        if disc > 0:
            sols |= {round((-b + s * math.sqrt(disc)) / 2, 12) for s in (1, -1)}
        elif disc == 0:
            sols.add(round(-b / 2, 12))
    if e * e + b * e + c != 0:
        sols.add(round(float(e), 12))
    return sum(sols)


def check(b=5, c=5, e=5):
    q = lambda x: x * x + b * x + c

    def g(x):
        v = abs(q(x))
        return None if v == 0 else (x - e) * math.log(v)
    xs = [-50 + k / 1000 + 1e-7 for k in range(100001)]
    roots = []
    for lo, hi in zip(xs, xs[1:]):
        gl, gh = g(lo), g(hi)
        if gl is None or gh is None or gl * gh > 0:
            continue
        if abs(q(lo)) < 1e-3 or abs(q(hi)) < 1e-3:      # the logarithm's pole, not a solution
            continue
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
        roots.append((lo + hi) / 2)
    return sum(roots)
