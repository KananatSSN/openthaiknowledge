"""ข้อ 12 — f(x) = √x and g(x) = x − 1, so a + √a = 20 and a = 16; then a² + (a + 1).

``check`` finds a by halving, with g inverted numerically."""
PARAMS = {'total': 19}
ANSWER = 273
VARIANTS = [{'total': 11}, {'total': 29}]


def solve(total=19):
    root = (-1 + (1 + 4 * (total + 1)) ** 0.5) / 2
    a = root * root
    return a * a + a + 1


def check(total=19):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        a = (lo + hi) / 2
        # g(a) is the y with (√y)² + 1 = a
        lo, hi = (a, hi) if a ** 0.5 + (a - 1) < total else (lo, a)
    return round(lo ** 2 + (lo ** 0.5) ** 2 + 1, 6)
