"""ข้อ 27 — p = ⌊997/4⌋ + 1 and q = ⌈999/3⌉.

``check`` searches the vote counts directly; n is the 997 voters."""
PARAMS = {'n': 997}
ANSWER = 583
VARIANTS = [{'n': 802}]


def solve(n=997):
    return n // 4 + 1 + (n + 4) // 3


def check(n=997):
    p = next(v for v in range(1, n + 1) if 4 * v > n)   # three others cannot reach v as well
    q = next(v for v in range(1, n + 1) if any(0 <= n - v - w < v for w in range(v)))
    return p + q

