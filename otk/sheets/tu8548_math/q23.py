"""ข้อ 23 — four-digit numbers over the digits 0–8 with at least two 5s: 392.

The answer is the count. ``solve`` counts by how many 5s and where; ``check`` tests every four-digit number."""

PARAMS = {'digit': 5, 'banned': 9, 'least': 2}
ANSWER = 392
VARIANTS = [{'least': 3}, {'digit': 1}, {'banned': 0}]
NOTE = 'Variants change the required count, the repeated digit or the banned digit.'


def solve(digit=5, banned=9, least=2):
    import math
    others = 10 - 2   # digits that are neither 'digit' nor 'banned'
    total = 0
    for k in range(least, 5):            # k copies of 'digit'
        for first_is in (True, False):
            if first_is:
                if digit == 0:
                    continue
                total += math.comb(3, k - 1) * others ** (4 - k)
            else:
                if k > 3:
                    continue
                firsts = sum(1 for d in range(1, 10) if d not in (digit, banned))
                pool = 10 - 2
                total += firsts * math.comb(3, k) * pool ** (3 - k)
    return total


def check(digit=5, banned=9, least=2):
    return sum(1 for n in range(1000, 10000) if str(banned) not in str(n) and str(n).count(str(digit)) >= least)
