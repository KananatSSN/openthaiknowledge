"""ข้อ 23 — the parabolas meet at the origin and (−2, 2); a circle on that diameter is x(x + 2) + y(y − 2) = 0.

``check`` finds the second point by halving and expands from the centre."""
PARAMS = {'p': 2, 'q': 2}
ANSWER = '2, -2'
VARIANTS = [{'p': 4, 'q': 4}, {'p': 1, 'q': 8}]


def solve(p=2, q=2):
    x = -(q * p * p) ** (1 / 3)
    y = x * x / p
    return f'{round(-x, 6):g}, {round(-y, 6):g}'


def check(p=2, q=2):
    lo, hi = -100.0, -1e-6              # (x²/p)² + qx changes sign once here
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if (mid * mid / p) ** 2 + q * mid > 0 else (lo, mid)
    centre = lo / 2, lo * lo / p / 2
    return f'{round(-2 * centre[0], 6):g}, {round(-2 * centre[1], 6):g}'
