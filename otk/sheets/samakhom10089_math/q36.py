"""ข้อ 36 — The range of r⁻¹ is the domain of r: every x < 0, and x > 0 with 1/x ≤ x², i.e. x ≥ 1.

``check`` searches for a y for each x on a grid; c is the constant in xy ≥ c."""
PARAMS = {'c': 1}
ANSWER = '(−∞, 0) ∪ [1, ∞)'
VARIANTS = [{'c': 8}]


def solve(c=1):
    return f'(−∞, 0) ∪ [{round(c ** (1 / 3))}, ∞)'


def check(c=1):
    ys = [k / 8 for k in range(-1000, 1001)]
    xs = [k / 8 for k in range(-40, 41)]
    domain = [x for x in xs if any(y <= x * x and x * y >= c for y in ys + [x * x])]
    negative, positive = [x for x in domain if x < 0], [x for x in domain if x >= 0]
    assert negative == [x for x in xs if x < 0] and positive == [x for x in xs if x >= positive[0]]
    return f'(−∞, 0) ∪ [{positive[0]:g}, ∞)'
