"""ข้อ 5 — time : distance = 2 : 12 (option 1).

The answer is (time, distance). ``check`` keeps the asked order."""

PARAMS = {'km': 12, 'h': 2}
ANSWER = (2, 12)
VARIANTS = [{'km': 15}, {'h': 3}, {'km': 21, 'h': 4}]


def solve(km=12, h=2):
    return (h, km)


def check(km=12, h=2):
    return tuple(sorted([h, km], key=lambda v: (v != h)))
