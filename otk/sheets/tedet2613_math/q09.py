"""ข้อ 9 — 44, 58 and 74.

``check`` tries the numbers; t is the 83 children and g the 25 with glasses."""
PARAMS = {'t': 83, 'g': 25}
ANSWER = 30
VARIANTS = [{'t': 68, 'g': 40}]


def solve(t=83, g=25):
    rest = (t - 39, t - g, t - 9)
    return max(rest) - min(rest)


def check(t=83, g=25):
    found = [next(v for v in range(t) if v + part == t) for part in (39, g, 9)]
    found.sort()
    return found[2] - found[0]

