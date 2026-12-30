"""ข้อ 30 — Scissors, paper and stone from the other side give the first win in game 5.

``check`` lists the games by hand signs; s is the first sign of the robot."""
from itertools import permutations

PARAMS = {'s': 'scissors'}
ANSWER = 5
VARIANTS = [{'s': 'stone'}]


def solve(s='scissors'):
    beats = {'scissors': 'paper', 'paper': 'stone', 'stone': 'scissors'}
    worst = 0
    for signs in permutations(beats):
        mine, game = s, 1
        while beats[mine] != signs[(game - 1) % 3]:
            order = ('paper', 'stone', 'scissors') if mine == signs[(game - 1) % 3] else ('scissors', 'stone', 'paper')
            mine = next(x for x in order if x != mine)
            game += 1
            assert game < 50
        worst = max(worst, game)
    return worst


def check(s='scissors'):
    # numbers 0 scissors, 1 stone, 2 paper: x + 1 beats x
    start = {'scissors': 0, 'stone': 1, 'paper': 2}[s]
    after_loss, after_draw = {0: 1, 1: 0, 2: 0}, {0: 2, 1: 2, 2: 1}
    games = []
    for first in range(3):
        for step in (1, 2):
            me, you, n = start, first, 1
            while (me - you) % 3 != 1 and n < 50:
                me = after_draw[me] if me == you else after_loss[me]
                you = (you + step) % 3
                n += 1
            games.append(n)
    return max(games) if max(games) < 50 else None
