"""ข้อ 18 — Two turns down and two to the right undo each other.

``check`` turns a small picture of the 9 over; m lists the directions."""
PARAMS = {'m': 'DRDRD'}
ANSWER = 4
VARIANTS = [{'m': 'DDRDR'}]


def solve(m='DRDRD'):
    return next(k for k in range(1, 6) if m[:k].count('D') % 2 == 0 == m[:k].count('R') % 2)


def check(m='DRDRD'):
    nine = ('###', '#.#', '###', '..#', '###')
    g = nine
    for k, d in enumerate(m, 1):
        g = g[::-1] if d == 'D' else tuple(row[::-1] for row in g)
        if g == nine:
            return k

