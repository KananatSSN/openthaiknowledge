"""ข้อ 8 — 13, 11, 10 and 11 squares.

``check`` takes the other parts from the 45; m is the map."""
PARAMS = {'m': ('AAAAABBBB', 'AAAAABBBB', 'AACADDDDB', 'CCCDDDDDB', 'CCCCCCDDB')}
ANSWER = 10
VARIANTS = [{'m': ('AAAAABBBB', 'AAAAABBBB', 'AACADDDDB', 'CCCDDDDBB', 'CCCCCCBBB')}]


def solve(m=('AAAAABBBB', 'AAAAABBBB', 'AACADDDDB', 'CCCDDDDDB', 'CCCCCCDDB')):
    return min(''.join(m).count(ch) for ch in 'ABCD')


def check(m=('AAAAABBBB', 'AAAAABBBB', 'AACADDDDB', 'CCCDDDDDB', 'CCCCCCDDB')):
    area = {}
    for row in m:
        for ch in row:
            area[ch] = area.get(ch, 0) + 1
    assert sum(area.values()) == 5 * 9
    return sorted(area.values())[0]

