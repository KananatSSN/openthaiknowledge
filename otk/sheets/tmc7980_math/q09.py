"""ข้อ 9 — (1 + 2a/100)(1 − a/100) = 1 gives a = 50.

``check`` tests whole percentages; m is the 2 in 2a."""
PARAMS = {'m': 2}
ANSWER = 50
VARIANTS = [{'m': 4}]


def solve(m=2):
    # m − 1 = m · a/100
    return 100 * (m - 1) / m


def check(m=2):
    found = [a for a in range(1, 100) if (100 + m * a) * (100 - a) == 10000]
    assert len(found) == 1
    return found[0]
