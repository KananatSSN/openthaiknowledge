"""ข้อ 9 — −(x + 5)/(x + 2) > 0 gives −5 < x < −2, so a = −2.

``check`` finds the last 64th that works."""
PARAMS = {'c': 2}                               # (x − 1)/(x + c)
ANSWER = 5
VARIANTS = [{'c': 3}, {'c': 5}]


def solve(c=2):
    return c * c + 1


def check(c=2):
    a = max(k / 64 for k in range(-1280, 1280) if k != -64 * c and (k / 64 - 1) / (k / 64 + c) > 2) + 1 / 64
    return a * a + 1
