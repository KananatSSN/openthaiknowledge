"""ข้อ 47 — The standard marks are 2, 1 and 1.5.

``check`` compares the marks with the pass mark 350 + 1.5·100."""
PARAMS = {'z': 1.5}
ANSWER = '2'
VARIANTS = [{'z': 2}]
_O = {(550, 450, 500): '1', (550, 500): '2', (550,): '3', (): '4'}


def solve(z=1.5):
    return _O[tuple(x for x in (550, 450, 500) if (x - 350) / 10000 ** 0.5 >= z)]


def check(z=1.5):
    return _O[tuple(x for x in (550, 450, 500) if x >= 350 and (x - 350) ** 2 >= z * z * 10000)]
