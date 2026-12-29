"""ข้อ 7 — A − C = A, so B loses 4 and 6.

``check`` tests each member of U."""
PARAMS = {'C': (3, 5, 7, 9)}
ANSWER = '3, 5, 7'
VARIANTS = [{'C': (4, 5)}, {'C': (4, 6)}]


def solve(C=(3, 5, 7, 9)):
    return ', '.join(map(str, sorted({3, 4, 5, 6, 7} - ({2, 4, 6} - set(C)))))


def check(C=(3, 5, 7, 9)):
    return ', '.join(str(x) for x in range(2, 11) if not (x in (2, 4, 6) and x not in C) and 3 <= x <= 7)
