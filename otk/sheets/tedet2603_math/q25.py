"""ข้อ 25 — The differences of the prices per area are as 180, 280, 380 and 480: double cheese has the least. The answer is the option number.

``check`` computes with π; d is the price of the medium double cheese."""
from math import pi

PARAMS = {'d': 180}
ANSWER = 3
VARIANTS = [{'d': 210}]


def solve(d=180):
    diff = [9 * d - 4 * 360, 9 * 200 - 4 * 380, 9 * 220 - 4 * 400, 9 * 240 - 4 * 420]
    ok = (max(diff) == diff[3], min(diff) > 0, min(diff) == diff[1], True, True)
    return ok.index(False) + 1 if False in ok else None


def check(d=180):
    m, big = pi * 12 ** 2, pi * 18 ** 2
    price = [(d, 360), (200, 380), (220, 400), (240, 420)]
    gap = [a / m - b / big for a, b in price]
    ok = (all(gap[3] >= g for g in gap), all(a / m > b / big for a, b in price), all(gap[1] <= g for g in gap),
          5 * 400 < 10 * 220 and 5 * big > 10 * m, abs(m / big - 4 / 9) < 1e-12)
    return next((k for k, w in enumerate(ok, 1) if not w), None)

