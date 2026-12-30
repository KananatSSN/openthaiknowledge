"""ข้อ 30 — 128 = 2 · 8², so the digits add up to 8.

``check`` tests all numbers; t is the 128."""
from math import isqrt

PARAMS = {'t': 128}
ANSWER = 9
VARIANTS = [{'t': 162}]


def solve(t=128):
    s = isqrt(t // 2)
    return sum(sum(map(int, str(v))) == s for v in range(1, 101))


def check(t=128):
    def program(v):
        s = v // 100 + v // 10 % 10 + v % 10
        return (s, s * s, 2 * s * s)
    assert program(25) == (7, 49, 98) and program(100) == (1, 1, 2)
    return sum(program(v)[2] == t for v in range(1, 101))
