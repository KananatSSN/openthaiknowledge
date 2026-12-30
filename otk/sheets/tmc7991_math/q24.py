"""ข้อ 24 — P is odd, so P(3) = 6 and P(−3) = −6 give r(x) = 2x, which is largest at 2564.

``check`` divides several odd polynomials by x² − 9; rest is the remainder 6."""
PARAMS = {'rest': 6}
ANSWER = 2564
VARIANTS = [{'rest': -6}]


def solve(rest=6):
    return max((2020, 2564, -2020, -2564), key=lambda x: rest / 3 * x)


def check(rest=6):
    best = set()
    for c5, c3 in ((1, 2), (-3, 1), (2, -20)):
        # c1 from P(3) = rest; x³ ≡ 9x and x⁵ ≡ 81x modulo x² − 9
        c1 = (rest - c5 * 243 - c3 * 27) / 3
        slope = c1 + 9 * c3 + 81 * c5
        best.add(max((2020, 2564, -2020, -2564), key=lambda x, s=slope: s * x))
    assert len(best) == 1
    return best.pop()
