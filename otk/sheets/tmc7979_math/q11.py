"""ข้อ 11 — Each group plays 8 · 7/2 = 28 games, and the final makes 2 · 28 + 1 = 57.

``check`` lists the games; teams is the number of teams in a group."""
from itertools import combinations

PARAMS = {'teams': 8}
ANSWER = 57
VARIANTS = [{'teams': 6}]


def solve(teams=8):
    return teams * (teams - 1) + 1


def check(teams=8):
    games = {(g, pair) for g in 'AB' for pair in combinations(range(teams), 2)}
    return len(games) + 1

