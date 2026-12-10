"""ข้อ 4 — 3 kg 5 ขีด + 4 kg 5 ขีด = 8 kg (option 2).

Each amount is (kilograms, ขีด), 10 small units to a big one. The answer is the result as (kilograms, ขีด). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(3, 5), (4, 5)], 'signs': [1, 1], 'base': 10, 'mult': 1, 'div': 1}
ANSWER = (8, 0)
VARIANTS = [{'terms': [(3, 5), (4, 7)]}, {'terms': [(2, 0), (4, 5)]}, {'terms': [(1, 9), (6, 8)]}]


def solve(terms=[(3, 5), (4, 5)], signs=[1, 1], base=10, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(3, 5), (4, 5)], signs=[1, 1], base=10, mult=1, div=1):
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
