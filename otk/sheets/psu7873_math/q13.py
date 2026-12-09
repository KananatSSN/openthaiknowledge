"""ข้อ 13 — of the 24 ways to make two two-digit numbers from 1, 2, 3, 4, 8 have a sum divisible by 5: 1/3.

The answer is the probability. ``solve`` splits the digits into tens and units pairs; ``check`` lists every arrangement."""

PARAMS = {'digits': (1, 2, 3, 4), 'm': 5}
ANSWER = 1 / 3
VARIANTS = [{'m': 3}, {'digits': (1, 2, 3, 5)}, {'digits': (2, 4, 6, 8), 'm': 4}]
TOL = 1e-12


def solve(digits=(1, 2, 3, 4), m=5):
    from itertools import combinations
    good = tot = 0
    for tens in combinations(digits, 2):
        units = [d for d in digits if d not in tens]
        s = 10 * sum(tens) + sum(units)
        good += 4 * (s % m == 0)                     # 2 orders of tens × 2 of units
        tot += 4
    return good / tot


def check(digits=(1, 2, 3, 4), m=5):
    from itertools import permutations
    perms = list(permutations(digits))
    good = sum(1 for a, b, c, d in perms if (10 * a + b + 10 * c + d) % m == 0)
    return good / len(perms)
