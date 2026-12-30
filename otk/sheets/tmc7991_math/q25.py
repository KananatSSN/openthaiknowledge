"""ข้อ 25 — P(x) = (x + 5)² − 5, so four times P is (x + 5)¹⁶ − 5: two real zeros.

``check`` counts sign changes; c is the constant 20."""
PARAMS = {'c': 20}
ANSWER = 2
VARIANTS = [{'c': 22}]


def solve(c=20):
    # with y = x + 5 the map is y → y² + (c − 20); go back from y² = 25 − c through the square roots
    values = [s * (25 - c) ** 0.5 for s in (1, -1)]
    for _ in range(3):
        values = [s * (v - (c - 20)) ** 0.5 for v in values if v - (c - 20) > 0 for s in (1, -1)]
    return len(values)


def check(c=20):
    def p(x):
        for _ in range(4):
            x = x * x + 10 * x + c
        return x
    v = [p(k / 1000 + 0.00037) for k in range(-9000, 0)]
    return sum(a * b < 0 for a, b in zip(v, v[1:]))
