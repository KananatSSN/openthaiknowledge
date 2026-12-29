"""ข้อ 22 — The median is the middle score, so (n + 1)/2 = 453 and n = 905.

``check`` tries sizes until the middle score is the right one."""
import statistics

PARAMS = {'place': 453}
ANSWER = 905
VARIANTS = [{'place': 10}, {'place': 128}, {'place': 301}]


def solve(place=453):
    return 2 * place - 1


def check(place=453):
    for n in range(1, 2000):
        if statistics.median(range(1, n + 1)) == place:
            return n
