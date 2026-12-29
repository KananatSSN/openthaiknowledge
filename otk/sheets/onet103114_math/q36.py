"""ข้อ 36 — Rice only: 34 − 8 − 23 + x = 6 gives x = 3; gardens only 30 − 8 − 20 + 3 = 5; animals only 60 − 56 = 4; in all 15.

``check`` tries the sizes of the regions."""

PARAMS = {'n': 60, 'rice': 34, 'garden': 30, 'rg': 8, 'ra': 23, 'ga': 20, 'only_rice': 6}
ANSWER = 15
VARIANTS = [{'n': 65}, {'only_rice': 5}, {'garden': 33, 'n': 62}]


def solve(n=60, rice=34, garden=30, rg=8, ra=23, ga=20, only_rice=6):
    x = only_rice - (rice - rg - ra)
    return only_rice + (garden - rg - ga + x) + (n - (rice + garden - rg))


def check(n=60, rice=34, garden=30, rg=8, ra=23, ga=20, only_rice=6):
    for x in range(min(rg, ra, ga) + 1):
        only_garden = garden - rg - ga + x
        only_animals = n - (only_rice + only_garden + rg + ra + ga - 2 * x)
        if only_rice + rg + ra - x == rice and min(only_garden, only_animals) >= 0:
            return only_rice + only_garden + only_animals
