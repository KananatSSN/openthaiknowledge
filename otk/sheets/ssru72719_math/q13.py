"""ข้อ 3 (digest 13) — f = cx² + 1 (c = 2) on [−1, 1], P = {−1, −1/2, 0, 1/2, 1}: on each piece f is monotone, so its max and min are at
the ends: U(P, f) = (1/2)(3 + 3/2 + 3/2 + 3) = 9/2 and L(P, f) = (1/2)(3/2 + 1 + 1 + 3/2) = 5/2.

The answer is the upper sum. ``check`` samples each piece on a fine grid for its max and min.
"""

PARAMS = {"c": 2.0}
P = (-1.0, -0.5, 0.0, 0.5, 1.0)
ANSWER = 4.5
VARIANTS = [{"c": 1.0}, {"c": -2.0}, {"c": 0.5}]
TOL = 1e-9
NOTE = "The graph the item also asks for is not recorded."


def solve(c=2.0):
    total = 0.0
    for a, b in zip(P, P[1:]):
        ends = (c * a * a + 1, c * b * b + 1)
        total += (b - a) * (max(ends))
    return total


def check(c=2.0):
    total = 0.0
    for a, b in zip(P, P[1:]):
        vals = [c * (a + (b - a) * i / 1000) ** 2 + 1 for i in range(1001)]
        total += (b - a) * max(vals)
    return total
