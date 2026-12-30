"""ข้อ 22 — The draw is Korea–Uruguay. If Portugal beats Korea, Portugal's defeat may come from Ghana, and then Uruguay beats Ghana:
statement 1 is false; the three others hold in every table.

``check`` lists all 3⁶ tables; uruguay = True keeps only the tables in which Uruguay beats Portugal."""
from itertools import product

PARAMS = {'uruguay': False}
ANSWER = '1'
VARIANTS = [{'uruguay': True}]


def solve(uruguay=False):
    # tables: Portugal loses to Korea, to Uruguay or to Ghana, and each case fixes the rest
    # (P–K, P–G, K–G, U–G) as winners
    cases = {'K': ('K', 'P', 'G', 'U'), 'U': ('P', 'P', 'K', 'G'), 'G': ('P', 'G', 'K', 'U')}
    rows = [cases['U']] if uruguay else list(cases.values())
    bad = []
    if any(r[0] == 'P' and r[3] != 'G' for r in rows):
        bad.append('1')
    if any(r[0] == 'K' and r[3] != 'U' for r in rows):
        bad.append('2')
    return ', '.join(bad) or 'ไม่มี'


def check(uruguay=False):
    games = ('PK', 'PU', 'PG', 'KU', 'KG', 'UG')
    want = {'P': (2, 0, 1), 'K': (1, 1, 1), 'U': (1, 1, 1), 'G': (1, 0, 2)}
    rows = []
    for r in product((1, 0, -1), repeat=6):
        got = {t: [0, 0, 0] for t in 'PKUG'}
        for (a, b), v in zip(games, r):
            got[a][1 - v] += 1
            got[b][1 + v] += 1
        if all(tuple(got[t]) == want[t] for t in got):
            d = dict(zip(games, r))
            if not uruguay or d['PU'] == -1:
                rows.append(d)
    good = (all(d['PK'] != 1 or d['UG'] == -1 for d in rows), all(d['PK'] != -1 or d['UG'] == 1 for d in rows),
            all(d['KG'] == 1 or d['UG'] == 1 for d in rows), all(d['PK'] == 1 or d['PU'] == 1 for d in rows))
    return ', '.join(k for k, ok in zip('1234', good) if not ok) or 'ไม่มี'
