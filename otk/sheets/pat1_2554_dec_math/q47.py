"""ข้อ 47 — 51 is z = −1.5 and 66 is z = 1: 0.433 + 0.341 = 0.774 of 500 is 387.

Table, as printed: z 0.5, 1.0, 1.5, 2.0 with areas 0.191, 0.341, 0.433, 0.477. ``between`` are the two scores. ``check`` uses the
error function, so it can differ by up to one student."""
import math

PARAMS = {'n': 500, 'between': (51, 66)}
ANSWER = 387
TOL = 1
VARIANTS = [{'between': (48, 63)}, {'between': (63, 72)}, {'n': 1000, 'between': (57, 69)}]
TABLE = {0: 0, 0.5: 0.191, 1.0: 0.341, 1.5: 0.433, 2.0: 0.477}


def solve(n, between):
    side = lambda x: math.copysign(TABLE[abs(x - 60) / 6], x - 60)
    return round(n * (side(between[1]) - side(between[0])), 6)


def check(n, between):
    below = lambda x: (1 + math.erf((x - 60) / 6 / math.sqrt(2))) / 2
    return n * (below(between[1]) - below(between[0]))
