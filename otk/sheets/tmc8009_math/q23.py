"""ข้อ 23 — The draw is Spain–Germany. If Japan beats Spain, Japan's defeat may come from Costa Rica, and then Germany beats Costa Rica:
statement 1 is false; the three others hold in every table.

``check`` lists all 3⁶ tables (P Japan, K Spain, U Germany, G Costa Rica); germany = True keeps only the tables in which Germany beats Japan."""
from itertools import product

PARAMS = {'germany': False}
ANSWER = '1'
VARIANTS = [{'germany': True}]


def solve(germany=False):
    # tables: Japan loses to Spain, to Germany or to Costa Rica, and each case fixes the rest
    # (P–K, P–G, K–G, U–G) as winners
    cases = {'K': ('K', 'P', 'G', 'U'), 'U': ('P', 'P', 'K', 'G'), 'G': ('P', 'G', 'K', 'U')}
    rows = [cases['U']] if germany else list(cases.values())
    bad = []
    if any(r[0] == 'P' and r[3] != 'G' for r in rows):
        bad.append('1')
    if any(r[0] == 'K' and r[3] != 'U' for r in rows):
        bad.append('2')
    return ', '.join(bad) or 'ไม่มี'


def check(germany=False):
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
            if not germany or d['PU'] == -1:
                rows.append(d)
    good = (all(d['PK'] != 1 or d['UG'] == -1 for d in rows), all(d['PK'] != -1 or d['UG'] == 1 for d in rows),
            all(d['KG'] == 1 or d['UG'] == 1 for d in rows), all(d['PK'] == 1 or d['PU'] == 1 for d in rows))
    return ', '.join(k for k, ok in zip('1234', good) if not ok) or 'ไม่มี'

