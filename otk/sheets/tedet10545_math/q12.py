"""ข้อ 12 — 40 minutes later, 16:20. The answer is the option number.

``check`` lists the times of both buses; o is in minutes after midnight."""
from math import lcm

PARAMS = {'o': [956, 962, 980, 992, 1000]}
ANSWER = 3
VARIANTS = [{'o': [962, 980, 992, 1000, 956]}]


def solve(o=[956, 962, 980, 992, 1000]):
    return o.index(940 + lcm(10, 8)) + 1


def check(o=[956, 962, 980, 992, 1000]):
    both = {940 + 10 * k for k in range(1, 30)} & {940 + 8 * k for k in range(1, 30)}
    return o.index(min(both)) + 1

