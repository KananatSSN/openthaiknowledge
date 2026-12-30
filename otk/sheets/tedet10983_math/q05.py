"""ข้อ 5 — 0.94 − 0.36.

``check`` compares all pairs; d lists the hundredths."""
PARAMS = {'d': (36, 58, 77, 46, 94)}
ANSWER = 58
VARIANTS = [{'d': (36, 58, 77, 46, 91)}]


def solve(d=(36, 58, 77, 46, 94)):
    return max(d) - min(d)


def check(d=(36, 58, 77, 46, 94)):
    return max(a - b for a in d for b in d)

