"""ข้อ 8 — The group of four figures goes on. The answer is the option number.

``check`` compares with the cells four places before and after; g is the row and o the options."""
PARAMS = {'g': 'PCTSPCTSPC.SP', 'o': 'CTSPH'}
ANSWER = 2
VARIANTS = [{'g': 'PCTSPCTSP.TSP', 'o': 'CTSPH'}]


def solve(g='PCTSPCTSPC.SP', o='CTSPH'):
    k = g.index('.')
    return o.index('PCTS'[k % 4]) + 1


def check(g='PCTSPCTSPC.SP', o='CTSPH'):
    k = g.index('.')
    near = {g[j] for j in range(len(g)) if j != k and (j - k) % 4 == 0}
    return o.index(near.pop()) + 1 if len(near) == 1 else None

