"""ข้อ 3 — a₃₂ = 4a₂₀ gives a₁₆ = 0, so aₙ = (n − 16)d: −6 + 9 + 2·24 = 51 and n = 67.

``at`` holds the places 10, 25 and 40. The answer is n. ``check`` looks for the term."""
PARAMS = {'at': (10, 25, 40)}
ANSWER = 67
VARIANTS = [{'at': (20, 20, 20)}, {'at': (10, 25, 41)}, {'at': (1, 30, 30)}]


def solve(at):
    return sum(k - 16 for k in at) + at[2] - 16 + 16


def check(at):
    first = next(a for a in range(-100, 100) if a and a + 31 == 4 * (a + 19))
    term = lambda n: first + n - 1
    want = term(at[0]) + term(at[1]) + 2 * term(at[2])
    return next(n for n in range(1, 1000) if term(n) == want)
