"""ข้อ 3 — Pumpui's 50 against both together (35 + 50 = 85): 50 : 85 (option 2).

The answer is (part, total). ``check`` adds the amounts another way."""

PARAMS = {'a': 35, 'b': 50}
ANSWER = (50, 85)
VARIANTS = [{'a': 40}, {'b': 20}, {'a': 12, 'b': 18}]


def solve(a=35, b=50):
    return (b, a + b)


def check(a=35, b=50):
    return (b, sum([a, b]))
