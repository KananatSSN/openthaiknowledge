"""ข้อ 41 — 65 has 30 + 40·15.5/20 = 61% below it in school ข, grade C; the 73rd percentile is a B.

``check`` grades both from the top down."""
PARAMS = {'amorn': 73}
ANSWER = '2'
VARIANTS = [{'amorn': 50}]


def solve(amorn=73):
    def grade(p):
        return sum(p >= c for c in (5, 25, 70, 90))    # F, D, C, B, A
    a, b = grade(amorn), grade(5 + 25 + 40 * (65 - 49.5) / 20)
    return '1' if b > a else '2' if a > b else {3: '3', 2: '4'}[a]


def check(amorn=73):
    def grade(above):
        for g, share in zip('ABCDF', (10, 20, 45, 20, 5)):
            if above < share:
                return g
            above -= share
    scores = [49.5 + 20 * (k + 0.5) / 40 for k in range(40)]
    a, b = grade(100 - amorn), grade(10 + 20 + sum(s > 65 for s in scores))
    return '4' if a == b == 'C' else '3' if a == b == 'B' else '2' if a < b else '1'
