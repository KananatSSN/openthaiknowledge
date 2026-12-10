"""ข้อ 19 — f(m) = 73 needs 2m² + 1 = 73, m = 6 (no n(n + 1) = 73); then f(a) = 6 needs a(a + 1) = 6 with
a < 0, so a = −3.

The answer is the a with f(f(a)) = target (None unless one). ``check`` tries every integer in a window."""

import math

PARAMS = {'target': 73}
ANSWER = -3
VARIANTS = [{'target': 19}, {'target': 163}, {'target': 2 * 30 ** 2 + 1}]


def f(n):
    return 2 * n * n + 1 if n >= 0 else n * (n + 1)


def _preimages(v):
    out = []
    if v >= 1 and (v - 1) % 2 == 0 and math.isqrt((v - 1) // 2) ** 2 == (v - 1) // 2:
        out.append(math.isqrt((v - 1) // 2))
    d = 1 + 4 * v                                       # n² + n − v = 0, n < 0
    if v > 0 and math.isqrt(d) ** 2 == d and (-1 - math.isqrt(d)) % 2 == 0:
        out.append((-1 - math.isqrt(d)) // 2)
    return out


def solve(target=73):
    found = [a for m in _preimages(target) for a in _preimages(m)]
    return found[0] if len(found) == 1 else None


def check(target=73):
    found = [a for a in range(-500, 501) if f(f(a)) == target]
    return found[0] if len(found) == 1 else None
