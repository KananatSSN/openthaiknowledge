"""ข้อ 35 — 3 green L shirts and 1 orange S shirt out of 50: 4/50 = 0.08.

``first`` and ``second`` are (size, colour). ``check`` lists the shirts."""
COLOURS = ('แดง', 'เขียว', 'เหลือง', 'น้ำเงิน', 'ส้ม')
TABLE = {'S': (2, 1, 2, 3, 1), 'M': (4, 5, 5, 2, 3), 'L': (3, 3, 3, 4, 5), 'XL': (1, 1, 0, 1, 1)}
PARAMS = {'first': ('L', 'เขียว'), 'second': ('S', 'ส้ม')}
ANSWER = 0.08
VARIANTS = [{'second': ('M', 'แดง')}, {'first': ('XL', 'เหลือง')}]


def solve(first=('L', 'เขียว'), second=('S', 'ส้ม')):
    return sum(TABLE[s][COLOURS.index(c)] for s, c in (first, second)) / sum(map(sum, TABLE.values()))


def check(first=('L', 'เขียว'), second=('S', 'ส้ม')):
    shirts = [(s, c) for s, row in TABLE.items() for c, n in zip(COLOURS, row) for _ in range(n)]
    return sum(x in (first, second) for x in shirts) / len(shirts)
