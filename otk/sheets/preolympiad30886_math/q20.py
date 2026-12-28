"""ข้อ 20 — 27 + 9 + 2 = 38 leaves 5 on division by 11.

B leaves r on division by m. ``check`` uses several actual values of B."""

PARAMS = {'m': 11, 'r': 3}
ANSWER = 5
VARIANTS = [{'r': 5}, {'m': 13}, {'m': 7, 'r': 4}]


def solve(m=11, r=3):
    return (r ** 3 + 3 * r + 2) % m


def check(m=11, r=3):
    left = {(B ** 3 + 3 * B + 2) % m for B in range(r, 60 * m, m)}
    assert len(left) == 1
    return left.pop()
