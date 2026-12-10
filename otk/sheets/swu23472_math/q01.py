"""ข้อ 1 — A won 3 games, so B lost 3 (3 points); B's other 2 points are 1 win: 4 games.

The answer is the games played. ``check`` tries B's wins."""

from fractions import Fraction

PARAMS = {'a_wins': 3, 'b_pts': 5, 'win': 2, 'lose': 1}
ANSWER = 4
VARIANTS = [{'b_pts': 7}, {'a_wins': 2}, {'win': 3, 'b_pts': 9}]


def solve(a_wins=3, b_pts=5, win=2, lose=1):
    b_wins = Fraction(b_pts - a_wins * lose, win)
    v = a_wins + b_wins
    return int(v) if v.denominator == 1 else None


def check(a_wins=3, b_pts=5, win=2, lose=1):
    return next((a_wins + w for w in range(0, 100) if w * win + a_wins * lose == b_pts), None)
