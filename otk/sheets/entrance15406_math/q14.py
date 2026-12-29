"""ข้อ 14 — (18 · 7 + 10 · 12 + 7 · 17 + 5 · 22)/40 = 11.875.

``check`` codes the classes."""
PARAMS = {'f': (18, 10, 7, 5)}
ANSWER = 11.875
VARIANTS = [{'f': (10, 20, 5, 5)}]


def solve(f=(18, 10, 7, 5)):
    return sum(a * b for a, b in zip(f, (7, 12, 17, 22))) / sum(f)


def check(f=(18, 10, 7, 5)):
    return 12 + 5 * (f[2] + 2 * f[3] - f[0]) / sum(f)
