"""ข้อ 1 — x − 1 leaves remainder P(1) = a + b + c = 6, so a = 2 and 2x² + 9x − 5 = (2x − 1)(x + 5): the positive root is 1/2.

P(x) = ax² + bx + c with b, c given and remainder ``rem`` on division by x − 1. ``check`` scans (0, 100] for sign
changes of P and bisects each one."""
import math

PARAMS = {'b': 9, 'c': -5, 'rem': 6}
ANSWER = 0.5
TOL = 1e-9
VARIANTS = [{'rem': 10}, {'b': 2, 'c': -8, 'rem': -5}, {'b': -1, 'c': -6, 'rem': -6}]


def solve(b=9, c=-5, rem=6):
    a = rem - b - c
    if a == 0:
        roots = [-c / b] if b else []
    else:
        disc = b * b - 4 * a * c
        if disc < 0:
            return None
        roots = [(-b + s * math.sqrt(disc)) / (2 * a) for s in (1, -1)]
    pos = sorted({r for r in roots if r > 0})
    return pos[0] if len(pos) == 1 else None


def check(b=9, c=-5, rem=6):
    a = None
    for t in range(-100, 101):      # find a from the remainder by trying P(1)
        if t + b + c == rem:
            a = t
    P = lambda x: a * x * x + b * x + c
    xs = [k / 1000 for k in range(1, 100001)]
    roots = []
    for lo, hi in zip(xs, xs[1:]):
        if P(lo) == 0:
            roots.append(lo)
        elif P(lo) * P(hi) < 0:
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if P(lo) * P(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return roots[0] if len(roots) == 1 else None
