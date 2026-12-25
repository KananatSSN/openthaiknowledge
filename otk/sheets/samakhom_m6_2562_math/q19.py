"""ข้อ 19 — the first throw never ends the game, and from each square 1 to 6 one face does: 1 − (5/6)⁴ = 671/1296.

``turns`` is the 5. ``check`` follows the chances on the board."""
from fractions import Fraction

PARAMS = {'turns': 5}
ANSWER = Fraction(671, 1296)
VARIANTS = [{'turns': 1}, {'turns': 2}, {'turns': 8}]


def solve(turns):
    return 1 - Fraction(5, 6) ** (turns - 1)


def check(turns):
    now = {0: Fraction(1)}
    for _ in range(turns):
        after = {}
        for at, w in now.items():
            for r in range(1, 7) if at != 7 else (0,):
                to = at + r
                to = 14 - to if to > 7 else to
                after[to] = after.get(to, 0) + (w / 6 if at != 7 else w)
        now = after
    return now.get(7, Fraction(0))
