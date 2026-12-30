"""ข้อ 93 — f′(1)/2 = 3, so g(x) = 6(x − 1) + 2 = 6x − 4 and the integral from 2 to 3 is 15 − 4 = 11.

``check`` takes a curve with the given limit and adds strips under its tangent; L is the limit."""
PARAMS = {'L': 3}
ANSWER = 11
VARIANTS = [{'L': 5}]


def solve(L=3):
    return 2 * L * 1.5 + 2


def check(L=3):
    def f(x):
        # f(1 + h) − f(1) = L(h² + 2h) + h³
        h = x - 1
        return 2 + L * (h * h + 2 * h) + h ** 3
    e = 1e-5
    slope = (f(1 + e) - f(1 - e)) / (2 * e)
    n = 100
    return round(sum(2 + slope * (2 + (i + 0.5) / n - 1) for i in range(n)) / n, 6)
