"""ข้อ 39 — (100 + 10w)(1.5 − 0.05w) is greatest at w = 10.

``check`` compares the weeks."""
PARAMS = {'drop': 0.05}
ANSWER = '3'
VARIANTS = [{'drop': 0.075}]
_O = {0: '1', 5: '2', 10: '3', 15: '4'}


def solve(drop=0.05):
    return _O[round((15 - 100 * drop) / (20 * drop), 6)]


def check(drop=0.05):
    return _O[max(range(21), key=lambda w: round((100 + 10 * w) * (1.5 - drop * w), 9))]
