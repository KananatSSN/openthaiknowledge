"""ข้อ 17 — 999.90 = 999.9 (option 1); trailing zeros do not change a decimal.

The answer is the 1-based option that states a true equality (the options are digit strings). ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [('999.90', '999.9'), ('786.253', '786.235'), ('88.721', '88.712'), ('125.251', '125.521')]}
ANSWER = 1
VARIANTS = [{'opts': [('786.253', '786.235'), ('88.721', '88.712'), ('125.251', '125.521'), ('999.90', '999.9')]}, {'opts': [('999.90', '999.09'), ('786.250', '786.25'), ('88.721', '88.712'), ('125.251', '125.521')]}, {'opts': [('999.90', '999.8'), ('786.253', '786.235'), ('88.7', '88.700'), ('125.251', '125.521')]}]


def solve(opts=[('999.90', '999.9'), ('786.253', '786.235'), ('88.721', '88.712'), ('125.251', '125.521')]):
    ok = [i + 1 for i, o in enumerate(opts) if Fraction(o[0]) == Fraction(o[1])]
    return ok[0] if len(ok) == 1 else None


def check(opts=[('999.90', '999.9'), ('786.253', '786.235'), ('88.721', '88.712'), ('125.251', '125.521')]):
    ok = []
    for i, o in enumerate(opts):
        if o[0].rstrip('0').rstrip('.') == o[1].rstrip('0').rstrip('.'):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
