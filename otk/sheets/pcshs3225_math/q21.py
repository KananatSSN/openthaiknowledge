"""ข้อ 2.6 — 80 animals: 4 deer (5%) and 3 geese; ostriches and rabbits number 73 with 268 − 16 − 6 = 246 feet, so 50 rabbits.

The answer is the rabbits. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'heads': 80, 'feet': 268, 'deer_pct': 5, 'geese': (3, 4)}
ANSWER = 50
VARIANTS = [{'feet': 250}, {'feet': 280}, {'geese': (1, 2)}]


def solve(heads=80, feet=268, deer_pct=5, geese=(3, 4)):
    deer = Fraction(heads * deer_pct, 100)
    geese = deer * Fraction(*geese)
    rest = heads - deer - geese
    rest_feet = feet - 4 * deer - 2 * geese
    v = (rest_feet - 2 * rest) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(heads=80, feet=268, deer_pct=5, geese=(3, 4)):
    for deer in range(heads + 1):
        if deer * 100 != heads * deer_pct:
            continue
        g = Fraction(deer * geese[0], geese[1])
        for o in range(heads + 1):
            r = heads - deer - g - o
            if r >= 0 and 4 * deer + 2 * g + 2 * o + 4 * r == feet:
                return int(r)
    return None
