"""ข้อ 1 — A − B = {1, …, 5} and B − A has the two members {1, 2} and {3, 4, 5}, so their union has 7 members, an odd number.

``pairs`` are the sets that stand in B in place of the numbers up to ``start`` − 1. The answer lists the false options by number.
``check`` builds the sets up to 50."""
PARAMS = {'sets': ((1, 2), (3, 4, 5)), 'start': 6}
ANSWER = '3'
VARIANTS = [{'sets': ((1, 2), (3, 4, 5), (6,))}, {'start': 7}]


def solve(sets=((1, 2), (3, 4, 5)), start=6):
    only_a, only_b = start - 1, len(set(sets))
    options = (only_a == 5, 2 ** only_b == 4, (only_a + only_b) % 2 == 0, start == 6)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'


def check(sets=((1, 2), (3, 4, 5)), start=6):
    A = set(range(1, 51))
    B = {frozenset(s) for s in sets} | set(range(start, 51))
    power = 1
    for _ in B - A:
        power *= 2
    options = (len(A - B) == 5, power == 4, len(A ^ B) % 2 == 0, A & B == {n for n in A if n > 5})
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'
