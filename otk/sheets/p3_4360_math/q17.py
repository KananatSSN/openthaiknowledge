"""ข้อ 17 — 5 km 350 m − 3 km 185 m = 2 km 165 m (option 1).

Each amount is (kilometres, metres), 1000 small units to a big one. The answer is the result as (kilometres, metres). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(5, 350), (3, 185)], 'signs': [1, -1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (2, 165)
VARIANTS = [{'terms': [(5, 350), (3, 485)]}, {'terms': [(6, 0), (3, 185)]}, {'terms': [(2, 75), (1, 950)]}]


def solve(terms=[(5, 350), (3, 185)], signs=[1, -1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(5, 350), (3, 185)], signs=[1, -1], base=1000, mult=1, div=1):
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
