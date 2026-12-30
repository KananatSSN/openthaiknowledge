"""ข้อ 24 — A = 12 and B + C = 18.

``check`` tries the lengths; n is the 26."""
PARAMS = {'n': 26}
ANSWER = 30
VARIANTS = [{'n': 32}]


def solve(n=26):
    return (10 + n) // 3 + (10 + n) // 2


def check(n=26):
    a = next(v for v in range(100) if v + v + v == 10 + n)
    sums = {a + b + c for b in range(1, 50) for c in range(1, 50) if b + b + c + c == 10 + n}
    return sums.pop() if len(sums) == 1 else None

