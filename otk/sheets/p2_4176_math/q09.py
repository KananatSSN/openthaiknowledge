"""ข้อ 9 — 16 m 50 cm − 12 m = 4 m 50 cm (option 3).

Each amount is (metres, centimetres), 100 small units to a big one. The answer is the result as (metres, centimetres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(16, 50), (12, 0)], 'signs': [1, -1], 'base': 100, 'mult': 1, 'div': 1}
ANSWER = (4, 50)
VARIANTS = [{'terms': [(16, 50), (12, 75)]}, {'terms': [(20, 0), (12, 0)]}, {'terms': [(5, 5), (3, 60)]}]


def solve(terms=[(16, 50), (12, 0)], signs=[1, -1], base=100, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(16, 50), (12, 0)], signs=[1, -1], base=100, mult=1, div=1):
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
