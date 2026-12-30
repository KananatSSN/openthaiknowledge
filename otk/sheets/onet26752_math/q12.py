"""ข้อ 12 — (X − 2) = 2 · 6 gives X = 14.

``check`` adds the triangles one after the other; n is the 8."""
PARAMS = {'n': 8}
ANSWER = 14
VARIANTS = [{'n': 7}]


def solve(n=8):
    return 2 * (n - 2) + 2


def check(n=8):
    want, k, total = 2 * 180 * (n - 2), 3, 180
    while total < want:
        k, total = k + 1, total + 180
    return k

