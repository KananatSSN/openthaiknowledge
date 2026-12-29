"""ข้อ 1 — Halving any positive rational or irrational number gives a smaller one of the same kind, so neither statement holds.

The answer lists the true statements. ``shrink`` is the divisor. ``check`` writes the candidates as p + q√2 and compares them with their quotients."""
PARAMS = {'shrink': 2, 'whole_numbers': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'shrink': 3}, {'whole_numbers': True}]


def solve(shrink=2, whole_numbers=False):
    # among whole numbers 1 is the least positive one, and none of them is irrational
    return 'ก' if whole_numbers else 'ไม่มี'


def check(shrink=2, whole_numbers=False):
    if whole_numbers:
        least = min(n for n in range(1, 50))
        return 'ก' if all(least <= n for n in range(1, 50)) else 'ไม่มี'
    true = []
    for name, start in (('ก', (1.0, 0.0)), ('ข', (0.0, 1.0))):
        p, q = start
        has_least = True
        for _ in range(20):
            smaller = (p / shrink, q / shrink)
            if 0 < smaller[0] + smaller[1] * 2 ** 0.5 < p + q * 2 ** 0.5:
                has_least = False
            p, q = smaller
        if has_least:
            true.append(name)
    return ', '.join(true) or 'ไม่มี'
