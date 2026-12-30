"""ข้อ 6 — 52 white and 36 black keys.

``check`` tries the black keys; e is the 3 extra keys."""
PARAMS = {'e': 3}
ANSWER = 88
VARIANTS = [{'e': 5}]


def solve(e=3):
    white = 7 * 7 + e
    return white + white - 16


def check(e=3):
    white = sum([7] * 7) + e
    black = next(b for b in range(white) if b + 16 == white)
    return white + black

