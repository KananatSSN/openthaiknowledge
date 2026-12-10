"""ข้อ 16 — each cup earns 39 − 21 = 18 baht; March (660) beats May (581) by 79 cups, 1422 baht.

The answer is the difference. ``check`` computes each month's profit."""

PARAMS = {'sold': (684, 657, 660, 604, 581, 552), 'cost': 21, 'price': 39, 'm1': 3, 'm2': 5}
ANSWER = 1422
VARIANTS = [{'m2': 6}, {'price': 45}, {'m1': 1, 'm2': 4}]


def solve(sold=(684, 657, 660, 604, 581, 552), cost=21, price=39, m1=3, m2=5):
    return (sold[m1 - 1] - sold[m2 - 1]) * (price - cost)


def check(sold=(684, 657, 660, 604, 581, 552), cost=21, price=39, m1=3, m2=5):
    prof = [s * price - s * cost for s in sold]
    return prof[m1 - 1] - prof[m2 - 1]
