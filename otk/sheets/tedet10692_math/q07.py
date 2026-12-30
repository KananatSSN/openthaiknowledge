"""ข้อ 7 — The last outer angle is 360° − 272° = 88°.

``check`` adds the inner angles; a is the 80°."""
PARAMS = {'a': 80}
ANSWER = 92
VARIANTS = [{'a': 90}]


def solve(a=80):
    return 180 - (360 - a - 47 - 75 - 70)


def check(a=80):
    return (5 - 2) * 180 - sum(180 - v for v in (a, 47, 75, 70))

