"""ข้อ 27 — the low point is at 2 and the high point at −2, 32 apart.

``check`` finds c and scans the values."""
PARAMS = {'low': -6}
ANSWER = 26
VARIANTS = [{'low': 0}, {'low': -20}]


def solve(low=-6):
    return low + 32


def check(low=-6):
    def values(c):
        return [(k / 10) ** 3 - 12 * k / 10 + c for k in range(-40, 41)]
    def turns(c, sign):
        v = [sign * y for y in values(c)]
        return [sign * y for p, y, q in zip(v, v[1:], v[2:]) if p > y < q]
    c = next(c for c in range(-100, 101) if any(abs(y - low) < 1e-9 for y in turns(c, 1)))
    return round(turns(c, -1)[0], 9)
