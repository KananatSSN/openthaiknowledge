"""ข้อ 6 — 820 and 590.

``check`` adds the pictures of each school; s lists large and small pictures."""
PARAMS = {'s': ((6, 6), (5, 9), (8, 2), (7, 6))}
ANSWER = 230
VARIANTS = [{'s': ((6, 6), (5, 9), (8, 5), (7, 6))}]


def solve(s=((6, 6), (5, 9), (8, 2), (7, 6))):
    n = [100 * a + 10 * b for a, b in s]
    return max(n) - min(n)


def check(s=((6, 6), (5, 9), (8, 2), (7, 6))):
    return max(sum([100] * a + [10] * b) - sum([100] * c + [10] * d) for a, b in s for c, d in s)

