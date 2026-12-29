"""ข้อ 8 — 1 Δ a = 1, not a, so 1 is no identity and there are no inverses; (2³)² ≠ 2^(3²).

``check`` tests small numbers."""
PARAMS = {'op': 'power'}                        # aᵇ, or ab
ANSWER = 'ไม่มี'
VARIANTS = [{'op': 'times'}]


def solve(op='power'):
    return 'ไม่มี' if op == 'power' else '(1), (3)'


def check(op='power'):
    def f(a, b):
        return a ** b if op == 'power' else a * b
    S = range(5)
    one = all(f(a, 1) == a == f(1, a) for a in S)
    two = one and all(f(a, 0) == 1 == f(0, a) for a in S)
    three = all(f(f(a, b), c) == f(a, f(b, c)) for a in S for b in S for c in S)
    return ', '.join(f'({i})' for i, v in enumerate((one, two, three), 1) if v) or 'ไม่มี'
