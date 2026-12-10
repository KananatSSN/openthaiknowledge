"""ข้อ 20 — 15 kg at 1 : 2 : 3 holds 2.5 water, 5 flour, 7.5 sugar; keeping the flour at 5, 2 : 3 : 5 needs 10/3 water and 25/3
sugar: 5/6 + 5/6 = 5/3 kg more.

The answer is the water and sugar added. ``check`` scales the recipe."""

from fractions import Fraction

PARAMS = {'mass': 15, 'low': (1, 2, 3), 'norm': (2, 3, 5)}
ANSWER = 5 / 3
VARIANTS = [{'mass': 30}, {'norm': (3, 3, 5)}, {'low': (1, 3, 2), 'norm': (1, 2, 2)}]
TOL = 1e-12


def solve(mass=15, low=(1, 2, 3), norm=(2, 3, 5)):
    w, f, s = (Fraction(mass * x, sum(low)) for x in low)
    k = f / norm[1]
    return float(k * norm[0] - w + k * norm[2] - s)


def check(mass=15, low=(1, 2, 3), norm=(2, 3, 5)):
    unit = Fraction(mass, sum(low))
    have = [unit * x for x in low]
    scale = have[1] / norm[1]
    want = [scale * x for x in norm]
    return float(sum(want) - sum(have))
