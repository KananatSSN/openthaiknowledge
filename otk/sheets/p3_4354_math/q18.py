"""ข้อ 18 — 3 m 80 cm − 2 m 40 cm = 1 m 40 cm (option 3).

Each amount is (metres, centimetres), 100 small units to a big one. The answer is the result as (metres, centimetres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(3, 80), (2, 40)], 'signs': [1, -1], 'base': 100, 'mult': 1, 'div': 1}
ANSWER = (1, 40)
VARIANTS = [{'terms': [(3, 80), (2, 95)]}, {'terms': [(5, 10), (2, 40)]}, {'terms': [(1, 0), (0, 45)]}]


def solve(terms=[(3, 80), (2, 40)], signs=[1, -1], base=100, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(3, 80), (2, 40)], signs=[1, -1], base=100, mult=1, div=1):
    big, small = 0, 0
    for s, (b, m) in zip(signs, terms):
        for _ in range(mult):
            big, small = big + s * b, small + s * m
            while small >= base:
                big, small = big + 1, small - base
            while small < 0:
                big, small = big - 1, small + base
    if div != 1:
        qb, rb = divmod(big, div)
        qs, rs = divmod(rb * base + small, div)
        if rs:
            return None
        big, small = qb, qs
    return (big, small)
