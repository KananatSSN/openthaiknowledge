"""ข้อ 3.5 — Bas 45 − 15 = 30, Bew 27 − 18 = 9, Bow 42 − 18 = 24, BB 45 − 5 = 40: the gap is 40 − 9 = 31.

The answer is the gap. Each player is (stages played, right fraction). ``check`` scores stage by stage."""

from fractions import Fraction

PARAMS = {'players': ((60, (3, 4)), (45, (3, 5)), (60, (7, 10)), (50, (9, 10)))}
ANSWER = 31
VARIANTS = [{'players': ((60, (3, 4)), (45, (2, 5)), (60, (7, 10)), (50, (9, 10)))}, {'players': ((60, (3, 4)), (45, (3, 5)), (60, (7, 10)))}, {'players': ((60, (4, 5)), (45, (3, 5)), (60, (1, 2)), (50, (9, 10)))}]


def solve(players=((60, (3, 4)), (45, (3, 5)), (60, (7, 10)), (50, (9, 10)))):
    sc = [Fraction(n * a, b) * 2 - n for n, (a, b) in players]
    v = max(sc) - min(sc)
    return int(v) if v.denominator == 1 else float(v)


def check(players=((60, (3, 4)), (45, (3, 5)), (60, (7, 10)), (50, (9, 10)))):
    sc = []
    for n, (a, b) in players:
        right = n * a // b
        sc.append(sum(1 if i < right else -1 for i in range(n)))
    return max(sc) - min(sc)
