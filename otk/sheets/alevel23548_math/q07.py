"""ข้อ 7 — A = (5/2, 8]; x^(log_(x³) 64) = 4, so B = {5, 8}: only ก holds.

``check`` tests the printed conditions on a grid; c is the constant term, and ก is A ∩ B = B with two members."""
from math import log

PARAMS = {'c': 44}
ANSWER = 'ก'
VARIANTS = [{'c': 26}]


def solve(c=44):
    # x² − 13x + c − 4 = 0
    root = (169 - 4 * (c - 4)) ** 0.5
    B = [(13 - root) / 2, (13 + root) / 2]
    return ', '.join(['ก'] if all(2.5 < x <= 8 for x in B) else []) or 'ไม่มี'


def check(c=44):
    def in_a(x):
        return x > 2.5 and log(x + 3) / log(1 / 3) <= log(2 * x - 5) / log(1 / 3) + 1e-12

    def in_b(x):
        return x > 0 and x != 1 and abs(x ** (log(64) / log(x ** 3)) - (x * x - 13 * x + c)) < 1e-9
    grid = [k / 8 for k in range(-160, 161)]
    A, B = {x for x in grid if in_a(x)}, {x for x in grid if in_b(x)}
    assert len(B) == 2
    tests = {'ก': A & B == B, 'ข': A | B == {x for x in grid if x <= 8}, 'ค': A - B == {x for x in grid if x > 8}}
    return ', '.join(k for k, ok in tests.items() if ok) or 'ไม่มี'
