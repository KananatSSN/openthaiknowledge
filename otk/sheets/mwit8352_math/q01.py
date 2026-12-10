"""ข้อ 1 (รอบ 1) — gcd(6, a) = 3 and lcm(6, a) = 30 give a = 15; A = gcd(45, 45, 72) = 9 and B = lcm(15, 21) = 105, so A + B = 114.

The answer is A + B. ``solve`` finds a from gcd·lcm = 6a; ``check`` tries every a up to 1000.
"""

from math import gcd, lcm

PARAMS = {"g": 3, "l": 30}
ANSWER = 114
VARIANTS = [{"g": 2, "l": 12}, {"g": 1, "l": 42}, {"g": 6, "l": 6}]
NOTE = "The recollector is unsure of the numbers; read as recalled."


def _value(a):
    return gcd(3 * a, 45, 72) + lcm(a, 21)


def solve(g=3, l=30):  # noqa: E741
    a = g * l // 6
    return _value(a) if gcd(6, a) == g and lcm(6, a) == l else None


def check(g=3, l=30):  # noqa: E741
    hits = [_value(a) for a in range(1, 1001) if gcd(6, a) == g and lcm(6, a) == l]
    return hits[0] if len(hits) == 1 else None
