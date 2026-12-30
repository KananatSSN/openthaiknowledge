"""ข้อ 6 — D_f = ℝ, R_f = R_g = [0, ∞), D_g = [−1, ∞): statements 3 and 4 hold.

``check`` compares intervals through sample points; s is the 1 in g(x) = √(x + s)."""
PARAMS = {'s': 1}
ANSWER = 2
VARIANTS = [{'s': 0}]


def solve(s=1):
    return 2 + (s <= 0)


def check(s=1):
    net = [k / 4 for k in range(-200, 201)]
    df, dg = set(net), {x for x in net if x + s >= 0}
    # y is a value of f when y = x + 1 or y = −x − 1 has a solution with |x + 1| = y; of g when y ≥ 0 and x = y² − s is allowed
    rf = {y for y in net if abs((y - 1) + 1) == y}
    rg = {y for y in net if y >= 0 and (y * y - s) + s >= 0}
    return (df <= rf) + (dg <= rg) + (rf <= dg) + (rg <= df)
