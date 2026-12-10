"""ข้อ 14 — 100 pink and 1 blue: white is impossible, pink is not certain, blue is possible, so "pink or blue" is the right statement
(option 4).

The answer is the true statement. ``check`` lists the possible draws."""

from fractions import Fraction

PARAMS = {'pink': 100, 'blue': 1}
ANSWER = 4
VARIANTS = [{'blue': 3}, {'pink': 10}, {'pink': 50, 'blue': 2}]


def solve(pink=100, blue=1):
    p_pink = Fraction(pink, pink + blue)
    sts = [False, p_pink == 1, blue == 0, pink + blue > 0]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(pink=100, blue=1):
    bag = ["pink"] * pink + ["blue"] * blue
    outcomes = set(bag)
    sts = ["white" in outcomes, outcomes == {"pink"}, "blue" not in outcomes, outcomes <= {"pink", "blue"} and len(outcomes) >= 1]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
