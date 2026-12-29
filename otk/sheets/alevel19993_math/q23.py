"""ข้อ 23 — P₉₀ is at place 0.9·21 = 18.9: 93 in room 1 (one score above) and 90.4 in room 2 (two above), so 3 people.

``check`` uses the percentiles of the statistics module."""
import statistics
from fractions import Fraction

PARAMS = {'percent': 90}
ANSWER = 3
VARIANTS = [{'percent': 80}, {'percent': 70}, {'percent': 25}]
ROOMS = ((41, 56, 60, 63, 65, 67, 73, 75, 76, 76, 77, 80, 81, 83, 86, 88, 90, 93, 93, 99),
         (56, 61, 63, 65, 67, 68, 69, 70, 71, 73, 76, 78, 80, 82, 84, 85, 85, 88, 91, 97))


def solve(percent=90):
    total = 0
    for room in ROOMS:
        whole, part = divmod(Fraction(percent * (len(room) + 1), 100), 1)
        cut = room[whole - 1] + part * (room[whole] - room[whole - 1])
        total += sum(s > cut for s in room)
    return total


def check(percent=90):
    return sum(sum(s > statistics.quantiles(room, n=100)[percent - 1] + 1e-9 for s in room) for room in ROOMS)
