"""ข้อ 21 — 540π − 108π = 432π and 432/36 = 12.

``check`` fills the vessel in thin layers; n is the 3 balls."""
PARAMS = {'n': 3}
ANSWER = 12
VARIANTS = [{'n': 2}]


def solve(n=3):
    return 15 - n


def check(n=3):
    steps = 6000
    ball = sum(9 - (3 * (k + 0.5) / steps) ** 2 for k in range(steps)) * 2 * 3 / steps
    return round((36 * 15 - n * ball) / 36, 4)

