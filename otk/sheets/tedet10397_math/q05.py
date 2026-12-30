"""ข้อ 5 — 22,800 g and 3,150 g. The answer is the option number.

``check`` fills up bag by bag; o is in grams."""
PARAMS = {'o': [2595, 5430, 17450, 25950, 54300]}
ANSWER = 4
VARIANTS = [{'o': [5430, 17450, 25950, 54300, 2595]}]


def solve(o=[2595, 5430, 17450, 25950, 54300]):
    return o.index(24 * 950 + 7 * 450) + 1


def check(o=[2595, 5430, 17450, 25950, 54300]):
    grams = 0
    for n, w in ((24, 950), (7, 450)):
        for _ in range(n):
            grams += w
    return next(k for k, x in enumerate(o, 1) if x == grams)

