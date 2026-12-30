"""ข้อ 15 — x = 7 or x² − 24x + 139 = ±4, so X = {7, 9, 11, 13, 15} with mean 11.

``check`` tests a net of eighths; c is the 28 with 4x − c."""
PARAMS = {'c': 28, 'm': 139}
ANSWER = 11
VARIANTS = [{'m': 148}]


def solve(c=28, m=139):
    xs = {7}
    for s in (4, -4):
        d = 144 - (m - s)
        xs |= {12 - d ** 0.5, 12 + d ** 0.5} if d >= 0 else set()
    return round(sum(xs) / len(xs), 6)


def check(c=28, m=139):
    # exact zeros on the net and bisected sign changes elsewhere
    def h(x):
        return (x - 7) * abs(x * x - 24 * x + m) - 4 * x + c
    xs = [k / 8 for k in range(-400, 401)]
    found = [x for x in xs if h(x) == 0]
    for a, b in zip(xs, xs[1:]):
        if h(a) * h(b) < 0:
            up = h(b) > 0
            for _ in range(80):
                x = (a + b) / 2
                a, b = (a, x) if (h(x) > 0) == up else (x, b)
            found.append(a)
    return round(sum(found) / len(found), 6)
