"""ข้อ 11 — a player stays with the chance (9/20)², so 2000·81/400 = 405 are left on average.

``players`` and ``faces`` are the 2000 and 20. ``check`` lists the two throws of one player."""
from fractions import Fraction

PARAMS = {'players': 2000, 'faces': 20}
ANSWER = 405
VARIANTS = [{'faces': 12}, {'players': 300, 'faces': 30}, {'faces': 10}]


def solve(players, faces):
    return players * Fraction(9, faces) ** 2


def check(players, faces):
    stay = sum(len(str(a)) == 1 and len(str(b)) == 1 for a in range(1, faces + 1) for b in range(1, faces + 1))
    return Fraction(players * stay, faces * faces)
