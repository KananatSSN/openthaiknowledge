"""ข้อ 15 — Game 23 is paper and game 30 scissors. The answer is the option number.

``check`` looks at the printed hands four places apart; g lists the two games and o the options (R rock, S scissors, P paper)."""
PARAMS = {'g': (23, 30), 'o': ('PS', 'PR', 'SP', 'SR', 'RR')}
ANSWER = 4
VARIANTS = [{'g': (21, 28), 'o': ('PS', 'PP', 'SP', 'SR', 'RR')}]


def solve(g=(23, 30), o=('PS', 'PR', 'SP', 'SR', 'RR')):
    beats = {'R': 'P', 'S': 'R', 'P': 'S'}
    return o.index(''.join(beats['RSPR'[(n - 1) % 4]] for n in g)) + 1


def check(g=(23, 30), o=('PS', 'PR', 'SP', 'SR', 'RR')):
    row = 'RSPRRSPRRSPRRS'
    while len(row) < max(g):
        row += row[-4]
    wins = {('P', 'R'), ('R', 'S'), ('S', 'P')}
    return next(k for k, w in enumerate(o, 1) if all((h, row[n - 1]) in wins for h, n in zip(w, g)))

