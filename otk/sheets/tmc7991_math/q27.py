"""ข้อ 27 — x = ±(x + 1)/(x + 2) gives x² + x − 1 = 0 and x² + 3x + 1 = 0; the extreme roots (−1 + √5)/2 and (−3 − √5)/2 add to −2.

These are the x that work for every even f. ``check`` finds the roots by bisection; d is the 2 in x + 2."""
PARAMS = {'d': 2}
ANSWER = 2
VARIANTS = [{'d': 3}]


def solve(d=2):
    r1 = [(-(d - 1) + s * ((d - 1) ** 2 + 4) ** 0.5) / 2 for s in (1, -1)]
    r2 = [(-(d + 1) + s * ((d + 1) ** 2 - 4) ** 0.5) / 2 for s in (1, -1)]
    return round(abs(max(r1 + r2) + min(r1 + r2)), 9)


def check(d=2):
    found = []
    for s in (1, -1):
        def h(x, s=s):
            return x * (x + d) - s * (x + 1)
        xs = [k / 50 + 0.0003 for k in range(-250, 250)]
        for a, b in zip(xs, xs[1:]):
            if h(a) * h(b) < 0:
                up = h(b) > 0
                for _ in range(80):
                    x = (a + b) / 2
                    a, b = (a, x) if (h(x) > 0) == up else (x, b)
                found.append(a)
    assert all(-5 <= x <= 5 and abs((x + 1) / (x + d)) <= 5 for x in found)
    return round(abs(max(found) + min(found)), 9)
