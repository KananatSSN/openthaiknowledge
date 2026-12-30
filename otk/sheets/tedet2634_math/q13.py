"""ข้อ 13 — 86 − 68.

``check`` compares all pairs of classes; c lists the numbers."""
PARAMS = {'c': (68, 78, 79, 86, 83, 69)}
ANSWER = 18
VARIANTS = [{'c': (68, 78, 79, 86, 88, 69)}]


def solve(c=(68, 78, 79, 86, 83, 69)):
    return max(c) - min(c)


def check(c=(68, 78, 79, 86, 83, 69)):
    return max(a - b for a in c for b in c)

