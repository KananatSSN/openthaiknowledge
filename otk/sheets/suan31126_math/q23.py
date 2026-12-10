"""ข้อ 23 — football (125) and doctors (900 − 95 − 144 − 186 − 125 = 350) together are 475 pupils: x + y = 190°.

The answer is x + y. x is read as the football sector and y as the doctors'. ``check`` sums the other sectors' angles."""

from fractions import Fraction

PARAMS = {'n': 900, 'known': (95, 144, 125), 'actor_deg': (744, 10)}
ANSWER = 190
VARIANTS = [{'known': (95, 144, 150)}, {'actor_deg': (720, 10)}, {'known': (105, 144, 125)}]


def solve(n=900, known=(95, 144, 125), actor_deg=(744, 10)):
    actor = Fraction(*actor_deg) * n / 360
    doctor = n - sum(known) - actor
    v = (known[2] + doctor) * Fraction(360, n)
    return int(v) if v.denominator == 1 else float(v)


def check(n=900, known=(95, 144, 125), actor_deg=(744, 10)):
    rest = 360 - known[0] / n * 360 - known[1] / n * 360 - actor_deg[0] / actor_deg[1]
    return int(round(rest)) if abs(rest - round(rest)) < 1e-9 else rest
