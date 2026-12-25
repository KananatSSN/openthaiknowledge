"""ข้อ 12 — tan y works out to sin θ(10 − 6 sin θ)/(cos θ(10 − 6 sin θ)) = tan θ: arctan(tan θ).

The stem keeps θ general; the solver takes θ = ``deg`` degrees and returns y in degrees. The 3 is ``n`` (n sin θ < 1).
``check`` evaluates the printed expression."""
import math

PARAMS = {'deg': 10, 'n': 3}
ANSWER = 10
VARIANTS = [{'deg': 5}, {'deg': 14}, {'deg': 20, 'n': 2}]


def solve(deg, n):
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    top = n * c * c - (n - s) * (1 - n * s)              # tan of a difference, times c(1 − ns)
    bottom = c * (1 - n * s) + n * c * (n - s)
    return math.degrees(math.atan(top / bottom))


def check(deg, n):
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    arccot = lambda v: math.pi / 2 - math.atan(v)
    return math.degrees(math.atan(n * c / (1 - n * s)) - arccot(c / (n - s)))
