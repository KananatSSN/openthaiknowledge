"""ข้อ 9 — A is 1 ≤ |x| < 2, so A′ is |x| < 1 or |x| ≥ 2 and B fills the gap.

``check`` tests eighths."""
PARAMS = {'u': 3}                               # B: 1 ≤ |x| ≤ u
ANSWER = '4'
VARIANTS = [{'u': 1.5}]


def solve(u=3):
    return '4' if u >= 2 else 'ไม่มี'


def check(u=3):
    G = [k / 8 for k in range(-48, 49)]

    def inside(x):
        a = abs(x) != 2 and (abs(x) - 1) / (abs(x) - 2) <= 0
        return not a or 1 <= abs(x) <= u
    opts = (lambda x: 1 <= abs(x) <= 3, lambda x: abs(x) >= 2, lambda x: abs(x) <= 3, lambda x: True)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(inside(x) == o(x) for x in G)) or 'ไม่มี'
