"""ข้อ 1.1 — a₁ = 2, a_{n+1} = aₙ²: read for n = 1, 2, 3, … (as printed, n = 2, 3, … leaves a₂ undefined): a₂ = 4, a₃ = 16, a₄ = 256.

The answer is a₄. ``solve`` uses aₙ = a₁^{2^{n−1}}; ``check`` iterates the recurrence.
"""

PARAMS = {"a1": 2}
ANSWER = 256
VARIANTS = [{"a1": 3}, {"a1": 1}, {"a1": -2}]
NOTE = "The recurrence is printed for n = 2, 3, …, which leaves a₂ undefined (the transcriber left it blank); read for n = 1, 2, …."


def solve(a1=2):
    return a1 ** (2 ** 3)


def check(a1=2):
    a = a1
    for _ in range(3):
        a = a * a
    return a
