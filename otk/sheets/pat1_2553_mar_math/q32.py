"""ข้อ 32 — [x −1; −x 1 + wy] = [2y + 1 −w; z − 2 2w]: w = 1, y = 1, x = 3, z = −1, and 4 + 3 + 2 − 3 = 6.

The 2 at the bottom right is ``k``. ``check`` tries whole numbers."""
PARAMS = {'k': 2}
ANSWER = 6
VARIANTS = [{'k': 3}, {'k': 0}, {'k': -1}]


def solve(k):
    w, y = 1, k - 1
    x = 2 * y + 1
    z = k - x
    return 4 * w - 3 * z + 2 * y - x


def check(k):
    mul = lambda X, Y: [[sum(X[i][t] * Y[t][j] for t in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    R = range(-6, 7)
    out = [4 * w - 3 * z + 2 * y - x for w in R for x in R for y in R if x == 2 * y + 1 for z in R
           if mul([[1, 0], [-1, w]], [[x, -1], [0, y]]) == mul([[2 * y, -1], [z, k]], [[1, 0], [-1, w]])]
    return out[0] if len(out) == 1 else None
