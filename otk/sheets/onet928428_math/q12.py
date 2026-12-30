"""ข้อ 12 — The ratio is 6 : 3 = 2, so BC = 8 (right) and DF = 5 (not 6).

``check`` compares the ratios of the sides; df is the length claimed in ข."""
PARAMS = {'df': 6}
ANSWER = 2
VARIANTS = [{'df': 5}]


def letter(a, b):
    return 1 + 2 * (not a) + (not b)


def solve(df=6):
    return letter(4 * 6 / 3 == 8, 10 * 3 / 6 == df)


def check(df=6):
    return letter(8 * 3 == 4 * 6, df * 6 == 10 * 3)

