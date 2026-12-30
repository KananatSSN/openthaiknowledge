"""ข้อ 99 — x + y = 5 and 4xy = 21 give x = 3/2, y = 7/2: 4x − 2y = −1.

``check`` searches quarters; r is the number under the inner root."""
from math import isclose, sqrt

PARAMS = {'r': 21}
ANSWER = -1
VARIANTS = [{'r': 9}]


def solve(r=21):
    s = sqrt(25 - r)
    x, y = (5 - s) / 2, (5 + s) / 2
    return 4 * x - 2 * y


def check(r=21):
    target = sqrt(5 + sqrt(r))
    found = [(x / 4, 5 - x / 4) for x in range(1, 10) if isclose(sqrt(x / 4) + sqrt(5 - x / 4), target, rel_tol=1e-12)]
    assert len(found) == 1
    return 4 * found[0][0] - 2 * found[0][1]
