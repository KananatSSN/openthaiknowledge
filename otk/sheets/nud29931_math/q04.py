"""ข้อ 4 — 27 + 28 + … + 100 = 74 terms averaging 63.5: 4,699 (option 1).

The answer is the sum. ``check`` adds them.
"""

PARAMS = {"a": 27, "b": 100}
ANSWER = 4699
VARIANTS = [{"a": 1}, {"b": 50}, {"a": 10, "b": 11}]


def solve(a=27, b=100):
    return (a + b) * (b - a + 1) // 2


def check(a=27, b=100):
    return sum(range(a, b + 1))
