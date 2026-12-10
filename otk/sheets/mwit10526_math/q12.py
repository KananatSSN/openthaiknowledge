"""ข้อ 14 — ab² = 3b² + 2b + 2a with a, b positive: a = (3b² + 2b)/(b² − 2), whole and positive only for b = 2 (a = 8) and b = 4 (a = 4):
2 pairs.

The answer is the count. ``solve`` tries b until a drops below 4 (a → 3 from above); ``check`` searches a, b ≤ 1000.
"""

PARAMS = {"p": 3, "q": 2, "c": 2}
ANSWER = 2
VARIANTS = [{"p": 1, "q": 1, "c": 1}, {"q": 4}, {"p": 2, "q": 3, "c": 3}]


def solve(p=3, q=2, c=2):
    out = 0
    for b in range(1, 10000):
        den = b * b - c
        if den <= 0:
            continue
        num = p * b * b + q * b
        out += num % den == 0
    return out


def check(p=3, q=2, c=2):
    out = 0
    for b in range(1, 1001):
        for a in range(1, 1001):
            if a * b * b == p * b * b + q * b + c * a:
                out += 1
    return out
