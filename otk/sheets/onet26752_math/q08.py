"""ข้อ 8 — PQ is the middle line of the trapezium: 40/8 = 5.

``check`` tries trapezia with coordinates; s is the 40."""
PARAMS = {'s': 40}
ANSWER = 5
VARIANTS = [{'s': 48}]


def solve(s=40):
    return s / 8


def check(s=40):
    out = set()
    for ab in range(1, 5):
        cd = 2 * s / 8 - ab
        d = 1.3                                                # shift of the upper side
        p, r = (d / 2, 4), ((ab + d + cd) / 2, 4)
        out.add(round(r[0] - p[0], 9))
    return out.pop() if len(out) == 1 else None

