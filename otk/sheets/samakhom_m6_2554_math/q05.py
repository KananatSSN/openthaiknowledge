"""ข้อ 5 — 5ᵃ2ᵇ = 250³ = 5⁹2³, so a = 9, b = 3 and a + 2b = 15.

3 is ``n``. ``check`` tries whole a and b in exact powers."""
PARAMS = {'n': 3}
ANSWER = 15
VARIANTS = [{'n': 1}, {'n': 2}, {'n': 5}]


def solve(n):
    return 3 * n + 2 * n


def check(n):
    found = [(a, b) for a in range(30) for b in range(30) if 5 ** a * 2 ** b == 250 ** n]
    return found[0][0] + 2 * found[0][1] if len(found) == 1 else None
