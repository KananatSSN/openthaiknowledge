"""ข้อ 2.5 — the frog jumps 4 feet; to catch the cricket after its 32 one-foot jumps it covers 24 + 32 = 56 feet: 14 jumps.

The answer is the frog's jumps. ``check`` steps both animals."""

from fractions import Fraction

PARAMS = {'ratio': 4, 'cj': 12, 'gap': 24, 'cjumps': 32}
ANSWER = 14
VARIANTS = [{'cjumps': 36}, {'gap': 20}, {'ratio': 6, 'cjumps': 30}]


def solve(ratio=4, cj=12, gap=24, cjumps=32):
    v = Fraction(gap * 12 + cjumps * cj, ratio * cj)
    return int(v) if v.denominator == 1 else float(v)


def check(ratio=4, cj=12, gap=24, cjumps=32):
    frog, cricket = 0, gap * 12
    for n in range(1, 10 ** 5):
        frog += ratio * cj
        if frog == cricket + cjumps * cj:
            return n
    return None
