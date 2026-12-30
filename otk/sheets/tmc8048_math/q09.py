"""ข้อ 9 — 1278 · 1279 − 1278² = 1278.

``check`` adds the numbers; n is the 2556."""
PARAMS = {'n': 2556}
ANSWER = 1278
VARIANTS = [{'n': 2557}]


def solve(n=2556):
    return n // 2 if n % 2 == 0 else (n + 1) ** 2 // 4 - (n - 1) * (n + 1) // 4


def check(n=2556):
    def s(m):
        return sum(range(2 - m % 2, m + 1, 2))
    return s(n) - s(n - 1)
