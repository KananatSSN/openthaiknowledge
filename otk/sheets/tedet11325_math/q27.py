"""ข้อ 27 — 6/17 is number 17 of group 22, after 231 fractions.

``check`` writes the fractions one by one; p is the numerator 6."""
PARAMS = {'p': 6}
ANSWER = 248
VARIANTS = [{'p': 5}]


def solve(p=6):
    g = p + 17 - 1
    return g * (g - 1) // 2 + 17


def check(p=6):
    n = 0
    for g in range(1, 100):
        for below in range(1, g + 1):
            n += 1
            if (g + 1 - below, below) == (p, 17):
                return n
    return None

