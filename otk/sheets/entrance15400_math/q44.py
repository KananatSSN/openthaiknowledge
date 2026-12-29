"""ข้อ 44 — Σx² = nx̄² means no spread: all equal, not all 0. The households buy 1.2 papers on average, 3.60 baht.

``check`` looks for a counterexample and lists 100 households."""
PARAMS = {'claim': 3}                           # baht a day in statement 2
ANSWER = 'ไม่มี'
VARIANTS = [{'claim': 3.6}]


def solve(claim=3):
    return '(2)' if claim == 3.6 else 'ไม่มี'


def check(claim=3):
    sets = [(a, b, c) for a in range(-3, 4) for b in range(-3, 4) for c in range(-3, 4) if 3 * (a * a + b * b + c * c) == (a + b + c) ** 2]
    one = all(v == (0, 0, 0) for v in sets)
    thai, nation = set(range(60)), set(range(40, 100))           # everybody buys at least one
    pay = [3 * ((h in thai) + (h in nation)) for h in range(100)]
    two = min(pay) >= 3 and abs(sum(pay) / 100 - claim) < 1e-9
    return ', '.join(f'({i})' for i, v in enumerate((one, two), 1) if v) or 'ไม่มี'
