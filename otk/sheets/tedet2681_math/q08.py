"""ข้อ 8 — Om 25,100 g, Nam 24,700 g.

``check`` tries Nam's weight; k is Kin's weight in grams."""
PARAMS = {'k': 27300}
ANSWER = 400
VARIANTS = [{'k': 27000}]


def solve(k=27300):
    om = k - 2200
    return abs(om - (77100 - k - om))


def check(k=27300):
    nam = next(v for v in range(0, 77100, 100) if k + (k - 2200) + v == 77100)
    return max(nam, k - 2200) - min(nam, k - 2200)

