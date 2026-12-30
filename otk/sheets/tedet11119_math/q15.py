"""ข้อ 15 — 27 and 28, of which 28 is even.

``check`` tries the numbers; h is the upper end for six times the number."""
PARAMS = {'g': 160, 'h': 170}
ANSWER = 28
VARIANTS = [{'g': 150, 'h': 160}]


def solve(g=160, h=170):
    x = h // 6 if h % 6 else h // 6 - 1
    x -= x % 2
    return x if 6 * x > g and x > 25 else None


def check(g=160, h=170):
    fits = [x for x in range(26, 30) if g < sum([x] * 6) < h and x // 2 * 2 == x]
    return fits[0] if len(fits) == 1 else None

