"""ข้อ 26 — (√5 + 2)⁶ + (√5 − 2)⁶ = 18³ − 3 · 18 = 5778, and the second part is below 1.

``check`` compares squares of whole numbers with a + b√5; n is the power."""
PARAMS = {'n': 6}
ANSWER = 5778
VARIANTS = [{'n': 4}]


def solve(n=6):
    # s(k) = x^k + x^(−k) for x = (√5 + 2)² = 9 + 4√5
    before, now = 2, 18
    for _ in range(n // 2 - 1):
        before, now = now, 18 * now - before
    return now


def check(n=6):
    a, b = 1, 0                                    # a + b√5 = (2 + √5)ⁿ
    for _ in range(n):
        a, b = 2 * a + 5 * b, a + 2 * b
    m = a
    while m - a <= 0 or (m - a) ** 2 <= 5 * b * b:  # m ≤ a + b√5
        m += 1
    return m
