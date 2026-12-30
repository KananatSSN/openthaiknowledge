"""ข้อ 18 — The sums give (1 + 2cos x)(sin 2x − cos 2x) = 0; cos x = −1/2 fails and tan 2x = 1 works, 4 values in each turn: 40.

``check`` tests all multiples of π/24; turns is the number of turns."""
from math import cos, pi, sin

PARAMS = {'turns': 10}
ANSWER = 40
VARIANTS = [{'turns': 7}]


def solve(turns=10):
    return 4 * turns


def check(turns=10):
    # the roots of both factors are multiples of π/24
    def same(x):
        a = {round(sin(k * x), 9) + 0.0 for k in (1, 2, 3)}
        return a == {round(cos(k * x), 9) + 0.0 for k in (1, 2, 3)}
    return sum(same(k * pi / 24) for k in range(48 * turns + 1))
