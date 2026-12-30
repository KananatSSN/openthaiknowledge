"""ข้อ 13 — 24 + 30.

``check`` adds the strings of each instrument; g is the 5 guitars."""
PARAMS = {'g': 5}
ANSWER = 54
VARIANTS = [{'g': 7}]


def solve(g=5):
    return 6 * 4 + g * 6


def check(g=5):
    return sum(['violin', 'guitar'].index(w) * 2 + 4 for w in ['violin'] * 6 + ['guitar'] * g)

