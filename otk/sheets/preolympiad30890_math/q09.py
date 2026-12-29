"""ข้อ 9 — 9 litres of salt make 10% of 90 litres, so add 30.

``check`` adds water a litre at a time."""

PARAMS = {'volume': 60, 'p': 15, 'q': 10}
ANSWER = 30
VARIANTS = [{'q': 5}, {'volume': 40, 'p': 20}, {'volume': 80, 'p': 12, 'q': 8}]


def solve(volume=60, p=15, q=10):
    return volume * p / q - volume


def check(volume=60, p=15, q=10):
    added = 0
    while volume * p > q * (volume + added):
        added += 1
    return added
