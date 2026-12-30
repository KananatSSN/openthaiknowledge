"""ข้อ 8 — 20 m east and 50 m west leave 30 m. The answer is the option number.

``check`` tries each option; w is the way west 50 m."""
PARAMS = {'w': 50}
ANSWER = 3
VARIANTS = [{'w': 40}]


def solve(w=50):
    side = 20 - w
    name = ('east' if side < 0 else 'west', abs(side))
    return (('east', 20), ('west', 20), ('east', 30), ('west', 30), ('south', 30)).index(name) + 1


def check(w=50):
    at = 0 + 20 - 30j - w + 30j
    options = (20, -20, 30, -30, -30j)
    return next(k for k, d in enumerate(options, 1) if at + d == 0)

