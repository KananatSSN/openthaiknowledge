"""ข้อ 21 — each game knocks one player out, so 10 players need 9 games to leave one winner.

The answer is n − 1. ``check`` plays rounds, pairing players and giving byes."""

PARAMS = {'n': 10}
ANSWER = 9
VARIANTS = [{'n': 16}, {'n': 7}, {'n': 2}]


def solve(n=10):
    return n - 1


def check(n=10):
    left, games = n, 0
    while left > 1:
        g = left // 2
        games += g
        left -= g
    return games
