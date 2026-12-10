"""ข้อ 18 — 5 ขีด and half a kilogram are 500 g; only 1 kg (1,000 g) is heavier than 500 g (option 2).

Each option is (amount, grams per unit). The answer is the 1-based option heavier than the bound. ``check`` adds the grams up unit by unit."""

PARAMS = {'bound': 500, 'opts': [(5, 100), (1, 1000), (0.5, 1000)]}
ANSWER = 2
VARIANTS = [{'bound': 400, 'opts': [(3, 100), (0.25, 1000), (0.5, 1000)]}, {'opts': [(6, 100), (0.4, 1000), (0.5, 1000)]}, {'bound': 900, 'opts': [(5, 100), (1, 1000), (0.5, 1000)]}]


def solve(bound=500, opts=[(5, 100), (1, 1000), (0.5, 1000)]):
    from fractions import Fraction
    ok = [i + 1 for i, (a, g) in enumerate(opts) if Fraction(str(a)) * g > bound]
    return ok[0] if len(ok) == 1 else None


def check(bound=500, opts=[(5, 100), (1, 1000), (0.5, 1000)]):
    ok = [i + 1 for i, (a, g) in enumerate(opts) if round(a * g) > bound]
    return ok[0] if len(ok) == 1 else None
