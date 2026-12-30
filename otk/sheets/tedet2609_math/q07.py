"""ข้อ 7 — The glass holds the least and the bowl the most, so Olive and Luna are right.

``check`` tests the four sentences; v lists the sizes of A, B and C from the picture (1 smallest)."""
PARAMS = {'v': (1, 2, 3)}
ANSWER = 2
VARIANTS = [{'v': (2, 1, 3)}]


def solve(v=(1, 2, 3)):
    a, b, c = v
    return (a > b) + (c > b) + (c == max(v)) + (b == min(v))


def check(v=(1, 2, 3)):
    order = ''.join(sorted('ABC', key=lambda k: v['ABC'.index(k)]))
    return [order.index('A') > order.index('B'), order.index('C') > order.index('B'), order[-1] == 'C', order[0] == 'B'].count(True)

