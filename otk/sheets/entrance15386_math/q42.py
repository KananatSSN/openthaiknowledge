"""ข้อ 42 — A = (2, ∞); squaring shows B holds for every x ≥ 2.

``check`` tests eighths."""
PARAMS = {'c': 8}                               # 2^(2x) − 2^(x + 1) − c > 0
ANSWER = '1'
VARIANTS = [{'c': 0}]


def solve(c=8):
    # c = 0: A = (1, ∞), which takes in B
    return {8: '1', 0: '2'}[c]


def check(c=8):
    xs = [k / 8 for k in range(1, 161)]
    A = {x for x in xs if 4 ** x - 2 ** (x + 1) - c > 1e-9}
    B = {x for x in xs if x >= 2 and (2 * x - 2) ** 0.5 - (x - 2) ** 0.5 >= 1 - 1e-12}
    return ', '.join(str(i) for i, t in enumerate((A <= B, B <= A, not A & B, A | B == set(xs)), 1) if t)
