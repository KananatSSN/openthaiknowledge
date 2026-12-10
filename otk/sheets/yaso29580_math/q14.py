"""ข้อ 1.14 — the roots are (a + 1) ± √((a + 1)² − (a² + 2a − 3)) = (a + 1) ± 2, which differ by 4.

Generalised to constant −k (k = 3): the difference is 2√(1 + k). ``check`` solves for several integer a."""

PARAMS = {'k': 3}
ANSWER = 4
VARIANTS = [{'k': 8}, {'k': 15}, {'k': 0}]
NOTE = 'Variants with k = 0 would have a double root; only k > 0 with 1 + k a square are used.'


def solve(k=3):
    import math
    s = math.isqrt(1 + k)
    assert s * s == 1 + k
    return 2 * s if s else None


def check(k=3):
    import math
    diffs = set()
    for a in range(-20, 21):
        B, C = -2 * (a + 1), a * a + 2 * a - k
        d = B * B - 4 * C
        if d > 0:
            r = math.isqrt(d)
            if r * r == d and (-B + r) % 2 == 0:
                diffs.add(r)
    return diffs.pop() if len(diffs) == 1 else None
