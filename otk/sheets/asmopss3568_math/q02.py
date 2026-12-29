"""ข้อ 2 — The sum is 3a₁₆ and the product is b₆³: (50/3)·21 = 350.

``check`` builds sequences with several differences and ratios."""
PARAMS = {'product': 9261}
ANSWER = 350
VARIANTS = [{'product': 8000}]


def solve(product=9261):
    return 50 / 3 * round(product ** (1 / 3))


def check(product=9261):
    values = []
    for d, r in ((0, 1), (2, 1.1), (-1.5, 0.8)):
        a = (50 - (3 + 20 + 22) * d) / 3
        b = (product / r ** (2 + 3 + 10)) ** (1 / 3)
        values.append((a + 15 * d) * b * r ** 5)
    assert max(values) - min(values) < 1e-6
    return values[0]
