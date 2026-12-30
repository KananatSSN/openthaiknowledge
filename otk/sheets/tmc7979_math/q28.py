"""ข้อ 28 — abccba = 100001a + 10010b + 1100c is always divisible by 11: 9 · 10 · 10 = 900.

``check`` tests the six-digit multiples; m is the 11."""
PARAMS = {'m': 11}
ANSWER = 900
VARIANTS = [{'m': 9}]


def solve(m=11):
    return sum((100001 * a + 10010 * b + 1100 * c) % m == 0 for a in range(1, 10) for b in range(10) for c in range(10))


def check(m=11):
    return sum(str(n) == str(n)[::-1] for n in range(100000 + -100000 % m, 1000000, m))

