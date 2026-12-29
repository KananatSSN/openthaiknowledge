"""ข้อ 5 — R_f = [1/2, ∞) and D_U = (−1, 3], so the meeting is [1/2, 3], inside (−1, 5) only.

``check`` tests numbers on a grid."""
PARAMS = {'c': 3}                               # g(x) = √(c − x)
ANSWER = '2'
VARIANTS = [{'c': 0.75}]
_O = ((-4, 1), (-1, 5), (2, 7), (4, 8))


def solve(c=3):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if a < 0.5 and c < b)


def check(c=3):
    def in_range(y):                            # y = √(3x² + 1)/2 for some x
        return y >= 0 and (4 * y * y - 1) / 3 >= 0
    G = [k / 16 for k in range(-160, 161)]
    m = [x for x in G if in_range(x) and c - x >= 0 and -x * x + 5 * x + 6 > 0]
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all(a < x < b for x in m))
