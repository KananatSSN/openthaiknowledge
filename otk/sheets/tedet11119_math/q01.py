"""ข้อ 1 — 850 − 322.

``check`` adds weight until the beam is level; a is the first weight."""
PARAMS = {'a': 203}
ANSWER = 528
VARIANTS = [{'a': 213}]


def solve(a=203):
    return a + 647 - 322


def check(a=203):
    left, right, n = a + 647, 322, 0
    while right < left:
        right, n = right + 1, n + 1
    return n

