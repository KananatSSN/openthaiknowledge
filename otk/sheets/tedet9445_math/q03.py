"""ข้อ 3 — a = 7 and −10 = −2b.

``check`` tests many x for all a and b; c is the 10."""
PARAMS = {'c': 10}
ANSWER = 35
VARIANTS = [{'c': 6}]


def solve(c=10):
    return 7 * c // 2


def check(c=10):
    out = [a * b for a in range(-20, 21) for b in range(-20, 21) if all(a * x - c == 7 * x - 2 * b for x in range(-9, 10))]
    return out[0] if len(out) == 1 else None

