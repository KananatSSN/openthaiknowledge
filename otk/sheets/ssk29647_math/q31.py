"""ข้อ 1.31 — corresponding angles give 3a − 23 = 2a + 9, so a = 32 and CD meets HI at 73°; with ∠GHI = 118°, ∠GKB = 118 − 73 = 45 =
2b − 5, so b = 25 and a + b = 57.

The answer is a + b. The figure is read as the transcript describes it. ``check`` tries whole a and b."""

from fractions import Fraction

PARAMS = {'ghi': 118, 'l1': (3, -23), 'l2': (2, 9), 'g': (2, -5)}
ANSWER = 57
VARIANTS = [{'ghi': 120}, {'l2': (2, 7)}, {'g': (3, -15)}]


def solve(ghi=118, l1=(3, -23), l2=(2, 9), g=(2, -5)):
    a = Fraction(l2[1] - l1[1], l1[0] - l2[0])
    dir_cd = l1[0] * a + l1[1]
    b = Fraction(ghi - dir_cd - g[1], g[0])
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(ghi=118, l1=(3, -23), l2=(2, 9), g=(2, -5)):
    for a in range(0, 200):
        if l1[0] * a + l1[1] == l2[0] * a + l2[1]:
            for b2 in range(-400, 400):
                b = Fraction(b2, 2)
                if g[0] * b + g[1] == ghi - (l2[0] * a + l2[1]):
                    v = a + b
                    return int(v) if v.denominator == 1 else float(v)
    return None
