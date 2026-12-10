"""ข้อ 3 — 6 litres = 6,000 cm³; each 5 × 10 × 15 box holds 750 cm³, so at least 8 boxes (option 4).

The answer is the fewest boxes that hold all the syrup (rounded up). ``check`` fills box after box until nothing is left."""

PARAMS = {'litres': 6, 'a': 5, 'b': 10, 'c': 15}
ANSWER = 8
VARIANTS = [{'litres': 9}, {'c': 12}, {'litres': 4, 'a': 8, 'b': 10, 'c': 12}]


def solve(litres=6, a=5, b=10, c=15):
    cap = a * b * c
    return -(-litres * 1000 // cap)


def check(litres=6, a=5, b=10, c=15):
    left, n = litres * 1000, 0
    while left > 0:
        left -= a * b * c
        n += 1
    return n
