"""ข้อ 1.16 — 15X + 10 = 40 gives X = 2 and data 6, 10, 5, 10, 9: the mode is 10 (statement 1); the median is 9, mean + median + mode
is 27 and mean − mode is −2.

The answer is the true statement. ``check`` tries X on a grid."""

from fractions import Fraction

PARAMS = {'mean': 8}
ANSWER = 1
VARIANTS = [{'mean': 11}, {'mean': 5}, {'mean': 14}]


def solve(mean=8):
    X = Fraction(5 * mean - 10, 15)
    data = sorted([X + 4, 2 * X + 6, 3 * X - 1, 4 * X + 2, 5 * X - 1])
    mode = max(set(data), key=data.count) if len(set(data)) < len(data) else None
    med = data[2]
    sts = [mode == 10, med == 6, mode is not None and mean + med + mode == 17, mode is not None and abs(mean - mode) == 7]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(mean=8):
    for i in range(-400, 401):
        X = i / 4
        d = [X + 4, 2 * X + 6, 3 * X - 1, 4 * X + 2, 5 * X - 1]
        if abs(sum(d) / 5 - mean) < 1e-12:
            d.sort()
            counts = {v: d.count(v) for v in d}
            mode = max(counts, key=counts.get) if max(counts.values()) > 1 else None
            sts = [mode == 10, d[2] == 6, mode is not None and mean + d[2] + mode == 17, mode is not None and abs(mean - mode) == 7]
            ok = [i + 1 for i, s in enumerate(sts) if s]
            return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
    return None
