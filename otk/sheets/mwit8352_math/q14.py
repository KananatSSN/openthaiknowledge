"""ข้อ 14 — 2a = b²a + 3b² + 4b with a, b positive: a(2 − b²) = 3b² + 4b needs b = 1, a = 7: one pair.

The answer is the count. ``solve`` tries each b with c − b² > 0; ``check`` searches a, b ≤ 1000.
"""

PARAMS = {"c": 2, "p": 3, "q": 4}
ANSWER = 1
VARIANTS = [{"c": 5}, {"c": 10, "p": 1, "q": 1}, {"c": 1}]


def solve(c=2, p=3, q=4):
    out = 0
    b = 1
    while b * b < c:
        num, den = p * b * b + q * b, c - b * b
        out += num % den == 0
        b += 1
    return out


def check(c=2, p=3, q=4):
    return sum(1 for a in range(1, 1001) for b in range(1, 40) if c * a == b * b * a + p * b * b + q * b)
