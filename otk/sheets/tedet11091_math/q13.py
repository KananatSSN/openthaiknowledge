"""ข้อ 13 — 7/3 litres a minute need 3,630 minutes.

``check`` fills the pool in steps of 6 minutes; v is the volume."""
from fractions import Fraction

PARAMS = {'v': 8470}
ANSWER = 44
VARIANTS = [{'v': 8400}]


def solve(v=8470):
    t = v / (Fraction(445, 300) + Fraction(17, 20))
    return t // 1440 + t % 1440 // 60 + t % 60


def check(v=8470):
    # 6 minutes: 8,900 ml and 5,100 ml
    minutes = v * 1000 // 14000 * 6
    assert v * 1000 % 14000 == 0
    day = minutes // (24 * 60)
    hour = (minutes - day * 24 * 60) // 60
    return day + hour + minutes - 60 * (24 * day + hour)

