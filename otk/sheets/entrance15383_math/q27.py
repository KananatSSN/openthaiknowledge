"""ข้อ 27 — the factor is 0 at 2 and its slope is 1, so the answer is f(2).

``check`` uses two different slopes for f."""
PARAMS = {'f2': 4, 'p': 3}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'f2': -1}, {'p': 5}]


def solve(f2=4, p=3):
    return (4 - p) * f2                         # x² − px + (2p − 4), which is 0 at 2


def check(f2=4, p=3):
    h, out = 1e-5, []
    for d in (0, 7):
        def y(x, d=d):
            return (x * x - p * x + 2 * p - 4) * (f2 + d * (x - 2))
        out.append((y(2 + h) - y(2 - h)) / (2 * h))
    assert abs(out[0] - out[1]) < 1e-6
    return out[0]
