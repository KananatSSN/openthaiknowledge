"""ข้อ 43 — the right side is 22(a + b + c), so 100a + 10b + c = 22(a + b + c) and 26a = 4b + 7c. a = 3: 4b + 7c = 78 gives b = 9, c = 6. For
a = 4, 104 = 4b + 7c needs more than 99 allows. The number is 396.

22 is ``k`` (each digit stands in two tens and two units places). ``check`` tries all numbers."""
PARAMS = {'k': 22}
ANSWER = 396
VARIANTS = [{'k': 11}, {'k': 19}, {'k': 33}]


def solve(k):
    # (100 − k)a = (k − 10)b + (k − 1)c
    for a in range(9, 0, -1):
        for b in range(9, 0, -1):
            rest = (100 - k) * a - (k - 10) * b
            if rest > 0 and rest % (k - 1) == 0 and rest // (k - 1) <= 9:
                return 100 * a + 10 * b + rest // (k - 1)
    return None


def check(k):
    good = []
    for n in range(111, 1000):
        a, b, c = n // 100, n // 10 % 10, n % 10
        if a * b * c == 0:
            continue
        pairs = sum(10 * u + v for u, v in ((a, b), (b, a), (a, c), (c, a), (b, c), (c, b)))
        if 22 * n == k * pairs:
            good.append(n)
    return max(good) if good else None
