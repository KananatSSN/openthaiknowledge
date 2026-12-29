"""ข้อ 43 — 500 multiples of 3, 214 of 7 and 72 of 21: 500 + 214 − 72 = 642.

``check`` counts them."""
PARAMS = {'low': 500}
ANSWER = 642
VARIANTS = [{'low': 600}]


def solve(low=500):
    def multiples(d):
        return 2000 // d - (low - 1) // d
    return multiples(3) + multiples(7) - multiples(21)


def check(low=500):
    return sum(x % 3 == 0 or x % 7 == 0 for x in range(low, 2001))
