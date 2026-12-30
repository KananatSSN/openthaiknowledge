"""ข้อ 28 — 1 + 2 + 4 + 16 + 64 + 256.

``check`` doubles along the columns; w is the last picture by rows."""
PARAMS = {'w': ('101', '110', '101')}
ANSWER = 343
VARIANTS = [{'w': ('101', '010', '101')}]


def solve(w=('101', '110', '101')):
    return sum(2 ** (r + 3 * c) for r in range(3) for c in range(3) if w[r][c] == '1')


def check(w=('101', '110', '101')):
    def value(rows):
        bits = ''.join(rows[r][c] for c in range(3) for r in range(3))
        return int(bits[::-1], 2)
    assert value(('000', '110', '010')) == 50 and value(('101', '100', '010')) == 99 and value(('000', '010', '100')) == 20
    return value(w)

