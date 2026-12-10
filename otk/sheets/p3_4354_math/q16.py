"""ข้อ 16 — 6 m 70 cm − 4 m 35 cm = 2 m 35 cm (option 2).

Each amount is (metres, centimetres), 100 small units to a big one. The answer is the result as (metres, centimetres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(6, 70), (4, 35)], 'signs': [1, -1], 'base': 100, 'mult': 1, 'div': 1}
ANSWER = (2, 35)
VARIANTS = [{'terms': [(6, 70), (4, 85)]}, {'terms': [(8, 0), (4, 35)]}, {'terms': [(3, 15), (1, 90)]}]


def solve(terms=[(6, 70), (4, 35)], signs=[1, -1], base=100, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(6, 70), (4, 35)], signs=[1, -1], base=100, mult=1, div=1):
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
