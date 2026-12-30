"""ข้อ 24 — The draw is Poland–Mexico. If Argentina beats Poland, its defeat may come from Saudi Arabia, and then Mexico beats Saudi Arabia: statement 2 is false; the three others hold.

The answer is the option letter; ``check`` lists all results; third names the games of which statement 3 needs a defeat of Saudi Arabia."""
from itertools import product

PARAMS = {'third': ('PS', 'MS')}
ANSWER = 'B'
VARIANTS = [{'third': ('PS',)}]


def solve(third=('PS', 'MS')):
    # who beats Argentina decides everything: that team loses to nobody but gets its one win there
    good = {1, 2, 3, 4}
    for w in 'PMS':
        beat = {('A', t) for t in 'PMS' if t != w} | {(w, 'A')}
        beat |= {'P': {('S', 'P'), ('M', 'S')}, 'M': {('S', 'M'), ('P', 'S')}, 'S': {('P', 'S'), ('M', 'S')}}[w]
        if w == 'P' and ('M', 'S') not in beat:
            good.discard(1)
        if ('A', 'P') in beat and ('S', 'M') not in beat:
            good.discard(2)
        if not {(g[0], g[1]) for g in third} & beat:
            good.discard(3)
        if not {('A', 'P'), ('A', 'M')} & beat:
            good.discard(4)
    wrong = {1, 2, 3, 4} - good
    return 'E' if len(wrong) > 1 else 'ABCD'[wrong.pop() - 1]


def check(third=('PS', 'MS')):
    games = ('AP', 'AM', 'AS', 'PM', 'PS', 'MS')
    want = {'A': (2, 0, 1), 'P': (1, 1, 1), 'M': (1, 1, 1), 'S': (1, 0, 2)}
    wrong = set()
    for res in product((0, 1, 2), repeat=6):                    # 0: the first team wins, 1: draw, 2: the second wins
        table = {t: [0, 0, 0] for t in 'APMS'}
        for (x, y), r in zip(games, res):
            table[x][r] += 1
            table[y][2 - r] += 1
        if any(tuple(table[t]) != want[t] for t in want):
            continue
        r = dict(zip(games, res))
        wrong |= {n for n, bad in ((1, r['AP'] == 2 and r['MS'] != 0), (2, r['AP'] == 0 and r['MS'] != 2),
                                   (3, all(r[g] != 0 for g in third)), (4, r['AP'] != 0 and r['AM'] != 0)) if bad}
    return 'E' if len(wrong) > 1 else 'ABCD'[wrong.pop() - 1]

