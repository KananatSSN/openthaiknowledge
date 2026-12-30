"""ข้อ 2 — 600215 · 10⁶ = 6.00215 · 10¹¹. The answer is the pair (6.00215, 11).

``check`` works in baht and counts the digits; b is the 509829."""
PARAMS = {'b': 509829}
ANSWER = (6.00215, 11)
TOL = 1e-09
VARIANTS = [{'b': 309829}]


def solve(b=509829):
    return ((1110044 - b) / 10 ** 5, 11)


def check(b=509829):
    v = 1110044 * 10 ** 6 - b * 10 ** 6
    e = len(str(v)) - 1
    return (v / 10 ** e, e)

