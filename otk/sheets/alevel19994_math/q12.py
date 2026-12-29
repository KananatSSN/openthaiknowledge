"""ข้อ 12 — 480 payments at the start of each month at 1%: x·1.01(1.01⁴⁸⁰ − 1)/0.01 = 2 × 10⁷, about 1,683.16 baht.

``check`` saves one baht a month and scales up."""

PARAMS = {'goal': 20000000, 'rate': 12, 'years': 40}
ANSWER = 20000000 * (1.01 - 1) / (1.01 * (1.01 ** 480 - 1))
VARIANTS = [{'goal': 5000000}, {'rate': 6}, {'years': 25}]


def solve(goal=20000000, rate=12, years=40):
    q = 1 + rate / 1200
    return goal * (q - 1) / (q * (q ** (12 * years) - 1))


def check(goal=20000000, rate=12, years=40):
    saved = 0.0
    for _ in range(12 * years):
        saved += 1
        saved += saved * rate / 1200
    return goal / saved
