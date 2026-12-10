"""ข้อ 17 — 1.25 litres = 1,250 ml shared by 5 glasses is 250 ml each (option 3).

The answer is the millilitres in each glass. ``check`` pours a millilitre at a time round the glasses."""

PARAMS = {'litres': 1.25, 'k': 5}
ANSWER = 250
VARIANTS = [{'k': 10}, {'litres': 1.5}, {'litres': 0.75, 'k': 3}]


def solve(litres=1.25, k=5):
    from fractions import Fraction
    v = Fraction(str(litres)) * 1000 / k
    return int(v) if v.denominator == 1 else float(v)


def check(litres=1.25, k=5):
    ml = round(litres * 1000)
    each = 0
    while ml >= k:
        ml -= k
        each += 1
    return each if ml == 0 else None
