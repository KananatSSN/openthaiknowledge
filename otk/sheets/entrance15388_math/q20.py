"""ข้อ 20 — 18 = 0.3√x gives x = 3600.

``check`` compares the profit for every whole number."""
PARAMS = {'price': 24}
ANSWER = '2'
VARIANTS = [{'price': 15}, {'price': 27}]
_O = ((1, 2000), (2000, 4000), (4000, 6000), (6000, 8000))


def solve(price=24):
    x = ((price - 6) / 0.3) ** 2
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a <= x < b)


def check(price=24):
    x = max(range(1, 10000), key=lambda n: price * n - 16 - 6 * n - 0.2 * n ** 1.5)
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a <= x < b)
