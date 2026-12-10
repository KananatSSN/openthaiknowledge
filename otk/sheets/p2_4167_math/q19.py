"""ข้อ 19 — 2 kg of beef beats 1½ kg of pork and ½ kg of pears (option 1).

Each option is a weight in kilograms. The answer is the 1-based heaviest option. ``check`` compares in grams with every other option."""

PARAMS = {'opts': [2, 1.5, 0.5]}
ANSWER = 1
VARIANTS = [{'opts': [2, 2.5, 0.5]}, {'opts': [0.5, 1.5, 1.75]}, {'opts': [3, 1.5, 3.25]}]


def solve(opts=[2, 1.5, 0.5]):
    from fractions import Fraction
    v = [Fraction(str(x)) for x in opts]
    return v.index(max(v)) + 1 if v.count(max(v)) == 1 else None


def check(opts=[2, 1.5, 0.5]):
    g = [round(x * 1000) for x in opts]
    for i, x in enumerate(g):
        if all(x > y for j, y in enumerate(g) if j != i):
            return i + 1
    return None
