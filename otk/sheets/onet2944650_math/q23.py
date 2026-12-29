"""ข้อ 23 — 90% of the water stays each time: 100(0.90)ᵗ.

``check`` takes 10% out several times."""
PARAMS = {'out': 10}
ANSWER = 4
VARIANTS = [{'out': 30}]
BASES = (0.10, 0.30, 0.70, 0.90, 1.10)


def solve(out=10):
    return BASES.index((100 - out) / 100) + 1


def check(out=10):
    v, ok = 100.0, {1, 2, 3, 4, 5}
    for t in range(1, 6):
        v -= v * out / 100
        ok = {i for i in ok if abs(100 * BASES[i - 1] ** t - v) < 1e-9}
    return ok.pop()
