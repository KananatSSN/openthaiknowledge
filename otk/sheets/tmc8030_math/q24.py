"""ข้อ 24 — The host never opens the winning door, so door 1 keeps 1/3 and door 3 has 2/3: none of the options.

The answer lists the two chances. ``check`` adds the exact cases; knows = False lets the host open a door at random."""
from fractions import Fraction

PARAMS = {'knows': True}
ANSWER = (1 / 3, 2 / 3)
VARIANTS = [{'knows': False}]


def solve(knows=True):
    return (1 / 3, 2 / 3) if knows else (1 / 2, 1 / 2)


def check(knows=True):
    weight = {1: Fraction(0), 3: Fraction(0)}
    for prize in (1, 2, 3):
        doors = [d for d in (2, 3) if not knows or d != prize]
        for opened in doors:
            if opened == 2 and prize != 2:
                weight[prize] += Fraction(1, 3) / len(doors)
    total = sum(weight.values())
    return (float(weight[1] / total), float(weight[3] / total))
