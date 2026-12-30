"""ข้อ 24 — All but the stairs and the square of nine show a side of at most 3 places in an L.

``check`` compares widths first; k lists the shapes and the hole is 3 places in an L."""
PARAMS = {'k': (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}
ANSWER = 9
VARIANTS = [{'k': (0, 1, 2, 3, 5, 9, 10)}]


SHAPES = (
    '000 100 001 101 002 102', '000 100 010 110 011 111', '000 100 110', '000 100 200', '000 001',
    '000 010 011 020 021 022', '000 010 020 110', '000 100 010 011', '000 100 200 210 310',
    '000 010 020 100 110 120 200 210 220', '000 100 110 111')


def solve(k=(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)):
    hole = {(0, 0), (1, 0), (1, 1)}
    def turned(p):
        for _ in range(4):
            p = {(-y, x) for x, y in p}
            for s in (p, {(y, x) for x, y in p}):
                a, b = min(x for x, _ in s), min(y for _, y in s)
                for i, j in ((0, 0), (0, 1), (1, 0), (1, 1)):
                    yield {(x - a + i, y - b + j) for x, y in s}
    def fits(text):
        cubes = [tuple(map(int, t)) for t in text.split()]
        shadows = [{c[:i] + c[i + 1:] for c in cubes} for i in range(3)]
        return any(t <= hole for s in shadows for t in turned(s))
    return sum(fits(SHAPES[i]) for i in k)


def check(k=(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)):
    def fits(text):
        cubes = [tuple(map(int, t)) for t in text.split()]
        for i in range(3):
            shadow = {c[:i] + c[i + 1:] for c in cubes}
            wide = max(len({s[j] for s in shadow}) for j in (0, 1))
            if wide <= 2 and len(shadow) <= 3:
                return True
        return False
    return sum(fits(SHAPES[i]) for i in k)

