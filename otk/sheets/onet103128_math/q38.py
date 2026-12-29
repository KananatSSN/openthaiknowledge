"""ข้อ 38 — 300(m + 50) + 200m = 500 · 700 gives m = 670 g, so the second cage gave 200 · 670 g = 134 kg.

``check`` moves the extra 50 g of the 300 fish into the mean."""
PARAMS = {'first': 300, 'second': 200, 'mean': 700, 'more': 50}
ANSWER = 134
VARIANTS = [{'more': 100}, {'first': 250, 'second': 250}]


def solve(first=300, second=200, mean=700, more=50):
    m = ((first + second) * mean - first * more) / (first + second)
    return second * m / 1000


def check(first=300, second=200, mean=700, more=50):
    grams = next(g for g in range(1, 1000 * 1000, 1) if g * (first + second) == second * ((first + second) * mean - first * more))
    return grams / 1000
