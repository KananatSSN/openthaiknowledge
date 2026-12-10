"""ข้อ 19 — 50 min + 35 min = 85 min = 1 h 25 min (option 1).

Each amount is (hours, minutes), 60 small units to a big one. The answer is the result as (hours, minutes). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(0, 50), (0, 35)], 'signs': [1, 1], 'base': 60, 'mult': 1, 'div': 1}
ANSWER = (1, 25)
VARIANTS = [{'terms': [(0, 50), (0, 25)]}, {'terms': [(0, 45), (0, 35)]}, {'terms': [(0, 40), (0, 55)]}]


def solve(terms=[(0, 50), (0, 35)], signs=[1, 1], base=60, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(0, 50), (0, 35)], signs=[1, 1], base=60, mult=1, div=1):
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
