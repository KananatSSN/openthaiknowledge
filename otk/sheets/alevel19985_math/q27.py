"""ข้อ 27 — The common terms start at 21 and go up by 20, so the first 20 add to 20·21 + 20·190 = 4,220.

``check`` compares the two sequences."""
import math

PARAMS = {'first': (17, 4), 'second': (16, 5), 'count': 20}
ANSWER = 4220
VARIANTS = [{'count': 10}, {'second': (15, 6)}, {'first': (5, 3), 'second': (4, 7), 'count': 12}]


def solve(first=(17, 4), second=(16, 5), count=20):
    (a, d), (b, e) = first, second
    start = next(a + k * d for k in range(e) if a + k * d >= b and (a + k * d - b) % e == 0)
    return count * start + math.lcm(d, e) * count * (count - 1) // 2


def check(first=(17, 4), second=(16, 5), count=20):
    one, two = (range(a, a + 3000 * d, d) for a, d in (first, second))
    return sum(sorted(set(one) & set(two))[:count])
