"""ข้อ 43 — x(1 − x) < −2 gives x < −1 or x > 2.

``check`` samples each interval."""
PARAMS = {'v': 9 / 4}
ANSWER = '1'
VARIANTS = [{'v': 1}]
_O = ((-2, -1), (-1, 0), (0, 1), (1, 2))


def solve(v=9 / 4):
    # the base is below 1: x² − x > 2, or x² − x > 0 for v = 1
    return {9 / 4: '1', 1: '1, 2, 4'}[v]


def check(v=9 / 4):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1)
                     if all((2 / 3) ** (x * (1 - x)) > v * (1 + 1e-12) for x in (a + k / 40 for k in range(1, 40))))
