"""ข้อ 19 — 30 + 10 + 5 = 45, the bags 18, 23 and 19.

``check`` tries Kevin's two bags; b maps the numbers of the bags to the marbles."""
from itertools import combinations

PARAMS = {'b': ((18, 30), (44, 20), (23, 10), (31, 25), (19, 5))}
ANSWER = 60
VARIANTS = [{'b': ((18, 30), (44, 20), (23, 15), (31, 25), (19, 10))}]


def solve(b=((18, 30), (44, 20), (23, 10), (31, 25), (19, 5))):
    half = sum(n for _, n in b) / 2
    found = [sum(k for k, _ in t) for t in combinations(b, 3) if sum(n for _, n in t) == half]
    return found[0] if len(found) == 1 else None


def check(b=((18, 30), (44, 20), (23, 10), (31, 25), (19, 5))):
    every, marbles = sum(k for k, _ in b), sum(n for _, n in b)
    found = {every - x[0] - y[0] for x in b for y in b if x[0] < y[0] and 2 * (x[1] + y[1]) == marbles}
    return found.pop() if len(found) == 1 else None

