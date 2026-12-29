"""ข้อ 18 — Above 100 are the last two bars: 25% of 200 girls is 50 and 15% of 100 boys is 15, so 35 more.

``check`` counts each class of students."""
from fractions import Fraction

PARAMS = {'girls': (10, 35, 30, 10, 15), 'boys': (20, 25, 40, 10, 5), 'n': (200, 100)}
ANSWER = 35
VARIANTS = [{'n': (300, 100)}, {'girls': (10, 30, 30, 20, 10)}, {'boys': (25, 25, 30, 12, 8), 'n': (200, 200)}]


def solve(girls=(10, 35, 30, 10, 15), boys=(20, 25, 40, 10, 5), n=(200, 100)):
    return Fraction(sum(girls[3:]) * n[0] - sum(boys[3:]) * n[1], 100)


def check(girls=(10, 35, 30, 10, 15), boys=(20, 25, 40, 10, 5), n=(200, 100)):
    def above(bars, size):
        assert sum(bars) == 100
        starts = [70.5 + 10 * i for i in range(5)]
        return size - sum(size * b / 100 for s, b in zip(starts, bars) if s + 10 <= 100.5)
    return above(girls, n[0]) - above(boys, n[1])
