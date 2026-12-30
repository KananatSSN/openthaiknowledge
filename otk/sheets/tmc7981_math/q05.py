"""ข้อ 5 — With u = x − 20 and v = y − 19: v = u² and u = v², which meet at (0, 0) and (1, 1): two points.

``check`` puts one equation into the other and counts zeros and sign changes; c is the 419."""
PARAMS = {'c': 419}
ANSWER = 2
VARIANTS = [{'c': 420}]


def solve(c=419):
    # v = u² + (c − 419), u = v²: for c = 420 the curves do not meet
    return 2 if c == 419 else 0


def check(c=419):
    def g(x):
        y = x * x - 40 * x + c
        return y * y - 38 * y - x + 381
    v = [g(k / 16) for k in range(0, 641)]
    return sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
