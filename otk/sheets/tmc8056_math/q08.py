"""ข้อ 8 — −3a + 2b = 13 and −3b + 2(a − 4) = −25 give a = −1, b = 5 and a + b = 4.

``check`` searches whole numbers; r is the 13."""
PARAMS = {'r': 13}
ANSWER = 4
VARIANTS = [{'r': 18}]


def solve(r=13):
    # adding −3a + 2b = r and 2a − 3b = −17
    return 17 - r


def check(r=13):
    found = [a + b for a in range(-60, 61) for b in range(-60, 61) if a * -3 - b * -2 == r and b * -3 - -2 * (a - 4) == -25]
    assert len(found) == 1
    return found[0]
