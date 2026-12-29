"""ข้อ 45 — Σ(x − x̄) is 0 in every room, and without the spreads 80 and 65 cannot be compared.

``check`` computes A, and compares standard marks for several spreads."""
PARAMS = {'same': False}                        # both rooms have the same spread
ANSWER = 'ไม่มี'
VARIANTS = [{'same': True}]


def solve(same=False):
    return '(2)' if same else 'ไม่มี'


def check(same=False):
    rooms = ((40, 60, 80), (50, 55, 60, 75))
    a = [sum(x - 60 for x in r) for r in rooms]
    one = a[0] != a[1]
    two = all((80 - 60) / s > (65 - 60) / t for s in (4, 10, 25) for t in (4, 10, 25) if s == t or not same)
    return ', '.join(f'({i})' for i, v in enumerate((one, two), 1) if v) or 'ไม่มี'
