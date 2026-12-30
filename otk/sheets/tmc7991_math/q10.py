"""ข้อ 10 — m = 5 and c = −2, so m² + c² = 29.

``check`` searches whole m and c that fit all pairs; b is the 8 of the first pair, the others moving with it."""
PARAMS = {'b': 8}
ANSWER = 29
VARIANTS = [{'b': 13}]


def solve(b=8):
    return 25 + (b - 10) ** 2


def check(b=8):
    f = ((2, b), (5, b + 15), (6, b + 20), (4, b + 10))
    found = [m * m + c * c for m in range(-50, 51) for c in range(-50, 51) if all(y == m * x + c for x, y in f)]
    assert len(found) == 1
    return found[0]
