"""ข้อ 18 — a 5 × 5 × 5 block has 54 cubes with one painted face and 27 unpainted: 81 cubes of 6 cubic units, 486.

The answer is the volume. ``check`` paints every cube."""

PARAMS = {'n': 5, 'vol': 6}
ANSWER = 486
VARIANTS = [{'n': 4}, {'vol': 8}, {'n': 6, 'vol': 1}]


def solve(n=5, vol=6):
    return (6 * (n - 2) ** 2 + (n - 2) ** 3) * vol


def check(n=5, vol=6):
    from itertools import product
    cnt = 0
    for c in product(range(n), repeat=3):
        faces = sum((x == 0) + (x == n - 1) for x in c)
        cnt += faces <= 1
    return cnt * vol
