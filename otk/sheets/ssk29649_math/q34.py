"""ข้อ 1.34 — the week's runs add to 18000 m = 18 km.

The answer is the kilometres. ``check`` adds in kilometres."""

PARAMS = {'d': (2500, 3000, 2250, 2000, 2750, 2500, 3000)}
ANSWER = 18.0
VARIANTS = [{'d': (2500, 3000, 2250, 2000, 2750, 2500, 2000)}, {'d': (1000, 1000, 1000, 1000, 1000, 1000, 1000)}, {'d': (2500, 2750)}]
TOL = 1e-9


def solve(d=(2500, 3000, 2250, 2000, 2750, 2500, 3000)):
    return sum(d) / 1000


def check(d=(2500, 3000, 2250, 2000, 2750, 2500, 3000)):
    return sum(x / 1000 for x in d)
