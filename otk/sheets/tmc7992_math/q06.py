"""ข้อ 6 — X is 3 × 2 and Y is 2 × 2, so XY exists and YX does not.

``check`` tries both products; rows is the number of rows of X. The answer says which products exist."""
PARAMS = {'rows': 3}
ANSWER = 'XY'
VARIANTS = [{'rows': 2}]


def solve(rows=3):
    return 'XY, YX' if rows == 2 else 'XY'


def check(rows=3):
    X, Y = [[1, 2], [2, 3], [3, 4]][:rows], [[1, 2], [2, 1]]

    def exists(p, q):
        try:
            for r in p:
                for j in range(len(q[0])):
                    sum(x * y[j] for x, y in zip(r, q, strict=True))
        except ValueError:
            return False
        return True
    return ', '.join(n for n, p, q in (('XY', X, Y), ('YX', Y, X)) if exists(p, q))
