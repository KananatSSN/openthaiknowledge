"""ข้อ 22 — cement : sand = 2 : 3 gives 15 buckets of sand, and sand : stone = 4 : 3 gives 11.25 of stone (option 1).

The answer is (sand, stone). ``check`` scales by quarter buckets."""

from fractions import Fraction

PARAMS = {'cement': 10, 'cs': (2, 3), 'ss': (4, 3)}
ANSWER = (15.0, 11.25)
VARIANTS = [{'cement': 8}, {'cs': (1, 2)}, {'ss': (5, 4)}]


def solve(cement=10, cs=(2, 3), ss=(4, 3)):
    sand = Fraction(cement * cs[1], cs[0])
    stone = sand * ss[1] / ss[0]
    return (float(sand), float(stone))


def check(cement=10, cs=(2, 3), ss=(4, 3)):
    sand = next(k / 4 for k in range(1, 10 ** 4) if k / 4 * cs[0] == cement * cs[1])
    stone = next(k / 4 for k in range(1, 10 ** 4) if k / 4 * ss[0] == sand * ss[1])
    return (sand, stone)
