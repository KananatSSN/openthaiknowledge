"""ข้อ 31 — 2026_b − 266_b = 2b³ − 2b² − 4b = 2b(b − 2)(b + 1); for 7 < b < 200 this is divisible by 12 for 128 bases.

The answer is the count. ``solve`` uses the factorisation; ``check`` reads both numerals in base b and subtracts."""

PARAMS = {'lo': 7, 'hi': 200, 'd': 12}
ANSWER = 128
VARIANTS = [{'hi': 100}, {'d': 24}, {'lo': 50, 'd': 9}]


def solve(lo=7, hi=200, d=12):
    return sum(1 for b in range(lo + 1, hi) if (2 * b * (b - 2) * (b + 1)) % d == 0)


def check(lo=7, hi=200, d=12):
    val = lambda s, b: sum(int(ch) * b ** i for i, ch in enumerate(reversed(s)))
    return sum(1 for b in range(lo + 1, hi) if (val("2026", b) - val("266", b)) % d == 0)
