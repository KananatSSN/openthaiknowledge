"""ข้อ 14 — The other two add to 109 and differ by 21: 44, 50, 65 with the variance (81 + 9 + 144)/3 = 78.

``check`` searches for the marks."""
PARAMS = {'range_': 21}
ANSWER = 78
VARIANTS = [{'range_': 15}]


def solve(range_=21):
    a = (109 - range_) / 2
    return ((a - 53) ** 2 + 9 + (a + range_ - 53) ** 2) / 3


def check(range_=21):
    r = [(a, 50, a + range_) for a in range(0, 51) if a + 50 + a + range_ == 159 and a + range_ >= 50]
    x = r[0]
    return (3 * sum(v * v for v in x) - sum(x) ** 2) / 9 if len(r) == 1 else None
