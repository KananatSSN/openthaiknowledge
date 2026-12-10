"""ข้อ 14 — 56 kg − 48 kg 300 g = 7 kg 700 g (option 2).

Each amount is (kilograms, grams), 1000 small units to a big one. The answer is the result as (kilograms, grams). ``solve`` converts to small units and back with divmod; ``check`` works column by column, carrying and borrowing."""

PARAMS = {'terms': [(56, 0), (48, 300)], 'signs': [1, -1], 'base': 1000, 'mult': 1, 'div': 1}
ANSWER = (7, 700)
VARIANTS = [{'terms': [(56, 0), (49, 850)]}, {'terms': [(60, 0), (48, 300)]}, {'terms': [(35, 200), (32, 650)]}]


def solve(terms=[(56, 0), (48, 300)], signs=[1, -1], base=1000, mult=1, div=1):
    t = sum(s * (b * base + m) for s, (b, m) in zip(signs, terms)) * mult
    q, r = divmod(t, div)
    return divmod(q, base) if r == 0 else None


def check(terms=[(56, 0), (48, 300)], signs=[1, -1], base=1000, mult=1, div=1):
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
