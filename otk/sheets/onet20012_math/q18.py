"""ข้อ 18 — 15 is not three times 11; from month 1 to 4 only photography falls (8 to 3); films go from 8 to 19: ข and ค.

``bars`` holds months 1–4 for reading, photography and films. The answer lists the correct statements.
``check`` looks at each statement another way."""

PARAMS = {'bars': ((11, 11, 15, 14), (8, 7, 6, 3), (8, 19, 16, 9))}
ANSWER = 'ข, ค'
VARIANTS = [{'bars': ((11, 5, 15, 14), (8, 7, 6, 3), (8, 19, 16, 9))}, {'bars': ((11, 11, 15, 2), (8, 7, 6, 3), (8, 19, 16, 9))},
            {'bars': ((11, 11, 15, 14), (8, 7, 6, 3), (8, 14, 16, 9))}]


def solve(bars=PARAMS['bars']):
    read, photo, film = bars
    falls = [b[0] - b[3] for b in bars]
    return ', '.join(k for k, t in (('ก', read[2] == 3 * read[1]),
                                    ('ข', falls[1] == max(falls) and falls.count(max(falls)) == 1),
                                    ('ค', film[0] < 10 and film[1] > 15)) if t)


def check(bars=PARAMS['bars']):
    names = ('read', 'photo', 'film')
    order = sorted(names, key=lambda k: bars[names.index(k)][3] - bars[names.index(k)][0])
    out = []
    if bars[0][2] / bars[0][1] == 3:
        out.append('ก')
    if order[0] == 'photo':
        out.append('ข')
    if bars[2][0] in range(10) and bars[2][1] not in range(16):
        out.append('ค')
    return ', '.join(out)
