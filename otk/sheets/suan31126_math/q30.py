"""ข้อ 30 — 1,728,000 L is 1728 m³, a cube of side 12 m.

The answer is the side. ``check`` tries sides."""

PARAMS = {'litres': 1728000}
ANSWER = 12
VARIANTS = [{'litres': 1000000}, {'litres': 3375000}, {'litres': 8000}]


def solve(litres=1728000):
    m3 = litres // 1000
    s = round(m3 ** (1 / 3))
    assert s ** 3 == m3
    return s


def check(litres=1728000):
    return next(s for s in range(1, 1000) if s ** 3 * 1000 == litres)
