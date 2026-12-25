"""ข้อ 45 — 11(a + b) = 143 gives a + b = 13: 49, 94, 58, 85, 67, 76, with sum 3·143 = 429.

143 is ``total``. ``check`` tests every two-digit number."""
PARAMS = {'total': 143}
ANSWER = 429
VARIANTS = [{'total': 110}, {'total': 88}, {'total': 165}]


def solve(total):
    s = total // 11
    pairs = sum(1 for a in range(max(1, s - 9), min(9, s - 1) + 1) if 2 * a != s)
    return pairs * total // 2


def check(total):
    return sum(n for n in range(11, 100) if n % 10 and n % 11 and n + n % 10 * 10 + n // 10 == total)
