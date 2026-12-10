"""ข้อ 19 — the busiest slot is 16–18 (385), not 8–10, so ก is false; cars total 874 and motorcycles 872, 2 apart (ข true); at 18–20
there are 120 cars against 100 motorcycles, not 20% (ค false). One statement is true.

The answer is the number of true statements. ``check`` recomputes with floats."""

from fractions import Fraction

PARAMS = {'cars': (125, 140, 96, 98, 110, 185, 120), 'motos': (148, 155, 84, 80, 105, 200, 100)}
ANSWER = 1
VARIANTS = [{'cars': (125, 240, 96, 98, 110, 185, 120)}, {'motos': (148, 155, 84, 80, 105, 200, 600)}, {'cars': (125, 140, 96, 98, 110, 185, 122)}]


def solve(cars=(125, 140, 96, 98, 110, 185, 120), motos=(148, 155, 84, 80, 105, 200, 100)):
    tot = [c + m for c, m in zip(cars, motos)]
    sts = [tot.index(max(tot)) == 1, abs(sum(cars) - sum(motos)) == 2, Fraction(cars[6], motos[6]) == Fraction(1, 5)]
    return sum(sts)


def check(cars=(125, 140, 96, 98, 110, 185, 120), motos=(148, 155, 84, 80, 105, 200, 100)):
    tot = [c + m for c, m in zip(cars, motos)]
    sts = [all(tot[1] > t for i, t in enumerate(tot) if i != 1), abs(sum(cars) - sum(motos) - 2) < 1e-9 or abs(sum(motos) - sum(cars) - 2) < 1e-9,
           abs(cars[6] / motos[6] - 0.2) < 1e-9]
    return sum(sts)
