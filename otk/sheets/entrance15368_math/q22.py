"""ข้อ 22 — f(1) = a − 3 must equal f′(1) = 3a − 8.

``check`` tries eighths for a and compares both sides close to 1."""
PARAMS = {'c': 1}
ANSWER = 2.5
VARIANTS = [{'c': 3}, {'c': -1}]


def solve(c=1):
    return (4 + c) / 2


def check(c=1):
    e = 1e-7

    def gap(a):
        r, s = 1 + e, 1 - e
        return abs(a * r ** 3 - 4 * r * r + c - (3 * a * s * s - 8 * s))
    return min((k / 8 for k in range(-80, 81)), key=gap)
