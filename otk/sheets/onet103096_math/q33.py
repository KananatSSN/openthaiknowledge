"""ข้อ 33 — The nth term is 7n − 5; 180 ≤ 7n − 5 ≤ 185 gives n = 27 (the term is 184).

``check`` writes the terms."""

PARAMS = {'first': 2, 'second': 9, 'lo': 180, 'hi': 185}
ANSWER = 27
VARIANTS = [{'lo': 60, 'hi': 66}, {'first': 5, 'second': 11}, {'lo': 280, 'hi': 284}]


def solve(first=2, second=9, lo=180, hi=185):
    n = (hi - first) // (second - first) + 1
    assert lo <= first + (n - 1) * (second - first) <= hi
    return n


def check(first=2, second=9, lo=180, hi=185):
    place, = [n for n, a in enumerate(range(first, hi + 1, second - first), 1) if a >= lo]
    return place
