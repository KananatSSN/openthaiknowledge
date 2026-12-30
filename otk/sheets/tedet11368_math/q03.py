"""ข้อ 3 — Two on the left and two on the right.

``check`` takes away the cylinders; p lists the shapes seen from above, round or square."""
PARAMS = {'p': ('oo##', '#o#')}
ANSWER = 4
VARIANTS = [{'p': ('oo##', 'oo#')}]


def solve(p=('oo##', '#o#')):
    return sum(t.count('#') for t in p)


def check(p=('oo##', '#o#')):
    pieces = 4 + 3
    for t in p:
        for x in t:
            pieces -= x == 'o'
    return pieces

