"""ข้อ 12 — Seven halvings. The answer is the option number.

``check`` halves again and again."""
PARAMS = {'o': [1200, 1500, 2000, 2500, 3500]}
ANSWER = 5
VARIANTS = [{'o': [1500, 2000, 2500, 3500, 1200]}]


def solve(o=[1200, 1500, 2000, 2500, 3500]):
    return o.index(500 * (768 // 6).bit_length() - 500) + 1


def check(o=[1200, 1500, 2000, 2500, 3500]):
    grams, years = 768, 0
    while grams > 6:
        grams /= 2
        years += 500
    return next(k for k, x in enumerate(o, 1) if x == years)

