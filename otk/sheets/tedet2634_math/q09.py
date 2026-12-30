"""ข้อ 9 — 83 − 45.

``check`` subtracts first; c is the 45."""
PARAMS = {'c': 45}
ANSWER = 38
VARIANTS = [{'c': 36}]


def solve(c=45):
    return 56 + 27 - c


def check(c=45):
    return (56 - c) + 27

