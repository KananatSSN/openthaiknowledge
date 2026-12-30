"""ข้อ 2 — Six shapes, then again. The answer is the option number.

``check`` compares with later places; o lists the options: star S, triangle T, circle C, square Q, heart H."""
PARAMS = {'o': 'TCHSQ'}
ANSWER = 1
VARIANTS = [{'o': 'CHSQT'}]


def solve(o='TCHSQ'):
    row = 'STCQH?STCQHTSTCQHT'
    block = row[6:12]
    assert row[12:18] == block and row[:5] == block[:5]
    return o.index(block[5]) + 1


def check(o='TCHSQ'):
    row = 'STCQH?STCQHTSTCQHT'
    seen = {row[k] for k in range(len(row)) if k % 6 == row.index('?') and row[k] != '?'}
    return o.find(seen.pop()) + 1 if len(seen) == 1 else None

