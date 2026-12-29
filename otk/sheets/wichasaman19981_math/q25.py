"""ข้อ 25 — f(x) = ⌈x⌉ jumps at integers, is constant on (n, n + 1] and has slope 0 inside, so only ข holds.

The answer lists the true statements. ``check`` samples f beside the integer n and inside (n, n + 1]."""
import math

PARAMS = {'n': 2}
ANSWER = 'ข'
VARIANTS = [{'n': 0}, {'n': -4}, {'n': 7}]


def solve(n=2):
    left, right = n, n + 1                       # one-sided limits of ⌈x⌉ at x = n
    on_piece = {n + 1}                           # values taken on (n, n + 1]
    slope = 0 if len(on_piece) == 1 else None
    return ', '.join(k for k, t in (('ก', left == right), ('ข', len(on_piece) == 1), ('ค', slope == 1)) if t)


def check(n=2):
    e = 1e-7
    xs = [n + i / 100 for i in range(1, 101)]
    truth = {'ก': math.ceil(n - e) == math.ceil(n + e),
             'ข': all(math.ceil(x) == math.ceil(x - e) for x in xs),
             'ค': all(abs((math.ceil(x + e) - math.ceil(x - e)) / (2 * e) - 1) < 1e-6 for x in xs[:-1])}
    return ', '.join(k for k, t in truth.items() if t)
