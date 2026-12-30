"""ข้อ 24 — Read from the other side, the last sign comes first.

``check`` puts the points in columns; s lists the pressed signs."""
PARAMS = {'s': ('01/10', '10/11', '11/10')}
ANSWER = 405
VARIANTS = [{'s': ('11/10', '10/11', '01/01')}]


def solve(s=('01/10', '10/11', '11/10')):
    table = ('01/11', '10/00', '10/10', '11/00', '11/01', '10/01', '11/10', '11/11', '10/11', '01/10')
    return int(''.join(str(table.index('/'.join(r[::-1] for r in t.split('/')))) for t in reversed(s)))


def check(s=('01/10', '10/11', '11/10')):
    # points 1 and 2 on the left, 4 and 5 on the right
    names = {'1': 1, '12': 2, '14': 3, '145': 4, '15': 5, '124': 6, '1245': 7, '125': 8, '24': 9, '245': 0}
    number = 0
    for t in s[::-1]:
        up, low = t.split('/')
        points = ''.join(name for name, c in zip('1245', (up[1], low[1], up[0], low[0])) if c == '1')
        number = 10 * number + names[points]
    return number

