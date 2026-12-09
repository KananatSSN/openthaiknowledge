"""ข้อ 28 — เงินปันผล 11,963 บาท จากบริษัทที่เสียภาษี 30%: credit = (3/7) × 11,963 = 5,127 บาท (table: 30% → 3/7).

The answer is 5,127. ``check`` grosses the dividend up to the company's pre-tax profit D/(1 − t) and takes the tax t on it."""


PARAMS = {"d": 11963.0, "t": 0.30}
ANSWER = 5127.0
VARIANTS = [{"t": 0.10}, {"t": 0.20}, {"d": 7000.0, "t": 0.25}]
TOL = 1e-6

_TABLE = {0.10: 1 / 9, 0.20: 1 / 4, 0.25: 1 / 3, 0.30: 3 / 7}


def solve(d=11963.0, t=0.30):
    return d * _TABLE[round(t, 2)]


def check(d=11963.0, t=0.30):
    profit = d / (1 - t)
    return profit * t
