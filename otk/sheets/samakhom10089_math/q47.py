"""ข้อ 47 — s = x + y and t = x/y have sum 13 and product 42; (6, 7) and (7, 6) both give x − 3y = 3.

``check`` solves for x along the curve numerically; the answer lists the values, S and P replace 13 and 42."""
PARAMS = {'S': 13, 'P': 42}
ANSWER = '3'
VARIANTS = [{'S': 10, 'P': 21}]


def solve(S=13, P=42):
    root = (S * S - 4 * P) ** 0.5
    values = set()
    for s in ((S - root) / 2, (S + root) / 2):
        y = s / (S - s + 1)
        values.add(round(s - 4 * y, 6) + 0.0)
    return ', '.join(f'{v:g}' for v in sorted(values))


def check(S=13, P=42):
    # x = ty gives y(t + 1) + t = S and t·y(t + 1) = P
    def f(t):
        return t * (S - t) - P
    values, ts = set(), [k / 7 + 0.01 for k in range(-7, 200)]
    for lo, hi in zip(ts, ts[1:]):
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(80):
                t = (lo + hi) / 2
                lo, hi = (t, hi) if (f(t) < 0) == up else (lo, t)
            y = (S - lo) / (lo + 1)
            assert abs(lo * y + y + lo - S) < 1e-9
            values.add(round(lo * y - 3 * y, 6) + 0.0)
    return ', '.join(f'{v:g}' for v in sorted(values))
