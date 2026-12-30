"""ข้อ 7 — 3 one-digit, 9 two-digit and 18 three-digit numbers, and 6 that start with 1: 36.

``check`` tests every number; L is the bound."""
PARAMS = {'L': 2013}
ANSWER = 36
VARIANTS = [{'L': 3000}]


def solve(L=2013):
    # the four-digit numbers with first digit 1 end at 1320, those with first digit 2 at 2310
    return 3 + 9 + 18 + 6 * (L > 1320) + 6 * (L > 2310)


def check(L=2013):
    return sum(set(str(n)) <= set('0123') and len(set(str(n))) == len(str(n)) for n in range(1, L))
