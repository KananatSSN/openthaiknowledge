"""ข้อ 26 — 50 − 0.2·0.5 + 0.3·0.5 = 50.05.

``check`` averages the 50 pieces."""
PARAMS = {'long': 15}                           # pieces that are 0.5 cm too long
ANSWER = 50.05
VARIANTS = [{'long': 10}]


def solve(long=15):
    return 50 + (long - 10) * 0.5 / 50


def check(long=15):
    pieces = [49.5] * 10 + [50.5] * long + [50] * (40 - long)
    return sum(pieces) / len(pieces)
