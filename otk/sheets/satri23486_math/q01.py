"""ข้อ 1 — with b a multiple of 11 and a = 100 − b ≡ 5 (mod 7): b = 11 (a = 89) or b = 88 (a = 12): 2 ways.

The answer is the number of ways. ``check`` tries every split."""

PARAMS = {'n': 100, 'm': 7, 'r': 5, 'd': 11}
ANSWER = 2
VARIANTS = [{'n': 200}, {'r': 3}, {'d': 13}]


def solve(n=100, m=7, r=5, d=11):
    out = 0
    for b in range(d, n, d):
        if (n - b) % m == r:
            out += 1
    return out


def check(n=100, m=7, r=5, d=11):
    return sum(1 for a in range(1, n) if a % m == r and (n - a) % d == 0)
