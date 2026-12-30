"""ข้อ 72 — The domain is [1/2, 3] and f decreases, so the least value is f(3) = 2⁻⁶ = 1/64.

``check`` samples the domain; c is the 3 in 7x − 3."""
PARAMS = {'c': 3}
ANSWER = 1 / 64
VARIANTS = [{'c': 5}]


def solve(c=3):
    return 2 ** (-(7 + (49 - 8 * c) ** 0.5) / 2)


def check(c=3):
    xs = [k / 1000 for k in range(-1000, 5001)]
    return min(2 ** (-2 * x) for x in xs if 2 * x * x <= 7 * x - c + 1e-12)
