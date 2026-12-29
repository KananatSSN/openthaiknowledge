"""ข้อ 31 — −43 + 9(n − 1) < 300 gives n − 1 < 38.1, so 39 terms are below 300.

``check`` counts the terms."""
PARAMS = {'first': -43, 'step': 9, 'bound': 300}
ANSWER = 39
VARIANTS = [{'bound': 299}, {'step': 7}]


def solve(first=-43, step=9, bound=300):
    return -((first - bound) // step)      # the ceiling of (bound − first)/step


def check(first=-43, step=9, bound=300):
    count = 0
    while first < bound:
        first, count = first + step, count + 1
    return count
