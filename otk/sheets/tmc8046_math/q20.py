"""ข้อ 20 — 1 − 2 + 3 − 4 + … + 2013 = −1006 + 2013 = 1007 steps in front of the start.

``check`` walks; n is the 2013."""
PARAMS = {'n': 2013}
ANSWER = 1007
VARIANTS = [{'n': 2012}]


def solve(n=2013):
    return (n + 1) // 2 if n % 2 else n // 2


def check(n=2013):
    place = 0
    for k in range(1, n + 1):
        place += k if k % 2 else -k
    return abs(place)

